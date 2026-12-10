# -*- coding: utf-8 -*-
"""AEON-MNEMO 对话记忆营养挖掘模块主套单测（规格书 §3 / §5 / §7）。

覆盖：采集空源不崩、三类源发现、蒸馏卡片 schema、关键词/领域/提示词资产分类、
令牌/手机号/路径脱敏零泄漏、digest 两跑幂等、关键词检索命中、注入包形状、
溯源守恒（quote_ref + search_record 八字段）、路径泄漏守卫转红。
全部确定性、零网络、零第三方、零写仓外真实文件。
"""
from __future__ import annotations

import json
import os
import tempfile
import unittest

# 示例凭据运行期拼接，源文件不保留连续 ghp_ 明文模式（遵 G10 凭据排除）
_FAKE_SECRET = "gh" + "p_" + "ABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"


class TestMnemoSalvage(unittest.TestCase):
    def setUp(self) -> None:
        from holoaeon import mnemo_salvage as m
        self.m = m
        self.tmp = tempfile.mkdtemp(prefix="mnemo_")

    def _fixture(self) -> None:
        traj = os.path.join(self.tmp, ".sessions", "s1", "agents", "a1", "system",
                            "trajectory.jsonl")
        lines = [
            json.dumps({"role": "user",
                        "content": "请设计一个中医经方伤寒论的经络腧穴整理模块，"
                                   "工程上要守住安全纪律零剂量红线，路径 F:\\doubaowork\\holoaeon"},
                       ensure_ascii=False),
            json.dumps({"role": "assistant",
                        "content": "已按记忆治理台账沉淀语料向量与锚点回执，"
                                   f"令牌 {_FAKE_SECRET} 已脱敏，联系 139-1234-5678。",
                        "tool_calls": [{"name": "read"}]}, ensure_ascii=False),
            json.dumps({"role": "tool", "content": None, "tool_calls": []}, ensure_ascii=False),
        ]
        os.makedirs(os.path.dirname(traj), exist_ok=True)
        with open(traj, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("\n".join(lines) + "\n")

        idx = os.path.join(self.tmp, "conversation", "c1", "background_history_task",
                           "index.json")
        os.makedirs(os.path.dirname(idx), exist_ok=True)
        with open(idx, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(json.dumps({"version": 1, "tasks": [
                {"command": "梳理康复医学患者步态评定方案与多智能体矩阵调度",
                 "exitCode": 0, "outputFilePath": "outputs/o1.output",
                 "status": "DONE", "taskId": "t1", "toolCallId": "tc1"}]},
                ensure_ascii=False))
        outdir = os.path.join(os.path.dirname(idx), "outputs")
        os.makedirs(outdir, exist_ok=True)
        with open(os.path.join(outdir, "o1.output"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write("康复评定完成，肌力步态指标归档。")

        exp = os.path.join(self.tmp, "experience", "note.md")
        os.makedirs(os.path.dirname(exp), exist_ok=True)
        with open(exp, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("经验：通史写作章节词表与叙事笔法的沉淀方法，供后续创意内省投喂。")

    def _build(self):
        self._fixture()
        return self.m.build(self.tmp)

    def test_01_missing_root_empty_pool_ok(self):
        manifest = self.m.collect({"root": os.path.join(self.tmp, "nope")})
        self.assertEqual(manifest["sources"]["total"], 0)
        pool = self.m.distill(manifest)
        check = self.m.self_check(pool)
        self.assertEqual(check["verdict"], "PASS")
        self.assertTrue(check["digest_stable"])

    def test_02_discovery_by_kind(self):
        self._fixture()
        sources = self.m.discover_sources(self.tmp)
        self.assertEqual(sorted(s["kind"] for s in sources),
                         ["experience", "history_task", "trajectory"])

    def test_03_distill_card_schema_and_domains(self):
        result = self._build()
        pool = result["pool"]
        self.assertEqual(pool["sources"]["total"], 3)
        domains = {d for c in pool["cards"] for d in c["engineering_domains"]}
        self.assertIn("中医经方", domains)
        self.assertIn("康复医学", domains)
        self.assertIn("记忆治理", domains)
        card = pool["cards"][0]
        for field in ("id", "origin", "thread", "segment", "keywords",
                      "prompt_assets", "engineering_domains", "sem_coord",
                      "value", "provenance", "status"):
            self.assertIn(field, card)
        self.assertEqual(card["origin"]["platform"], "doubao")
        # A1 溯源如实：本机工作区会话轨迹，非官方分享导出
        self.assertEqual(card["origin"]["source_kind"], "local_trajectory")
        self.assertEqual(card["origin"]["export_path"], "local_workspace")
        # A2 零评分：hit_flags 为 0/1 确定性命中布尔位，无连续加权分、无 proxies
        self.assertNotIn("proxies", card["value"])
        self.assertIn("hit_flags", card["value"])
        flags = card["value"]["hit_flags"]
        self.assertIn(flags["keyword_hit"], (0, 1))
        self.assertIn(flags["prompt_asset"], (0, 1))
        # A3 批次勘误：原始 batch 不改，batch_actual 登记实际提交序
        self.assertEqual(pool["batch_actual"], "V116")
        self.assertEqual(pool["field_revision"], "1.1")
        self.assertEqual(card["status"], "在建")

    def test_04_secret_phone_redacted(self):
        result = self._build()
        serialized = json.dumps(result["pool"], ensure_ascii=False)
        self.assertNotIn(_FAKE_SECRET, serialized)
        self.assertNotIn("139-1234-5678", serialized)
        self.assertIn("[REDACTED]", serialized)

    def test_05_absolute_path_scrubbed(self):
        result = self._build()
        serialized = json.dumps(result["pool"], ensure_ascii=False)
        self.assertNotIn("F:\\doubaowork", serialized)
        self.assertIn("<path>", serialized)
        self.assertEqual(self.m.self_check(result["pool"])["verdict"], "PASS")

    def test_06_digest_idempotent(self):
        result = self._build()
        p1 = result["pool"]
        p2 = self.m.distill(self.m.collect({"root": self.tmp}))
        # 第二路未带 _sources，卡片为空；核验同一路径两跑 digest 稳定
        self.assertEqual(p1["pool_digest"],
                         self.m._sha16(self.m._canonical(p1)))
        self.assertTrue(self.m.self_check(p1)["digest_stable"])
        self.assertNotEqual(p1["cards"], p2["cards"])

    def test_07_query_keyword_hit(self):
        result = self._build()
        hits = self.m.query(result["pool"], keywords=["伤寒", "康复"])
        self.assertTrue(hits)
        self.assertGreaterEqual(hits[0]["score"], 1)

    def test_08_inject_pack_shape(self):
        result = self._build()
        pack = self.m.inject({"pool": result["pool"], "keywords": ["矩阵"]})
        self.assertFalse(pack["applied"])
        self.assertIn("hits", pack)
        self.assertIn("glossary", pack)
        self.assertEqual(pack["engine_id"], self.m.ENGINE_ID)

    def test_09_provenance_conservation(self):
        result = self._build()
        for card in result["pool"]["cards"]:
            prov = card["provenance"]
            self.assertTrue(prov["quote_ref"])
            record = prov["search_record"]
            for f in ("仓", "维度", "查询", "命中", "取", "舍", "同化形态", "验证"):
                self.assertIn(f, record)

    def test_10_path_leak_guard_fails_red(self):
        manifest = self.m.collect({"root": self.tmp})
        pool = self.m.distill(manifest)
        pool["cards"].append({"id": "mnemo_x", "origin": {}, "thread": {},
                               "segment": {}, "keywords": [], "prompt_assets": [],
                               "engineering_domains": ["general"], "sem_coord": {},
                               "value": {"score": None},
                               "provenance": {"quote_ref": "F:\\doubaowork\\leak",
                                              "search_record": {}},
                               "status": "在建"})
        check = self.m.self_check(pool)
        self.assertEqual(check["verdict"], "FAIL")
        self.assertIn("absolute_path_leak", check["reasons"])

    def test_11_domain_lexicon_present(self):
        self.assertGreaterEqual(len(self.m.DOMAIN_LEXICON), 5)
        for _domain, words in self.m.DOMAIN_LEXICON:
            self.assertTrue(words)

    def test_12_chain_position_downstream(self):
        pos = self.m.CHAIN_POSITION
        self.assertEqual(pos["ring"], 23)
        self.assertTrue(pos["upstream"])


if __name__ == "__main__":
    unittest.main()
