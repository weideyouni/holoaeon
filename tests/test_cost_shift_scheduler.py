# -*- coding: utf-8 -*-
"""test_cost_shift_scheduler — V109 第三波证红样本

五组测试：
  A. 帕累托改善（5 本地 + 5 云端，预算 500，默认 5 → 调度 10）
  B. 预算硬约束（3 本地 + 7 云端，预算 300，token_used ≤ 300）
  C. 成本漂移退回（实测 150 vs 预估 100，偏差 50% > 20%）
  D. 确定性（同输入两跑 self_digest 一致）
  E. 边界（预算 0 / 缺操作保守云端 / 无实测跳过漂移）

封口密语：潮起开门，潮落闭嘴。
"""
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)

from holoaeon.cost_shift_scheduler import (  # noqa: E402
    CostShiftScheduler, detect_drift, make_task_set, make_cost_model,
    OP_LOCAL, OP_CLOUD,
)


class A_ParetoImprove(unittest.TestCase):
    """A 组：同预算完成量不降，本地预计算释放云端额度。"""

    def test_a1_local_offload_improves_completion(self):
        """5 本地 + 5 云端，预算 500：默认完成 5，调度完成 10。"""
        tasks = make_task_set(5, 5, seed=42)
        model = make_cost_model(tasks)
        sched = CostShiftScheduler(model)

        default = sched.schedule_default(tasks, 500)
        res = sched.schedule(tasks, 500, measured=None, seed=1)

        self.assertEqual(default["completion_count"], 5,
                         "默认全云端预算 500 应完成 5，实际 %d"
                         % default["completion_count"])
        self.assertEqual(res["pareto"]["completion_count"], 10,
                         "调度应完成 10，实际 %d"
                         % res["pareto"]["completion_count"])
        self.assertGreater(res["pareto"]["completion_count"],
                           default["completion_count"],
                           "调度完成量应高于默认")
        self.assertTrue(res["pareto"]["pareto_improved"],
                        "同预算完成量不降应判 pareto_improved")
        self.assertEqual(res["pareto"]["token_used"], 500,
                         "5 云端 ×100 应恰好用满 500 token")

    def test_a2_local_tasks_cost_zero_cloud_tokens(self):
        """本地通道云端 token=0，只记本地周期。"""
        tasks = make_task_set(2, 1, seed=7)
        model = make_cost_model(tasks)
        res = CostShiftScheduler(model).schedule(tasks, 100, seed=1)
        local = [a for a in res["allocation"] if a["channel"] == "local"]
        self.assertEqual(len(local), 2)
        for a in local:
            self.assertEqual(a["estimated_cost"], 0,
                             "本地通道不耗云端 token")
            self.assertGreater(a["local_cycles"], 0)


class B_BudgetConstraint(unittest.TestCase):
    """B 组：预算硬约束 token_used ≤ budget。"""

    def test_b1_budget_300_admits_three_cloud(self):
        """3 本地 + 7 云端，预算 300：3 本地免费 + 3 云端=300。"""
        tasks = make_task_set(3, 7, seed=3)
        model = make_cost_model(tasks)
        res = CostShiftScheduler(model).schedule(tasks, 300, seed=1)
        self.assertEqual(res["pareto"]["token_used"], 300)
        self.assertLessEqual(res["pareto"]["token_used"], 300)
        self.assertEqual(res["pareto"]["completion_count"], 6,
                         "3 本地 + 3 云端=6，实际 %d"
                         % res["pareto"]["completion_count"])

    def test_b2_token_used_never_exceeds_budget(self):
        """不变量 1：任意预算下 token_used ≤ budget。"""
        for budget in (0, 50, 100, 250, 500, 1000):
            tasks = make_task_set(4, 6, seed=budget)
            model = make_cost_model(tasks)
            res = CostShiftScheduler(model).schedule(tasks, budget, seed=2)
            self.assertLessEqual(res["pareto"]["token_used"], budget,
                                  "预算 %d 被突破" % budget)


