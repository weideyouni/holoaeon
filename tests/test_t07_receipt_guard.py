# -*- coding: utf-8 -*-
"""T-07 定向单测：holoaeon.receipt_guard（DT-06 口径守卫）

覆盖：纯值判定 / 抽串 / probe 四键缺失与两路径污染 / scan 白名单 /
normalize 归一并留痕 / verdict 派生（不编 PASS）/ write_atomic 回读。
跑法：cd F:\\doubaowork\\holoaeon; python -m unittest tests.test_t07_receipt_guard -v
"""
import json
import os
import tempfile
import unittest

from holoaeon import receipt_guard as rg


def _good_receipt():
    return {
        "batch": "V999",
        "verdict": "PASS",
        "note": "测试用留档说明",
        "doc_version": "0.9.999",
        "spec": {"doc_version": "0.9.999"},
        "verification": {"ok": True, "mismatches": 0},
    }


class TestVersionHelpers(unittest.TestCase):
    def test_pure_version_accepts_plain(self):
        self.assertTrue(rg.pure_version("0.9.103"))

    def test_pure_version_rejects_annotated(self):
        self.assertFalse(rg.pure_version("0.9.103（V103 批）：说明"))
        self.assertFalse(rg.pure_version("0.9.103  # 注释"))
        self.assertFalse(rg.pure_version(None))
        self.assertFalse(rg.pure_version({"from": "0.9.1", "to": "0.9.2"}))

    def test_extract_version_takes_first_pure(self):
        self.assertEqual(rg.extract_version('0.9.97"  # V97（QC-V1）'), "0.9.97")
        self.assertEqual(rg.extract_version("0.9.98（QC-V2）：qicang"), "0.9.98")
        self.assertEqual(rg.extract_version("无版本"), "")
        self.assertEqual(rg.extract_version(123), "")


class TestProbe(unittest.TestCase):
    def test_clean_receipt_is_green(self):
        res = rg.probe(_good_receipt())
        self.assertTrue(res["clean"])
        self.assertEqual(res["verdict"], "GREEN")
        self.assertEqual(res["missing"], [])
        self.assertEqual(res["polluted"], [])

    def test_missing_keys_reported(self):
        rc = {"batch": "V1", "verification": {}}
        res = rg.probe(rc)
        self.assertFalse(res["clean"])
        self.assertEqual(sorted(res["missing"]), ["note", "verdict"])
        self.assertIn("缺字段", res["evidence"])

    def test_nested_pollution_detected(self):
        rc = _good_receipt()
        rc["spec"]["doc_version"] = "0.9.999（说明）"
        res = rg.probe(rc)
        self.assertEqual(res["polluted"], ["$.spec.doc_version"])
        self.assertEqual(res["verdict"], "RED")

    def test_deep_false_skips_nested(self):
        rc = _good_receipt()
        rc["spec"]["doc_version"] = "0.9.999（说明）"
        self.assertTrue(rg.probe(rc, deep=False)["clean"])

    def test_top_level_dict_version_pollution(self):
        rc = _good_receipt()
        rc["doc_version"] = {"from": "0.9.1", "to": "0.9.2"}
        self.assertEqual(rg.probe(rc)["polluted"], ["$.doc_version"])

    def test_non_object_red(self):
        res = rg.probe(["not", "a", "dict"])
        self.assertFalse(res["clean"])
        self.assertEqual(res["verdict"], "RED")


class TestVerdictDerivation(unittest.TestCase):
    def test_ok_true_pass(self):
        self.assertEqual(rg._derive_verdict({"verification": {"ok": True}}), "PASS")

    def test_ok_false_fail(self):
        self.assertEqual(rg._derive_verdict({"verification": {"ok": False}}), "FAIL")

    def test_nested_check_sums_and_unittest_pass(self):
        ver = {"check_sums": {"ok": True, "mismatches": 0, "total": 363}, "unittest_failures": 0}
        self.assertEqual(rg._derive_verdict({"verification": ver}), "PASS")

    def test_nested_mismatch_is_fail(self):
        ver = {"check_sums": {"ok": True, "mismatches": 2}, "unittest_failures": 0}
        self.assertEqual(rg._derive_verdict({"verification": ver}), "FAIL")

    def test_unittest_failure_is_fail(self):
        ver = {"check_sums": {"ok": True, "mismatches": []}, "unittest_failures": 3}
        self.assertEqual(rg._derive_verdict({"verification": ver}), "FAIL")

    def test_no_evidence_unknown_not_pass(self):
        self.assertEqual(rg._derive_verdict({"verification": {}}), "UNKNOWN")
        self.assertEqual(rg._derive_verdict({"verification": {}}), "UNKNOWN")
        self.assertEqual(rg._derive_verdict({}), "UNKNOWN")


