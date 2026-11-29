# -*- coding: utf-8 -*-
"""T-09 定向金丝雀：BATCH_TOKEN 正则支持 (QC|QX|ED|FG)-V 前缀。

病灶（先证红）：BATCH_TOKEN 原为 r"V\\d+(?:-[A-Z][\\d.]*)?，无仓前缀支持，
README 批次格若以 `FG-V2` 行首开写，会被 search 截成裸 `V2` → 与派生批次比对误红。
判据：行首前缀号整段取全（不再误截）；前缀号与裸号比较不误红；裸号行为不回归。
"""
import unittest

from holoaeon import claims_gate as G

PREFIXES = ("FG", "QC", "QX", "ED")


class TestT09BatchTokenPrefix(unittest.TestCase):
    def test_prefixed_line_start_not_truncated(self):
        for p in PREFIXES:
            with self.subTest(prefix=p):
                self.assertEqual(
                    G._latest_batch_token("| 最新批次 | **%s-V2 收口** |" % p, "最新批次"),
                    "%s-V2" % p)

    def test_prefixed_vs_bare_no_false_red(self):
        # 金丝雀不写死批次号：取权威源 spec.py::DOC_VERSION 派生号，再套仓前缀，
        # 只验「前缀被归一、与裸号同批次」，升版不误红（V104 起）。
        cur = G._spec_batch_token()
        self.assertTrue(cur, "spec 派生批次号缺失")
        ctx = G._ctx(texts={
            "readme_zh": "| 最新批次 | **FG-%s 前缀等价性金丝雀** |\n" % cur,
            "readme_en": "| Latest batch | **FG-%s prefix-equivalence canary** |\n" % cur,
        })
        self.assertEqual(G.batch_order_monotonic(ctx), [])

    def test_wrong_prefix_token_red(self):
        ctx = G._ctx(texts={
            "readme_zh": "| 最新批次 | **FG-V0 伪批次（错误号）** |\n",
            "readme_en": "| Latest batch | **FG-V0 fake batch (wrong)** |\n",
        })
        ids = [f["id"] for f in G.batch_order_monotonic(ctx)]
        self.assertIn("readme_zh", ids)
        self.assertIn("readme_en", ids)

    def test_bare_token_behavior_unchanged(self):
        self.assertEqual(
            G._latest_batch_token("| 最新批次 | **V87-A.1 子号** |", "最新批次"),
            "V87-A.1")

    def test_real_files_green(self):
        self.assertEqual(G.batch_order_monotonic(G._ctx()), [])


if __name__ == "__main__":
    unittest.main()
