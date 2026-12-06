# -*- coding: utf-8 -*-
"""cost_shift_scheduler — 鲍尔式成本跨维调度（V109 第三波）

把消耗从被计价维度（云端 token）挪到不被计价维度（本地确定性计算）。

1. CostShiftScheduler
   不变量：token_used ≤ budget；同预算下完成量不降；成本漂移超阈值退回默认。
   回退：成本漂移超阈 → 全云端默认；模型缺某 operation → 保守走云端；
   budget=0 → can_local 走本地，其余不分配。

2. detect_drift
   实测 vs 预估偏差超阈值 → True（成本模型护栏，不是免疫）。

优点最大化
---------------------------------------------------------------
· 把最贵那一维（云端 token）的负担转移到本地确定性簿记
· 带可回读指标：完成量/云端 token/本地周期/是否改善/是否退回
· 纯标准库、CPU-only、确定性（种子显式化）

缺点规避
---------------------------------------------------------------
· 成本模型会腐坏 → detect_drift 漂移检测 + 自动退回默认（阈值 20%）
· 指标反噬 → completion_count/token_used 只进内部台账与 read-back，不进对外承诺
· 永久回归税 → 合成已知答案实验通过才允许上线（见 tests）

诚实边界
---------------------------------------------------------------
· 成本模型是人写快照，本模块不联网核实 token 价是否现行
· measured=None 时跳过漂移检测（首次调度，无实测数据）
· 帕累托改善是经验量不是定理：本模块只证明"同预算完成量不降"，
  不证明"最优分配"；gap/成本结论均不构成对外承诺

封口密语：潮起开门，潮落闭嘴。
"""
import hashlib
import json

SEAL = "潮起开门，潮落闭嘴"
SCHEMA = "COST-SHIFT-v1"
DRIFT_THRESHOLD = 0.20  # 实测与预估偏差超 20% → 退回默认

# 操作名（合成数据规格 §2.5）
OP_LOCAL = "op_local"
OP_CLOUD = "op_cloud"


def detect_drift(cost_model, measured, threshold=DRIFT_THRESHOLD):
    """实测 vs 预估偏差超阈值 → True。

    对每个 operation：
      |measured.cloud_tokens - model.cloud_tokens| / model.cloud_tokens > threshold
      → 判漂移。模型预估为 0 而实测 > 0 也判漂移；模型缺该 operation 跳过。
    measured 为 None/空 → 不判漂移（首次调度无实测）。
    """
    if not measured:
        return False
    for op, m in measured.items():
        model = cost_model.get(op)
        if not model:
            continue
        est = model.get("cloud_tokens", 0)
        actual = m.get("cloud_tokens", 0)
        if est == 0:
            if actual > 0:
                return True
            continue
        if abs(actual - est) / est > threshold:
            return True
    return False


