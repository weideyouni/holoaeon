# -*- coding: utf-8 -*-
"""V105 童话之王创作联盟包（fairytale_king）主套单测。

覆盖：注册末位 / 包内自检 / IP 库 84 条版权分层 / 双笔法权重和 / 融合确定性 /
类比匹配确定性 / 合规三闸 / 五人组流水线 / 三接入面 / mirraeon 只读耦合诚实 /
内核 install 维度不变。全部确定性、零网络、零写盘。
"""
from __future__ import annotations

import unittest


class TestFairytaleKingPack(unittest.TestCase):
    def test_01_registration_last(self):
        from holoaeon.packs import EXTRA_PACK_ORDER, EXTRA_PACK_REGISTRY, get_extra_pack
        self.assertIn("fairytale_king", EXTRA_PACK_ORDER)
        self.assertEqual(EXTRA_PACK_ORDER[-1], "fairytale_king")
        self.assertEqual(len(EXTRA_PACK_REGISTRY), len(EXTRA_PACK_ORDER))
        self.assertEqual(get_extra_pack("fairytale_king").key, "fairytale_king")

    def test_02_pack_selftest_pass(self):
        from holoaeon.packs.fairytale_king_pack import fairytale_selftest
        st = fairytale_selftest()
        self.assertEqual(st["payload"]["verdict"], "PASS")
        self.assertEqual(st["payload"]["failed"], [])
        self.assertEqual(st["payload"]["total"], 20)

    def test_03_library_84_and_tiers(self):
        from holoaeon.packs.fairytale_king_pack import IP_LIBRARY, N_FAMILIES, N_PER_FAMILY, TIERS
        self.assertEqual(len(IP_LIBRARY), N_FAMILIES * N_PER_FAMILY)
        self.assertEqual(len(IP_LIBRARY), 84)
        self.assertTrue(all(e["tier"] in TIERS for e in IP_LIBRARY))
        pd = sum(1 for e in IP_LIBRARY if e["tier"] == "public_domain")
        insp = sum(1 for e in IP_LIBRARY if e["tier"] == "inspiration_only")
        self.assertGreater(pd, 0)
        self.assertGreater(insp, 0)
        self.assertEqual(pd + insp, 84)

    def test_04_library_axes_subset(self):
        from holoaeon.packs.fairytale_king_pack import (
            IP_LIBRARY, MOTIF_AXIS, EMOTION_AXIS, STRUCTURE_AXIS,
        )
        M, E, S = set(MOTIF_AXIS), set(EMOTION_AXIS), set(STRUCTURE_AXIS)
        for e in IP_LIBRARY:
            self.assertTrue(set(e["motifs"]) <= M, e["id"])
            self.assertTrue(set(e["emotions"]) <= E, e["id"])
            self.assertTrue(set(e["structures"]) <= S, e["id"])

    def test_05_style_weights_sum_one(self):
        from holoaeon.packs.fairytale_king_pack import STYLE_ROWLING, STYLE_SAINTEX, STYLE_DIMS
        self.assertEqual(len(STYLE_DIMS), 8)
        for prof in (STYLE_ROWLING, STYLE_SAINTEX):
            self.assertEqual(round(sum(d["weight"] for d in prof["dims"].values()), 6), 1.0)
            self.assertEqual(set(prof["dims"]), set(STYLE_DIMS))

    def test_06_fusion_deterministic(self):
        from holoaeon.packs.fairytale_king_pack import fairytale_fusion, _blend_weights
        a = fairytale_fusion(ratio=0.5)
        b = fairytale_fusion(ratio=0.5)
        self.assertEqual(a["payload"]["weights"], b["payload"]["weights"])
        self.assertEqual(round(sum(_blend_weights(0.5).values()), 6), 1.0)
        self.assertEqual(round(sum(_blend_weights(1.0).values()), 6), 1.0)
        self.assertEqual(round(sum(_blend_weights(0.0).values()), 6), 1.0)

    def test_07_match_deterministic_and_tier_filter(self):
        from holoaeon.packs.fairytale_king_pack import fairytale_match
        a = fairytale_match(query="成长 试炼 隐秘世界", top=5)
        b = fairytale_match(query="成长 试炼 隐秘世界", top=5)
        self.assertEqual(a["payload"]["candidates"], b["payload"]["candidates"])
        # 默认只取公有领域
        for c in a["payload"]["candidates"]:
            self.assertEqual(c["tier"], "public_domain")
        insp = fairytale_match(query="成长 试炼 隐秘世界", top=20, allow_inspiration=True)
        self.assertTrue(any(c["tier"] == "inspiration_only" for c in insp["payload"]["candidates"]))

    def test_08_guard_three_gates(self):
        from holoaeon.packs.fairytale_king_pack import fairytale_guard
        self.assertEqual(fairytale_guard(text="霍格沃茨开学")["payload"]["guard"]["code"], "C1")
        self.assertEqual(fairytale_guard(text="保证爆款")["payload"]["guard"]["code"], "C2")
        self.assertEqual(fairytale_guard(text="我就是罗琳")["payload"]["guard"]["code"], "C3")
        clean = fairytale_guard(text="一只小狐狸在星空下等待朋友")
        self.assertTrue(clean["ok"])
        self.assertFalse(clean["blocked"])

    def test_09_council_five_seats(self):
        from holoaeon.packs.fairytale_king_pack import fairytale_council, SEATS
        self.assertEqual(len(SEATS), 5)
        c = fairytale_council(brief="一个关于成长与勇气的原创童话")
        self.assertEqual(c["payload"]["seat_count"], 5)
        self.assertEqual(c["payload"]["verdict"], "PASS")
        self.assertEqual(len(c["payload"]["seats"]), 5)
        self.assertEqual(c["payload"]["directive"]["executor"], "qianwen")
        self.assertFalse(c["payload"]["seats"][3]["prose_generated_here"])

    def test_10_council_blocks_infringing_brief(self):
        from holoaeon.packs.fairytale_king_pack import fairytale_council
        c = fairytale_council(brief="写一个霍格沃茨的哈利·波特续集")
        self.assertFalse(c["ok"])
        self.assertTrue(c["blocked"])
        self.assertEqual(c["payload"]["guard"]["code"], "C1")

    def test_11_ports_and_manifest(self):
        from holoaeon.packs.fairytale_king_pack import fairytale_port, fairytale_manifest, fairytale_bus
        self.assertTrue(fairytale_port(port="inproc", task="fairytale_digest")["ok"])
        bus = fairytale_port(port="bus", task="fairytale_digest")
        self.assertIn("line_sha256", bus["payload"])
        bridge = fairytale_port(port="bridge", task="fairytale_digest")
        self.assertEqual(bridge["payload"]["frame"]["jsonrpc"], "2.0")
        man = fairytale_manifest()
        self.assertEqual(man["payload"]["count"], 13)
        self.assertFalse(man["payload"]["listen"])
        self.assertFalse(fairytale_bus(path="", line={"x": 1}, commit=False)["payload"]["committed"])

    def test_12_mirror_readonly_honest(self):
        from holoaeon.packs.fairytale_king_pack import fairytale_mirror
        mr = fairytale_mirror()
        self.assertIn(mr["payload"]["status"], ("loaded", "unavailable"))
        self.assertTrue(mr["payload"]["read_only"])
        self.assertEqual(len(mr["payload"]["seat_map"]), 5)

    def test_13_digest_deterministic(self):
        from holoaeon.packs.fairytale_king_pack import fairytale_digest
        self.assertEqual(fairytale_digest()["payload"]["digest_sha256"],
                         fairytale_digest()["payload"]["digest_sha256"])
        self.assertEqual(fairytale_digest()["payload"]["n_ip"], 84)

    def test_14_install_dimension_invariant(self):
        from holoaeon.kernel import Kernel
        from holoaeon.packs import get_extra_pack
        k = Kernel()
        pre_agents = len(k.agents)
        rep = get_extra_pack("fairytale_king").install(k)
        self.assertEqual(len(rep["skills"]), 13)
        self.assertEqual(len(rep["agents"]), 0)
        self.assertEqual(len(rep["workflows"]), 0)
        self.assertEqual(len(k.agents), pre_agents)

    def test_15_credit_fields(self):
        from holoaeon.packs.fairytale_king_pack import fairytale_digest, fairytale_library
        for e in (fairytale_digest(), fairytale_library()):
            self.assertIs(e["neural"], False)
            self.assertEqual(e["claim"], 0)
            self.assertEqual(e["evidence_class"], "simulated")


if __name__ == "__main__":
    unittest.main()