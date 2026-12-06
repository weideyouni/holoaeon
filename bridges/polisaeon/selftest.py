# -*- coding: utf-8 -*-
r"""selftest —— YUAN-POLISAEON-BRIDGE/1.0 自测（只读对端）。

    cd F:\doubaowork\holoaeon
    python bridges\polisaeon\selftest.py
"""
import json
import os
import re
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))   # holoaeon 包根
sys.path.insert(0, HERE)

import polisaeon_bridge as B  # noqa: E402


class BridgeSelftest(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.dirty_before = B.git_dirty(B.POLIS_ROOT)

    def test_01_constants(self):
        self.assertEqual(B.SCHEMA, "YUAN-POLISAEON-BRIDGE/1.0")
        self.assertEqual(B.SEAL, "潮起开门，潮落闭嘴")
        self.assertEqual(B.SIGNATURE, "桃花庵出品")

    def test_02_git_exe_resolves(self):
        exe = B._git_exe()
        self.assertTrue(os.path.isfile(exe), exe)

    def test_03_doctor_surface(self):
        d = B.doctor()
        self.assertTrue(d["repo_exists"])
        self.assertTrue(d["package_exists"])
        self.assertTrue(d["entry_exists"])
        self.assertEqual(len(d["head"]), 40)
        self.assertTrue(d["head_key"].startswith("head_"))

    def test_04_metrics_numbers(self):
        m = B.metrics()
        self.assertTrue(m["ok"])
        self.assertEqual(m["repo_name"], "polisaeon")
        self.assertEqual(m["version"], "0.3.0")
        self.assertEqual(m["total_seats"], 84)
        self.assertEqual(m["chains"], 6)
        self.assertEqual(m["batches"], 3)
        self.assertEqual(m["clusters"], 5)
        self.assertEqual(m["p0_count"], 12)
        self.assertEqual(m["polis_grid"], 1331)
        self.assertEqual(m["entities"], 111)
        self.assertEqual(m["halls"], 15)
        self.assertEqual(m["seats"], 84)
        self.assertEqual(m["fragments"], 111)
        axes = {a["code"]: a["seats"] for a in m["axes"]}
        self.assertEqual(axes, {"G": 36, "E": 24, "L": 24})

    def test_05_gates_native(self):
        g = B.gates()
        self.assertTrue(g["ok"])
        self.assertEqual(g["meridian_all"]["verdict"], "PASS")
        self.assertEqual(g["meridian_all"]["total"], 82)
        self.assertEqual(g["meridian_all"]["passed"], 82)
        expect = {"polis_core": (36, 36), "flower_seed": (30, 30),
                  "city_tensor": (24, 24), "scene_graph": (23, 23),
                  "voxel_cube": (19, 19), "bayes_modules": (27, 27),
                  "bayes_kernel": (22, 22)}
        for name, (total, passed) in expect.items():
            row = g["gate_rows"][name]
            self.assertEqual(row["verdict"], "PASS", name)
            self.assertEqual(row["total"], total, name)
            self.assertEqual(row["passed"], passed, name)

    def test_06_contract_loads(self):
        c = B.contract()
        self.assertTrue(c["ok"])
        self.assertEqual(c["contract"]["base"]["repo"], "holoaeon")
        self.assertEqual(c["contract"]["sibling"]["repo"], "polisaeon")
        self.assertEqual(c["contract"]["write_boundary"]["toward_sibling"], "read-only")

    def test_07_tests_native(self):
        t = B.tests()
        self.assertTrue(t["ok"])
        self.assertEqual(t["rc"], 0)
        # 2026-12-05 PA-V6 基座融合批：分支新增 15 例融合单测（123→138）。
        # 承 netaeon NA-V3「过时断言改下限断言」教训：锁下限不锁死当期计数，
        # 实测计数以回执为准，避免每加一批测试就产生一条假红。
        self.assertTrue(t["ran"].startswith("Ran "))
        m = re.search(r"Ran (\d+) tests", t["ran"] or "")
        self.assertIsNotNone(m)
        self.assertGreaterEqual(int(m.group(1)), 123)

    def test_08_aggregate_composite(self):
        r, path = B.aggregate(write=False)
        self.assertIsNone(path)
        self.assertEqual(r["verdict"], "PASS")
        self.assertEqual(r["schema"], "YUAN-POLISAEON-COUPLING-RECEIPT/1.0")
        for k in ("doctor", "metrics", "gates", "tests"):
            self.assertTrue(r[k]["ok"], k)

    def test_09_no_write_to_sibling(self):
        self.assertEqual(B.git_dirty(B.POLIS_ROOT), self.dirty_before)
        for marker in ("POLIS-BRIDGE-SELFTEST", "20261204"):
            hits = []
            for dirpath, _dirs, files in os.walk(B.POLIS_ROOT):
                if ".git" in dirpath:
                    continue
                hits += [os.path.join(dirpath, f) for f in files if marker in f]
            self.assertEqual(hits, [], hits)

    def test_10_contract_file_in_place(self):
        self.assertTrue(os.path.isfile(B.CONTRACT))
        with open(B.CONTRACT, encoding="utf-8") as f:
            raw = json.load(f)
        self.assertEqual(raw["coupling_id"], "HOLOAEON-POLISAEON-COUPLING-20261204")
        self.assertTrue(raw["inheritance"]["seal_required"])

    def test_11_bridge_imports_clean(self):
        self.assertTrue(callable(B.main))
        self.assertEqual(os.path.basename(B.RECEIPT_DIR), "reports")
        self.assertTrue(B.BASE_ROOT.endswith("holoaeon"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
