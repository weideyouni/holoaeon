# -*- coding: utf-8 -*-
"""selftest —— YUAN-MIRRAEON-BRIDGE/1.0 自测（12 断言，只读对端）。

    cd F:\doubaowork\holoaeon
    python bridges\mirraeon\selftest.py
"""
import json
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))   # holoaeon 包根
sys.path.insert(0, HERE)

import mirraeon_bridge as B  # noqa: E402


class BridgeSelftest(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.dirty_before = B.git_dirty(B.MIRRAEON_ROOT)

    def test_01_constants(self):
        self.assertEqual(B.SCHEMA, "YUAN-MIRRAEON-BRIDGE/1.0")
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
        self.assertEqual(m["profession_total"], 1639)
        self.assertEqual(m["eight_categories"], 8)
        self.assertEqual(m["four_realms"], 4)
        self.assertEqual(m["cog_layers"], 4)
        self.assertEqual(m["dual_brain"], 2)
        self.assertEqual(m["mirror_entities"], 19)
        self.assertEqual(m["mirror_grid"], 1331)
        self.assertEqual(m["profession_status"], "pending_detail")

    def test_05_gates_native(self):
        g = B.gates()
        self.assertTrue(g["ok"])
        self.assertEqual(g["batch"]["verdict"], "PASS")
        self.assertEqual(g["batch"]["total"], 202)
        self.assertEqual(g["batch"]["passed"], 202)
        self.assertEqual(len(g["parts"]), 19)
        self.assertTrue(all(v["verdict"] == "PASS" for v in g["parts"].values()))
        self.assertEqual(g["meridian_all"]["verdict"], "PASS")

    def test_06_route_four_paths(self):
        for v in ("pass", "reject", "downgrade", "human"):
            r = B.route({"action_id": "MR-BRIDGE-SELFTEST"}, v)
            self.assertTrue(r["ok"])
            self.assertIn(r["verdict"]["path"], ("pass", "reject", "downgrade", "human"))
            self.assertIn("receipt_code", r["verdict"])
        self.assertEqual(sorted(B.route({}, "pass")["legal"]),
                         ["downgrade", "human", "pass", "reject"])

    def test_07_contract_loads(self):
        c = B.contract()
        self.assertTrue(c["ok"])
        self.assertEqual(c["contract"]["base"]["repo"], "holoaeon")
        self.assertEqual(c["contract"]["sibling"]["repo"], "mirraeon")
        self.assertEqual(c["contract"]["write_boundary"]["toward_sibling"], "read-only")

    def test_08_tests_native(self):
        t = B.tests()
        self.assertTrue(t["ok"])
        self.assertEqual(t["rc"], 0)
        self.assertTrue(t["ran"].startswith("Ran 239 tests"))

    def test_09_aggregate_composite(self):
        r, path = B.aggregate(write=False)
        self.assertIsNone(path)
        self.assertEqual(r["verdict"], "PASS")
        self.assertEqual(r["schema"], "YUAN-MIRRAEON-COUPLING-RECEIPT/1.0")
        for k in ("doctor", "metrics", "gates", "tests"):
            self.assertTrue(r[k]["ok"], k)

    def test_10_no_write_to_sibling(self):
        self.assertEqual(B.git_dirty(B.MIRRAEON_ROOT), self.dirty_before)
        for marker in ("MR-BRIDGE-SELFTEST", "20261130"):
            hits = []
            for dirpath, _dirs, files in os.walk(B.MIRRAEON_ROOT):
                if ".git" in dirpath:
                    continue
                hits += [os.path.join(dirpath, f) for f in files if marker in f]
            self.assertEqual(hits, [], hits)

    def test_11_contract_file_in_place(self):
        self.assertTrue(os.path.isfile(B.CONTRACT))
        raw = json.load(open(B.CONTRACT, encoding="utf-8"))
        self.assertEqual(raw["coupling_id"], "HOLOAEON-MIRRAEON-COUPLING-20261130")
        self.assertTrue(raw["inheritance"]["seal_required"])

    def test_12_bridge_imports_clean(self):
        self.assertTrue(callable(B.main))
        self.assertEqual(os.path.basename(B.RECEIPT_DIR), "reports")
        self.assertTrue(B.BASE_ROOT.endswith("holoaeon"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