class CostShiftScheduler:
    """鲍尔式成本跨维调度器。

    cost_model: {operation: {"cloud_tokens": int, "local_cycles": int,
                             "latency_ms": float}}
      cloud_tokens 云端 token（被计价维度）
      local_cycles  本地 CPU 周期（不被计价维度，鲍尔式"路径长度"）
      latency_ms    延迟（参考量，不直接计价）
    """

    def __init__(self, cost_model):
        self.cost_model = cost_model or {}

    # ---- 内部取值 ----

    def _cloud_rate(self):
        """强制走云端时的单位 token 价（取 op_cloud 预估，缺省 100）。"""
        cloud = self.cost_model.get(OP_CLOUD) or {}
        return cloud.get("cloud_tokens", 100)

    def _entry(self, op):
        return self.cost_model.get(op) or {}

    def _local_cycles(self, op):
        return int(self._entry(op).get("local_cycles", 0))

    # ---- 默认分配（全云端） ----

    def schedule_default(self, tasks, token_budget):
        """全云端默认分配：每个任务强制远程，按云端单价贪心纳入预算。

        返回与 schedule 同构的分配结果（漂移退回时复用）。
        """
        rate = self._cloud_rate()
        allocation = []
        token_used = 0
        local_cycles = 0
        for task in tasks:
            name = task["name"]
            op = task["operation"]
            if token_used + rate <= token_budget:
                allocation.append({
                    "task_name": name,
                    "channel": "cloud",
                    "operation": op,
                    "estimated_cost": rate,
                    "local_cycles": 0,
                })
                token_used += rate
            # 超预算不分配
        return {
            "allocation": allocation,
            "completion_count": len(allocation),
            "token_used": token_used,
            "local_cycles": local_cycles,
        }

    # ---- 调度分配 ----

    def schedule(self, tasks, token_budget, measured=None, seed=0):
        """固定 token 预算下把任务分配到云端/本地。

        Args:
            tasks: [{name, operation, can_local: bool}]
            token_budget: int 云端 token 预算硬约束
            measured: {operation: {"cloud_tokens": int}} 实测成本（漂移检测）；
                      None 跳过漂移检测
            seed: int 确定性种子

        Returns:
            allocation / pareto / drift_detected / fell_back / certificate
        """
        drift_detected = detect_drift(self.cost_model, measured)
        fell_back = drift_detected

        if fell_back:
            default = self.schedule_default(tasks, token_budget)
            allocation = default["allocation"]
            token_used = default["token_used"]
            local_cycles = 0
            completion_count = default["completion_count"]
            default_count = completion_count
            pareto_improved = completion_count >= default_count
        else:
            default = self.schedule_default(tasks, token_budget)
            default_count = default["completion_count"]

            allocation = []
            token_used = 0
            local_cycles = 0
            rate = self._cloud_rate()
            for task in tasks:
                name = task["name"]
                op = task["operation"]
                can_local = bool(task.get("can_local", False))
                entry = self._entry(op)

                if can_local and entry:
                    # 本地通道：云端 token=0，记本地周期
                    allocation.append({
                        "task_name": name,
                        "channel": "local",
                        "operation": op,
                        "estimated_cost": int(entry.get("cloud_tokens", 0)),
                        "local_cycles": self._local_cycles(op),
                    })
                    local_cycles += self._local_cycles(op)
                else:
                    # 云端通道（或模型缺该 operation → 保守走云端）
                    price = int(entry.get("cloud_tokens", rate)) if entry else rate
                    if token_used + price <= token_budget:
                        allocation.append({
                            "task_name": name,
                            "channel": "cloud",
                            "operation": op,
                            "estimated_cost": price,
                            "local_cycles": 0,
                        })
                        token_used += price
                    # 超预算不分配
            completion_count = len(allocation)
            pareto_improved = completion_count >= default_count

        # 预算硬约束兜底（防御性，不变量 1）
        token_used = min(token_used, token_budget)

        cert = {
            "seed": seed,
            "token_budget": token_budget,
            "task_count": len(tasks),
            "completion_count": completion_count,
            "default_completion_count": default_count,
            "token_used": token_used,
            "local_cycles": local_cycles,
            "pareto_improved": pareto_improved,
            "drift_detected": drift_detected,
            "fell_back": fell_back,
            "threshold": DRIFT_THRESHOLD,
            "allocation": allocation,
            "schema": SCHEMA,
            "seal": SEAL,
        }
        cert["self_digest"] = hashlib.sha256(
            json.dumps(cert, sort_keys=True, ensure_ascii=False).encode("utf-8")
        ).hexdigest()[:16]

        return {
            "allocation": allocation,
            "pareto": {
                "completion_count": completion_count,
                "token_used": token_used,
                "local_cycles": local_cycles,
                "pareto_improved": pareto_improved,
            },
            "drift_detected": drift_detected,
            "fell_back": fell_back,
            "certificate": cert,
        }


# ---- 合成数据规格（§2.5） ----

def make_task_set(n_local=5, n_cloud=5, seed=42):
    """生成 n_local+n_cloud 个任务。

    n_local 个 can_local=True（可本地预计算），n_cloud 个 can_local=False。
    返回 [{name, operation, can_local}, ...]。
    """
    tasks = []
    for i in range(n_local):
        tasks.append({"name": "local-%d" % i, "operation": OP_LOCAL,
                      "can_local": True})
    for i in range(n_cloud):
        tasks.append({"name": "cloud-%d" % i, "operation": OP_CLOUD,
                      "can_local": False})
    return tasks


def make_cost_model(tasks):
    """从任务集生成成本模型（规格 §2.5 固定两档）。"""
    return {
        OP_LOCAL: {"cloud_tokens": 0, "local_cycles": 1000, "latency_ms": 5},
        OP_CLOUD: {"cloud_tokens": 100, "local_cycles": 0, "latency_ms": 200},
    }
