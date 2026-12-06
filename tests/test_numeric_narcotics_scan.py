# -*- coding: utf-8 -*-
"""test_numeric_narcotics_scan — 证红样本（V108 第一波）

每条判据都必须先证会红。本测试分三组：
  A. 正例（应判 RED）：禁用数字 + 公式层上下文 + 无豁免词 → 命中
  B. 反例（应 PASS）：豁免留痕 / 不在禁用表 / 无公式层上下文 → 不命中
  C. 仓内实跑：scan_repo 对当前仓库跑，零命中（历史文件都带豁免词）

封口密语：潮起开门，潮落闭嘴。
"""
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from numeric_narcotics_scan import scan_text, scan_repo, NARCOTICS  # noqa: E402


def _hit_numbers(hits):
    return sorted(h["number"] for h in hits)


class A_RedSamples(unittest.TestCase):
    """正例：禁用数字 + 公式层上下文 + 无豁免词 → 必须判 RED。"""

    def test_a1_108641_as_resonance_index(self):
        """108641 当共振索引用（无豁免词）→ RED。PR-108641 判例。"""
        text = "系统共振节点数为 108641，这是骨架的核心索引。"
        hits = scan_text(text)
        self.assertIn("108641", _hit_numbers(hits),
                      "108641 当索引用且无豁免词必须判 RED")

    def test_a2_78_metatron_edges_as_structure(self):
        """78 条梅塔特隆边当结构（无豁免词）→ RED。PR-METATRON-78 判例。"""
        text = "骨架由 78 条梅塔特隆边构成，这是结构的几何基础。"
        hits = scan_text(text)
        self.assertIn("78", _hit_numbers(hits),
                      "78 条梅塔特隆边无豁免词必须判 RED")

    def test_a3_196560_as_skeleton_base(self):
        """196560 当骨架基数（无豁免词）→ RED。FORMULA-LEECH-MINVEC。"""
        text = "向量海骨架基数为 196560，全部物化为极小向量。"
        hits = scan_text(text)
        self.assertIn("196560", _hit_numbers(hits),
                      "196560 当基数且无豁免词必须判 RED")

    def test_a4_24_leech_dimension(self):
        """24 在利奇格上下文当维数（无豁免词）→ RED。FORMULA-DIM24。"""
        text = "利奇格是 24 维的唯一偶幺模格，最小范数为 4。"
        hits = scan_text(text)
        self.assertIn("24", _hit_numbers(hits),
                      "24 在利奇格上下文无豁免词必须判 RED")

    def test_a5_240_e8_roots(self):
        """240 在 E₈ 根数上下文（无豁免词）→ RED。FORMULA-E8-ROOTS。"""
        text = "E₈ 有 240 个根，构成最美的对称结构。"
        hits = scan_text(text)
        self.assertIn("240", _hit_numbers(hits),
                      "240 在 E₈ 根数上下文无豁免词必须判 RED")

    def test_a6_248_e8_dimension(self):
        """248 在 E₈ 维度上下文（无豁免词）→ RED。FORMULA-E8-DIM。"""
        text = "E₈ 的维数是 248，例外群的维度。"
        hits = scan_text(text)
        self.assertIn("248", _hit_numbers(hits),
                      "248 在 E₈ 维度上下文无豁免词必须判 RED")


class B_PassSamples(unittest.TestCase):
    """反例：豁免留痕 / 不在禁用表 / 无公式层上下文 → 不命中。"""

    def test_b1_108641_with_exemption_is_trace(self):
        """108641 附近有"弃裁/已撤"→ 留痕不判红。"""
        text = "108641 共振带配额维持 V55 弃裁决，已撤作共振索引。"
        hits = scan_text(text)
        self.assertNotIn("108641", _hit_numbers(hits),
                         "带弃裁豁免词的 108641 是留痕，不判 RED")

    def test_b2_196560_with_exemption_is_trace(self):
        """196560 附近有"算术事实/记忆锚"→ 留痕不判红。"""
        text = "196560 = 48×4095 是算术事实，仅作记忆锚，不入推导链。"
        hits = scan_text(text)
        self.assertNotIn("196560", _hit_numbers(hits),
                         "带算术事实豁免词的 196560 是留痕，不判 RED")

    def test_b3_1331_not_in_registry(self):
        """1331 当矩阵基数 → 不在禁用表，PASS。"""
        text = "1331×1331 节点矩阵是系统的核心结构，1331=11³。"
        hits = scan_text(text)
        self.assertEqual(hits, [],
                         "1331 不在禁用表，无论上下文都不命中")

    def test_b4_24_hours_no_context(self):
        """24 小时 / 25 机制 → 无公式层上下文，PASS。"""
        text = "系统每 24 小时运行一次自检，共 25 个机制。"
        hits = scan_text(text)
        self.assertEqual(hits, [],
                         "24 小时无利奇格/E₈ 上下文不命中")

    def test_b5_78_without_metatron_context(self):
        """78 不在梅塔特隆上下文 → 不命中（78 可能是行号/数量）。"""
        text = "文件第 78 行有注释，共 78 个测试用例。"
        hits = scan_text(text)
        self.assertEqual(hits, [],
                         "78 无梅塔特隆上下文不命中")


class C_RepoScan(unittest.TestCase):
    """仓内实跑：scan_repo 对当前仓库跑，零 RED 命中。"""

    def test_c1_repo_zero_red(self):
        """仓内当前维护文档（README/docs/releases）零 RED 命中。

        历史 .py 代码常量由 claims_gate readback 管，不归本闸；
        历史快照（AGENT_FEED/QUARTET/SYSTEM_README）已跳过。
        """
        rep = scan_repo(ROOT)
        self.assertTrue(rep["ok"],
                        "当前维护文档应零 RED 命中，但有 %d 处: %s"
                        % (rep["red_hits"],
                           json_dumps_hits(rep["hits"])))
        self.assertGreater(rep["scanned_files"], 5,
                           "至少扫描了 5+ 当前维护 .md 文件")

    def test_c2_schema_and_seal(self):
        """scan_repo 返回带 schema 与封口密语。"""
        rep = scan_repo(ROOT)
        self.assertEqual(rep["schema"], "NUMERIC-NARCOTICS-SCAN-v1")
        self.assertEqual(rep["seal"], "潮起开门，潮落闭嘴")

    def test_c3_narcotics_registry_complete(self):
        """禁用数字登记簿 6 条齐（108641/78/196560/240/248/24）。"""
        numbers = sorted(n["number"] for n in NARCOTICS)
        self.assertEqual(numbers, ["108641", "196560", "24", "240", "248", "78"])


def json_dumps_hits(hits):
    import json
    return json.dumps(hits, ensure_ascii=False)[:300]


if __name__ == "__main__":
    unittest.main()
