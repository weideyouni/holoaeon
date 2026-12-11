# -*- coding: utf-8 -*-
"""段2 家族融合巩固 F2：三引擎对齐守卫单测（ring12 / ring13 / ring23 下游）。

覆盖：
  · 家族成员数、engine_id/ring 唯一且非空；
  · claim=0：三引擎 evidence_class 同为 simulated，seal 同族同封；
  · 回读式零写死：表内身份等于模块现场常量，改模块常量而表不跟即红；
  · 家族互引边数守恒、每条新边带回连指针；
  · G-DNA-01 复算：growth 正例 growth；Δcopies>0 反例 split 可失败；
  · MNEMO 营养卡 3 张确定性首通、溯源指针在位、不复制卡内原文；
  · 绝对路径零泄漏。
全部确定性、零网络、零写盘。
"""
from __future__ import annotations

import importlib
import json
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _family():
    from holoaeon import engine_family
    return engine_family.build_family()


def _self_check():
    from holoaeon import engine_family
    return engine_family.self_check()


class TestFamilyShape(unittest.TestCase):
    def test_01_three_engines_registered(self):
        fam = _family()
        self.assertEqual(len(fam["engines"]), 3)
        self.assertEqual(sorted(e["key"] for e in fam["engines"]),
                         ["lingua", "mnemo", "ssyd"])

    def test_02_engine_ids_unique_and_nonempty(self):
        fam = _family()
        ids = [e["engine_id"] for e in fam["engines"]]
        self.assertEqual(len(set(ids)), 3)
        self.assertTrue(all(ids))

    def test_03_rings_unique_12_13_23(self):
        fam = _family()
        rings = sorted(e["ring"] for e in fam["engines"])
        self.assertEqual(rings, [12, 13, 23])

    def test_04_evidence_class_all_simulated(self):
        fam = _family()
        for e in fam["engines"]:
            self.assertEqual(e["evidence_class"], "simulated", e["key"])

    def test_05_seal_same_family(self):
        fam = _family()
        seals = {e["seal"] for e in fam["engines"]}
        self.assertEqual(seals, {"潮起开门，潮落闭嘴"})

    def test_06_readback_no_drift(self):
        fam = _family()
        for e in fam["engines"]:
            mod = importlib.import_module(e["module"])
            self.assertEqual(mod.ENGINE_ID, e["engine_id"], e["key"])
            self.assertEqual(mod.VERSION, e["version"], e["key"])
            self.assertEqual(mod.CHAIN_POSITION["ring"], e["ring"], e["key"])

    def test_07_mutual_edges_conserved_with_backpointer(self):
        fam = _family()
        edges = fam["edges"]
        self.assertEqual(len(edges), 3)
        pairs = {frozenset((e["from"], e["to"])) for e in edges}
        self.assertEqual(pairs, {frozenset(("lingua", "mnemo")),
                                 frozenset(("lingua", "ssyd")),
                                 frozenset(("mnemo", "ssyd"))})
        for e in edges:
            self.assertGreaterEqual(e["link_back"], 1)
            self.assertEqual(e["protocol_family"], "HOLOAEON")

    def test_08_verify_pass_and_no_path_leak(self):
        from holoaeon import engine_family
        fam = _family()
        self.assertEqual(engine_family.verify(fam), [])
        text = json.dumps(fam, ensure_ascii=False)
        self.assertNotIn("F:\\", text)
        self.assertNotIn("/f/", text.lower())


class TestGDNA01Growth(unittest.TestCase):
    def test_09_growth_positive_growth_verdict(self):
        from holoaeon import engine_family
        rec = engine_family.growth_record(delta_edges=3, delta_copies=0,
                                          link_back=1)
        self.assertTrue(rec["pass"])
        self.assertEqual(rec["verdict"], "growth")
        self.assertEqual(rec["axiom"], "G-DNA-01")

    def test_10_split_falsifier_dcopies_positive(self):
        from holoaeon import engine_family
        rec = engine_family.growth_record(delta_edges=3, delta_copies=1,
                                          link_back=1)
        self.assertFalse(rec["pass"])
        self.assertEqual(rec["verdict"], "split")

    def test_11_invalid_falsifier_zero_edges_no_link(self):
        from holoaeon import engine_family
        rec = engine_family.growth_record(delta_edges=0, delta_copies=0,
                                          link_back=0)
        self.assertFalse(rec["pass"])
        self.assertEqual(rec["verdict"], "split")
        self.assertIn("回连", "".join(rec["problems"]))


class TestNutrientInjection(unittest.TestCase):
    def test_12_three_nutrients_deterministic(self):
        from holoaeon import engine_family
        a = engine_family.select_nutrients()
        b = engine_family.select_nutrients()
        self.assertEqual(len(a), 3)
        self.assertEqual([n["card_id"] for n in a], [n["card_id"] for n in b])

    def test_13_nutrient_provenance_pointers_present(self):
        from holoaeon import engine_family
        for n in engine_family.select_nutrients():
            self.assertTrue(n["card_id"])
            self.assertTrue(n["raw_hash"])
            self.assertIn("pool", n["provenance"])
            self.assertTrue(n["provenance"]["verification"])
            self.assertEqual(n["assimilation_target"], "prehistory_nutrient_pool")

    def test_14_nutrient_no_source_text_copy(self):
        """只登记指针与关键词，不搬运卡内原文长段。"""
        from holoaeon import engine_family
        for n in engine_family.select_nutrients():
            self.assertNotIn("full_text", n)
            self.assertNotIn("thread_title", n)
            self.assertIsInstance(n["keywords"], list)

    def test_15_self_check_consistent(self):
        chk = _self_check()
        self.assertTrue(chk["verify"]["pass"])
        self.assertEqual(chk["verify"]["problems"], [])
        self.assertEqual(chk["claim"], 0)
        self.assertFalse(chk["spec_touched"])
        self.assertFalse(chk["neural"])
        self.assertEqual(chk["nutrient_count"], 3)


if __name__ == "__main__":
    unittest.main()