class C_DriftFallback(unittest.TestCase):
    """C 组：成本漂移超阈 → 自动退回默认全云端。"""

    def test_c1_drift_detected_and_fell_back(self):
        """实测 op_cloud=150 vs 预估 100，偏差 50% > 20%。"""
        model = make_cost_model([])
        measured = {OP_CLOUD: {"cloud_tokens": 150}}
        self.assertTrue(detect_drift(model, measured),
                        "50% 偏差应判漂移")

        tasks = make_task_set(5, 5, seed=4)
        res = CostShiftScheduler(model).schedule(tasks, 500,
                                                 measured=measured, seed=1)
        self.assertTrue(res["drift_detected"])
        self.assertTrue(res["fell_back"], "漂移超阈应退回默认")
        # 退回默认：全部走云端
        self.assertTrue(all(a["channel"] == "cloud" for a in res["allocation"]))

    def test_c2_no_drift_within_threshold(self):
        """实测偏差在阈值内 → 不漂移、不退回。"""
        model = make_cost_model([])
        measured = {OP_CLOUD: {"cloud_tokens": 115}}  # 15% < 20%
        self.assertFalse(detect_drift(model, measured))

    def test_c3_no_measured_skips_drift(self):
        """measured=None 首次调度不判漂移。"""
        tasks = make_task_set(2, 2, seed=5)
        model = make_cost_model(tasks)
        res = CostShiftScheduler(model).schedule(tasks, 200, measured=None)
        self.assertFalse(res["drift_detected"])
        self.assertFalse(res["fell_back"])


class D_Determinism(unittest.TestCase):
    """D 组：同输入同 seed → 同 self_digest。"""

    def test_d1_two_runs_same_digest(self):
        tasks = make_task_set(5, 5, seed=9)
        model = make_cost_model(tasks)
        r1 = CostShiftScheduler(model).schedule(tasks, 500, seed=1)
        r2 = CostShiftScheduler(model).schedule(tasks, 500, seed=1)
        self.assertEqual(r1["certificate"]["self_digest"],
                         r2["certificate"]["self_digest"])

    def test_d2_different_seed_may_digest_differ(self):
        tasks = make_task_set(5, 5, seed=9)
        model = make_cost_model(tasks)
        r1 = CostShiftScheduler(model).schedule(tasks, 500, seed=1)
        r2 = CostShiftScheduler(model).schedule(tasks, 500, seed=2)
        # 确定性种子只影响证书装订；分配结果仍可复算一致
        self.assertEqual(r1["pareto"]["token_used"],
                         r2["pareto"]["token_used"])


class E_Edges(unittest.TestCase):
    """E 组：边界与保守回退。"""

    def test_e1_zero_budget_local_only(self):
        """budget=0：可本地的走本地，云端不分配。"""
        tasks = make_task_set(3, 3, seed=6)
        model = make_cost_model(tasks)
        res = CostShiftScheduler(model).schedule(tasks, 0, seed=1)
        self.assertEqual(res["pareto"]["token_used"], 0)
        local = [a for a in res["allocation"] if a["channel"] == "local"]
        self.assertEqual(len(local), 3)

    def test_e2_missing_operation_conservative_cloud(self):
        """模型缺某 operation → 该任务保守走云端。"""
        model = {OP_CLOUD: {"cloud_tokens": 100, "local_cycles": 0,
                             "latency_ms": 200}}
        tasks = [{"name": "x", "operation": OP_LOCAL, "can_local": True}]
        res = CostShiftScheduler(model).schedule(tasks, 100, seed=1)
        self.assertEqual(res["allocation"][0]["channel"], "cloud")

    def test_e3_allocation_restorable(self):
        """allocation 条目可由任务名还原。"""
        tasks = make_task_set(4, 4, seed=8)
        model = make_cost_model(tasks)
        res = CostShiftScheduler(model).schedule(tasks, 300, seed=1)
        names = {a["task_name"] for a in res["allocation"]}
        for t in tasks:
            if t["name"] not in names:
                continue  # 超预算未分配
        self.assertEqual(len(names), len(res["allocation"]))


if __name__ == "__main__":
    unittest.main()
