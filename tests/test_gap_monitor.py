# -*- coding: utf-8 -*-
"""test_gap_monitor — V109 第三波证红样本

五组测试：
  A. 双证书齐备 + gap≤阈值 → stop
  B. 任一证书失效 → continue（不许停）
  C. 非单调突增 → recompute 建议重算
  D. 确定性 + gap 非负 + 校验器可注入
  E. 全流水线：SymmetryDetector quotient → UB；OverlapAmortizer shared_core
     → LB；GapMonitor 逐轮收敛，末轮 stop

封口密语：潮起开门，潮落闭嘴。
"""
import math
import os
import random
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)

from holoaeon.gap_monitor import GapMonitor, DEFAULT_THRESHOLD  # noqa: E402
from holoaeon.compress_operators import (  # noqa: E402
    SymmetryDetector, OverlapAmortizer,
)


def make_known_clusters(n_clusters=5, n_dup=10, dim=8, seed=42):
    """合成数据：植入已知格状结构（与 test_compress_operators 同型）。"""
    rng = random.Random(seed)
    centers = []
    for _ in range(n_clusters):
        c = [rng.uniform(-1, 1) for _ in range(dim)]
        cn = math.sqrt(sum(x * x for x in c))
        centers.append([x / cn for x in c])
    vectors = []
    for c in centers:
        for _ in range(n_dup):
            noise = [rng.uniform(-0.02, 0.02) for _ in range(dim)]
            v = [c[k] + noise[k] for k in range(dim)]
            vn = math.sqrt(sum(x * x for x in v))
            vectors.append([x / vn for x in v])
    return vectors, centers


def _ok_cert(_cert):
    return True


def _bad_cert(_cert):
    return False


class A_StopWhenConverged(unittest.TestCase):
    """A 组：双证书齐备且 gap 收敛 → stop。"""

    def test_a1_stop_at_threshold(self):
        mon = GapMonitor(_ok_cert, _ok_cert, threshold=0.05)
        res = mon.monitor(0.75, 0.72, {"c": 1}, {"c": 2}, seed=1)
        self.assertTrue(res["both_valid"])
        self.assertEqual(res["schedule_signal"], "stop")
        self.assertLessEqual(res["gap"], 0.05)

    def test_a2_continue_while_gap_large(self):
        mon = GapMonitor(_ok_cert, _ok_cert, threshold=0.05)
        res = mon.monitor(1.0, 0.3, {"c": 1}, {"c": 2}, seed=1)
        self.assertTrue(res["both_valid"])
        self.assertEqual(res["schedule_signal"], "continue")
        self.assertGreater(res["gap"], 0.05)


class B_InvalidCertificateContinue(unittest.TestCase):
    """B 组：任一证书失效不许停。"""

    def test_b1_ub_invalid_continue(self):
        mon = GapMonitor(_bad_cert, _ok_cert)
        res = mon.monitor(0.75, 0.72, {"c": 1}, {"c": 2}, seed=1)
        self.assertFalse(res["ub_valid"])
        self.assertFalse(res["both_valid"])
        self.assertEqual(res["schedule_signal"], "continue")

    def test_b2_lb_invalid_continue(self):
        mon = GapMonitor(_ok_cert, _bad_cert)
        res = mon.monitor(0.75, 0.72, {"c": 1}, {"c": 2}, seed=1)
        self.assertFalse(res["lb_valid"])
        self.assertFalse(res["both_valid"])
        self.assertEqual(res["schedule_signal"], "continue")

    def test_b3_invalid_never_stop(self):
        """不变量 1：stop ⇒ both_valid=True（反证：失效不发 stop）。"""
        mon = GapMonitor(_bad_cert, _bad_cert)
        res = mon.monitor(0.1, 0.05, {}, {}, seed=1)
        self.assertNotEqual(res["schedule_signal"], "stop")