class TestNormalize(unittest.TestCase):
    def test_normalize_keeps_raw_and_adds_keys(self):
        rc = _good_receipt()
        rc.pop("verdict", None)
        rc.pop("note", None)
        raw = "0.9.97（V97 批）：说明"
        rc["spec"]["doc_version"] = raw
        out, changes = rg.normalize(rc)
        self.assertEqual(out["spec"]["doc_version"], "0.9.97")
        self.assertEqual(out["spec"]["doc_version_raw"], raw)
        self.assertEqual(out["verdict"], "PASS")
        self.assertTrue(out["note"])
        self.assertTrue(rg.probe(out)["clean"])

    def test_normalize_idempotent(self):
        rc = _good_receipt()
        out, _ = rg.normalize(rc)
        out2, changes2 = rg.normalize(out)
        self.assertEqual(changes2, [])
        self.assertEqual(out2, out)

    def test_normalize_does_not_touch_measurements(self):
        rc = _good_receipt()
        rc["verification"] = {"check_sums": {"ok": True, "total": 363, "mismatches": 0}, "unittest_main": 2415}
        out, _ = rg.normalize(rc)
        self.assertEqual(out["verification"], rc["verification"])

    def test_unknown_upgraded_when_evidence_complete(self):
        rc = _good_receipt()
        rc["verdict"] = "UNKNOWN"
        out, changes = rg.normalize(rc)
        self.assertEqual(out["verdict"], "PASS")
        self.assertTrue(any("UNKNOWN -> PASS" in c for c in changes))

    def test_known_verdict_not_overwritten(self):
        rc = _good_receipt()
        rc["verdict"] = "FAIL"
        out, _ = rg.normalize(rc)
        self.assertEqual(out["verdict"], "FAIL")


class TestScanAndWrite(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="t07_")

    def tearDown(self):
        for name in os.listdir(self.tmp):
            os.remove(os.path.join(self.tmp, name))
        os.rmdir(self.tmp)

    def _put(self, name, payload):
        path = os.path.join(self.tmp, name)
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(payload, fh, ensure_ascii=False)
        return path

    def test_scan_whitelist_skips_non_receipt_json(self):
        self._put("v97_receipt.json", _good_receipt())
        self._put("v98_receipt.json", dict(_good_receipt(), verdict=None))  # 缺 note? verdict 有值但 note 缺
        self._put("daily_gate_20261129.json", {"anything": 1})
        self._put("b8_check.json", {"anything": 1})
        res = rg.scan(self.tmp)
        names = [r["file"] for r in res["rows"]]
        self.assertEqual(names, ["v97_receipt.json", "v98_receipt.json"])
        self.assertEqual(res["total"], 2)

    def test_scan_counts_red(self):
        self._put("v97_receipt.json", _good_receipt())
        bad = _good_receipt()
        bad.pop("verdict")
        self._put("v99_receipt.json", bad)
        res = rg.scan(self.tmp)
        self.assertEqual(res["red"], 1)

    def test_scan_missing_dir_is_empty(self):
        res = rg.scan(os.path.join(self.tmp, "no_such"))
        self.assertEqual((res["total"], res["red"]), (0, 0))

    def test_write_atomic_roundtrip(self):
        payload = dict(_good_receipt(), note="中文说明", verdict="PASS")
        path = os.path.join(self.tmp, "x_receipt.json")
        rg.write_atomic(path, payload)
        with open(path, "rb") as fh:
            raw = fh.read()
        self.assertTrue(raw.endswith(b"\n"))
        self.assertNotIn(b"\r\n", raw)
        with open(path, "r", encoding="utf-8") as fh:
            self.assertEqual(json.load(fh), payload)
        self.assertFalse(os.path.exists(path + ".tmp"))


if __name__ == "__main__":
    unittest.main()
