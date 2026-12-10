# -*- coding: utf-8 -*-
"""V111 JP-FED 语学联邦节点（ring13）主套单测。

覆盖：五步链路状态机（正序/跳序/回退/归档复位）、12 大类确定性路由、
N6 写入门控、敬语/指针纪律守卫、确定性 digest 两跑 DIFF=0、registry 结构、
prompt_spec 边界与 SHA 登记、ring13 链位。全部确定性、零网络、零写盘。
"""
from __future__ import annotations

import hashlib
import json
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGISTRY = os.path.join(ROOT, "data", "lingua_fed_registry.json")
PROMPT_SPEC = os.path.join(ROOT, "data", "jp_fed_prompt_spec.md")
SUMS = os.path.join(ROOT, "SHA256SUMS")

STAGES = ["bg_brief", "persona_immersion", "frame_formula", "extension_path", "memory_archive"]


def _load_registry():
    with open(REGISTRY, encoding="utf-8") as f:
        return json.load(f)


class TestFlowOrderMachine(unittest.TestCase):
    def test_01_full_advance_ok(self):
        from holoaeon.lingua_fed_engine import LinguaFedChain
        machine = LinguaFedChain()
        for s in STAGES:
            machine.advance(s)
        self.assertTrue(machine.archived)
        self.assertEqual(machine.current, "memory_archive")

    def test_02_stepwise_ok(self):
        from holoaeon.lingua_fed_engine import LinguaFedChain
        machine = LinguaFedChain()
        self.assertEqual(machine.advance("bg_brief"), "bg_brief")
        self.assertEqual(machine.advance("persona_immersion"), "persona_immersion")
        self.assertEqual(machine.advance("frame_formula"), "frame_formula")

    def test_03_reset_after_archive_ok(self):
        from holoaeon.lingua_fed_engine import LinguaFedChain
        machine = LinguaFedChain()
        for s in STAGES:
            machine.advance(s)
        self.assertEqual(machine.reset(), "reset")
        self.assertIsNone(machine.current)
        self.assertFalse(machine.archived)

    def test_04_jump_1_to_3_red(self):
        from holoaeon.lingua_fed_engine import LinguaFedChain, StageOrderViolation
        machine = LinguaFedChain()
        machine.advance("bg_brief")
        with self.assertRaises(StageOrderViolation):
            machine.advance("frame_formula")

    def test_05_jump_2_to_4_red(self):
        from holoaeon.lingua_fed_engine import LinguaFedChain, StageOrderViolation
        machine = LinguaFedChain()
        machine.advance("bg_brief")
        machine.advance("persona_immersion")
        with self.assertRaises(StageOrderViolation):
            machine.advance("extension_path")

    def test_06_jump_1_to_5_red(self):
        from holoaeon.lingua_fed_engine import LinguaFedChain, StageOrderViolation
        machine = LinguaFedChain()
        with self.assertRaises(StageOrderViolation):
            machine.advance("memory_archive")

    def test_07_jump_3_to_5_red(self):
        from holoaeon.lingua_fed_engine import LinguaFedChain, StageOrderViolation
        machine = LinguaFedChain()
        for s in STAGES[:3]:
            machine.advance(s)
        with self.assertRaises(StageOrderViolation):
            machine.advance("memory_archive")

    def test_08_back_3_to_1_red(self):
        from holoaeon.lingua_fed_engine import LinguaFedChain, StageOrderViolation
        machine = LinguaFedChain()
        for s in STAGES[:3]:
            machine.advance(s)
        with self.assertRaises(StageOrderViolation):
            machine.advance("bg_brief")

    def test_09_back_2_to_1_red(self):
        from holoaeon.lingua_fed_engine import LinguaFedChain, StageOrderViolation
        machine = LinguaFedChain()
        machine.advance("bg_brief")
        machine.advance("persona_immersion")
        with self.assertRaises(StageOrderViolation):
            machine.advance("bg_brief")

    def test_10_reset_before_archive_red(self):
        from holoaeon.lingua_fed_engine import LinguaFedChain, StageOrderViolation
        machine = LinguaFedChain()
        machine.advance("bg_brief")
        with self.assertRaises(StageOrderViolation):
            machine.reset()