class C_NonMonotoneRecompute(unittest.TestCase):
    """C 组：双证书齐备但 gap 突增（非单调）→ recompute。"""

    def test_c1_gap_jump_triggers_recompute(self):
        mon = GapMonitor(_ok_cert, _ok_cert, threshold=0.05)
        res = mon.monitor(0.9, 0.5, {"c": 1}, {"c": 2},
                          seed=1, prev_gap=0.1)
        self.assertTrue(res["both_valid"])
        self.assertEqual(res["schedule_signal"], "recompute")

    def test_c2_monotone_decrease_no_recompute(self):
        mon = GapMonitor(_ok_cert, _ok_cert, threshold=0.05)
        res = mon.monitor(0.8, 0.7, {"c": 1}, {"c": 2},
                          seed=1, prev_gap=0.4)
        self.assertNotEqual(res["schedule_signal"], "recompute")


class D_DeterminismAndBounds(unittest.TestCase):
    """D 组：确定性、gap 非负、校验器可注入。"""

    def test_d1_two_runs_same_digest(self):
        mon = GapMonitor(_ok_cert, _ok_cert)
        r1 = mon.monitor(0.9, 0.5, {"c": 1}, {"c": 2}, seed=3)
        r2 = mon.monitor(0.9, 0.5, {"c": 1}, {"c": 2}, seed=3)
        self.assertEqual(r1["certificate"]["self_digest"],
                         r2["certificate"]["self_digest"])

    def test_d2_gap_nonnegative(self):
        mon = GapMonitor(_ok_cert, _ok_cert)
        res = mon.monitor(1.0, 0.3, {"c": 1}, {"c": 2}, seed=1)
        self.assertGreaterEqual(res["gap"], 0.0)

    def test_d3_validator_injectable(self):
        calls = {"n": 0}

        def count(_cert):
            calls["n"] += 1
            return True

        mon = GapMonitor(count, count)
        mon.monitor(0.9, 0.5, {}, {}, seed=1)
        self.assertEqual(calls["n"], 2)


class E_FullPipelineV109(unittest.TestCase):
    """E 组：V108 商化/摊销 → V109 双轨监控全流水线。"""

    def test_e1_iterative_convergence_then_stop(self):
        """迭代 [(1.0,0.3),(0.9,0.5),(0.8,0.7),(0.75,0.72)]。

        gap 0.7→0.4→0.1→0.03 单调不增；前三轮 continue，末轮 stop。
        """
        mon = GapMonitor(_ok_cert, _ok_cert, threshold=0.05)
        bounds = [(1.0, 0.3), (0.9, 0.5), (0.8, 0.7), (0.75, 0.72)]
        signals = []
        prev_gap = None
        gaps = []
        for ub, lb in bounds:
            res = mon.monitor(ub, lb, {"ub": ub}, {"lb": lb},
                              seed=1, prev_gap=prev_gap)
            signals.append(res["schedule_signal"])
            gaps.append(res["gap"])
            prev_gap = res["gap"]

        self.assertEqual(signals, ["continue", "continue", "continue", "stop"])
        # 单调不增
        for i in range(1, len(gaps)):
            self.assertLessEqual(gaps[i], gaps[i - 1] + 1e-9)
        self.assertLessEqual(gaps[-1], 0.05)

    def test_e2_wires_v108_operators_to_monitor(self):
        """SymmetryDetector quotient → UB；OverlapAmortizer shared_core → LB。"""
        vecs, _ = make_known_clusters(5, 10, 8, seed=42)
        det = SymmetryDetector(threshold=0.95).detect(vecs, seed=1)
        amort = OverlapAmortizer(threshold=0.95).amortize(vecs, seed=1)

        ub = len(det["quotient"])
        lb = len(amort["shared_core"])
        mon = GapMonitor(_ok_cert, _ok_cert, threshold=0.05)
        res = mon.monitor(float(ub), float(lb),
                          det["certificate"], amort["certificate"], seed=1)
        # 流水线可跑通并产出信号；具体 gap 由合成数据决定
        self.assertIn(res["schedule_signal"],
                       {"stop", "continue", "recompute"})
        self.assertGreaterEqual(res["gap"], 0.0)


if __name__ == "__main__":
    unittest.main()
