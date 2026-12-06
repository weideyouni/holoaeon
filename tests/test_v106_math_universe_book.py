# -*- coding: utf-8 -*-
"""V106 数学宇宙第三部书引擎（math_universe_book）主套单测。

覆盖：十卷三百章台账 / 数学手册全域映射 / 军团席位 / 五人组 / 去AI味闸 /
实测字数 / 断点续跑 / 进度诚实 / 指纹确定性。全部确定性、零网络、零写盘。
"""
from __future__ import annotations

import unittest


class TestMathUniverseBook(unittest.TestCase):
    def test_01_selftest_pass(self):
        from holoaeon.math_universe_book import selftest
        st = selftest()
        self.assertEqual(st["verdict"], "PASS")
        self.assertEqual(st["failed"], [])

    def test_02_ledger_300(self):
        from holoaeon.math_universe_book import build_ledger, N_CHAPTERS, N_VOLUMES, CHAPTERS_PER_VOLUME
        led = build_ledger()
        self.assertEqual(len(led), 300)
        self.assertEqual(N_VOLUMES * CHAPTERS_PER_VOLUME, N_CHAPTERS)
        self.assertEqual(len({r["id"] for r in led}), 300)

    def test_03_target_three_million(self):
        from holoaeon.math_universe_book import TARGET_TOTAL, N_CHAPTERS, WORDS_PER_CHAPTER
        self.assertEqual(TARGET_TOTAL, 3_000_000)
        self.assertEqual(N_CHAPTERS * WORDS_PER_CHAPTER, TARGET_TOTAL)

    def test_04_every_volume_30_chapters(self):
        from holoaeon.math_universe_book import VOLUMES, CHAPTERS_PER_VOLUME
        self.assertEqual(len(VOLUMES), 10)
        for v in VOLUMES:
            self.assertEqual(len(v["chapters"]), CHAPTERS_PER_VOLUME)
            for title, topic in v["chapters"]:
                self.assertTrue(title.strip())
                self.assertTrue(topic)

    def test_05_legions_and_seats(self):
        from holoaeon.math_universe_book import LEGIONS, LEGION_TOTAL, FIVE_SEATS
        self.assertEqual(LEGION_TOTAL, 66 + 133 + 199)
        self.assertEqual([l["seats"] for l in LEGIONS], [66, 133, 199])
        self.assertEqual(len(FIVE_SEATS), 5)

    def test_06_ai_flavor_gate(self):
        from holoaeon.math_universe_book import ai_flavor_scan
        self.assertFalse(ai_flavor_scan("HoloAeon的1331矩阵启动了")["ok"])
        self.assertFalse(ai_flavor_scan("综上所述，让我们一起探索")["ok"])
        self.assertTrue(ai_flavor_scan("小狐狸提起灯笼，星屑在草叶上发光。")["ok"])

    def test_07_word_count_measured(self):
        from holoaeon.math_universe_book import count_words
        self.assertEqual(count_words("你好 世界\n"), 4)
        self.assertEqual(count_words(""), 0)

    def test_08_resume_next_batch(self):
        from holoaeon.math_universe_book import build_ledger, next_batch
        led = build_ledger()
        nb = next_batch(led, 3)
        self.assertEqual(len(nb), 3)
        self.assertTrue(all(r["state"] == "planned" for r in nb))
        self.assertEqual(nb[0]["id"], "MU3-V01-C01")

    def test_09_progress_honest(self):
        from holoaeon.math_universe_book import build_ledger, progress
        led = build_ledger()
        p = progress(led)
        self.assertEqual(p["words_written"], 0)
        self.assertEqual(p["chapters_written"], 0)
        self.assertEqual(p["chapters_planned"], 300)
        self.assertEqual(p["target_words"], 3_000_000)

    def test_10_digest_deterministic(self):
        from holoaeon.math_universe_book import build_ledger, digest
        led = build_ledger()
        self.assertEqual(digest(led), digest(led))
        self.assertEqual(len(digest(led)), 16)

    def test_11_state_machine_forward_only(self):
        from holoaeon.math_universe_book import STATES
        self.assertEqual(STATES, ("planned", "drafting", "written", "polished", "sealed"))

    def test_12_math_handbook_coverage(self):
        # 数学手册全域关键词须在台账知识点中出现
        from holoaeon.math_universe_book import build_ledger
        topics = " ".join(r["topic"] for r in build_ledger())
        for kw in ("素数", "方程", "三角形", "导数", "积分", "矩阵", "特征值",
                   "概率", "贝叶斯", "正态分布", "集合", "图论", "微分方程",
                   "混沌", "凸函数", "拉格朗日", "KKT", "傅里叶", "泰勒", "极限"):
            self.assertIn(kw, topics, kw)


if __name__ == "__main__":
    unittest.main()