class TestCoverageRoute(unittest.TestCase):
    def _route(self, text):
        from holoaeon.lingua_fed_engine import route
        return route(text)["dimensions"]

    def test_11_dim_writing(self):
        self.assertEqual(self._route("文字书写"), ["文字书写"])

    def test_12_dim_sound(self):
        self.assertEqual(self._route("语音音韵"), ["语音音韵"])

    def test_13_dim_vocab(self):
        self.assertEqual(self._route("词汇"), ["词汇"])

    def test_14_dim_grammar(self):
        self.assertEqual(self._route("语法"), ["语法"])

    def test_15_dim_sentence(self):
        self.assertEqual(self._route("句段文章"), ["句段文章"])

    def test_16_dim_register(self):
        self.assertEqual(self._route("文体语域"), ["文体语域"])

    def test_17_dim_fourskills(self):
        self.assertEqual(self._route("四大技能"), ["四大技能"])

    def test_18_dim_translation(self):
        self.assertEqual(self._route("译介"), ["译介"])

    def test_19_dim_culture(self):
        self.assertEqual(self._route("文化背景"), ["文化背景"])

    def test_20_dim_exam(self):
        self.assertEqual(self._route("考试认证"), ["考试认证"])

    def test_21_dim_academic(self):
        self.assertEqual(self._route("应用学术"), ["应用学术"])

    def test_22_dim_consolidation(self):
        self.assertEqual(self._route("巩固机制"), ["巩固机制"])

    def test_23_two_dimensions(self):
        self.assertEqual(self._route("词汇 语法"), ["词汇", "语法"])

    def test_24_unknown_dimension_red(self):
        from holoaeon.lingua_fed_engine import route
        with self.assertRaises(ValueError):
            route("量子拓扑 量子纠缠")


class TestGuards(unittest.TestCase):
    def _entry(self):
        return {"topic": "t", "date": "2026-12-10", "note_slot": "n",
                "person_story": "p", "feeling_line": "f"}

    def test_25_archive_confirm_false_red(self):
        from holoaeon.lingua_fed_engine import archive, ExplicitConfirmationRequired
        with self.assertRaises(ExplicitConfirmationRequired):
            archive(self._entry(), False)

    def test_26_archive_confirm_missing_red(self):
        from holoaeon.lingua_fed_engine import archive, ExplicitConfirmationRequired
        with self.assertRaises(ExplicitConfirmationRequired):
            archive(self._entry(), None)

    def test_27_keigo_outside_red(self):
        from holoaeon.lingua_fed_engine import check_keigo
        with self.assertRaises(ValueError):
            check_keigo("casual")

    def test_28_keigo_outside_other_red(self):
        from holoaeon.lingua_fed_engine import check_keigo
        with self.assertRaises(ValueError):
            check_keigo("plain")

    def test_29_pointer_verified_no_source_red(self):
        from holoaeon.lingua_fed_engine import pointer_check
        with self.assertRaises(ValueError):
            pointer_check({"slot": "N2", "value": "人物甲", "verified": True})

    def test_30_pointer_verified_no_source_alt_red(self):
        from holoaeon.lingua_fed_engine import pointer_check
        with self.assertRaises(ValueError):
            pointer_check({"slot": "N4", "value": "某书目", "verified": True, "source_pointer": None})


class TestDeterminism(unittest.TestCase):
    def test_31_selftest_digest_two_runs_diff0(self):
        from holoaeon.lingua_fed_engine import self_check
        a = self_check()
        b = self_check()
        self.assertEqual(a["verdict"], "PASS")
        self.assertEqual(a["failed"], [])
        self.assertEqual(a["digest"], b["digest"])

    def test_32_golden_cases_all_match(self):
        from holoaeon.lingua_fed_engine import route, GOLDEN_ROUTE_CASES
        for c in GOLDEN_ROUTE_CASES:
            self.assertEqual(route(c["profile"])["dimensions"], c["expect"])


class TestRegistryStructure(unittest.TestCase):
    def test_33_registry_counts(self):
        reg = _load_registry()
        self.assertEqual(len(reg["nodes"]), 7)
        self.assertEqual(len(reg["stages"]), 5)
        self.assertEqual(len(reg["coverage_matrix"]), 12)
        for n in reg["nodes"]:
            self.assertEqual(set(n.keys()),
                             {"node_id", "name", "stage_position", "input_schema",
                              "output_schema", "guards"})

    def test_34_prompt_spec_sha_and_boundary(self):
        text = open(PROMPT_SPEC, encoding="utf-8").read()
        self.assertIn("主机侧 LLM 提示词资产", text)
        self.assertIn("ring 13", text)
        self.assertIn("neural=false", text)
        self.assertIn("holoaen-node/lingua", text)
        self.assertIn("未随投喂送达", text)
        sums = {}
        with open(SUMS, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                h, p = line.split("  ", 1)
                sums[p] = h
        rel = os.path.relpath(PROMPT_SPEC, ROOT).replace(os.sep, "/")
        with open(PROMPT_SPEC, "rb") as f:
            actual = hashlib.sha256(f.read()).hexdigest()
        self.assertEqual(sums[rel], actual)

    def test_35_ring13_chain_position(self):
        from holoaeon.lingua_fed_engine import CHAIN_POSITION
        self.assertEqual(CHAIN_POSITION["ring"], 13)
        self.assertIn("JP-FED", CHAIN_POSITION["domain"])


if __name__ == "__main__":
    unittest.main()
