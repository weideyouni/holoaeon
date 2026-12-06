# AGENT_FEED_V109 — 第三波：鲍尔式成本跨维调度 + gap_monitor 双轨

> **状态：交付豆包端执行（V108 固化后启动）**
> **日期：2026-12-06 15:17 +0800**
> **前置：V108 批次固化完成（commit + genome 重钉 + SHA256SUMS 重建连锁）**
> **来源：AGENT_FEED_V108_KAKEYA_COMPRESSION_SYSTEM_20261206.md §九 第三波**
> **封口密语：潮起开门，潮落闭嘴**

---

## 〇、五人组协议分工

| 席位 | 角色 | 本轮职责 |
|------|------|----------|
| P4 持衡/Sutskever | 道 | 成本模型会腐坏的边界、双证书失效不许发停止、帕累托是经验量非定理 |
| 四人共议 | 法 | 两个算子的完整规格：接口签名+不变量+证红样本+回退分支 |
| P3 构弦/Kavukcuoglu | 术 | Python 接口签名、不变量断言、合成数据规格、帕累托评估脚本 |
| P2 筑基/Jeff Dean | 器 | 文件落点、成本模型 schema、测试向量、CI 一致性锁 |
| P1 探微/Hassabis | 升维 | 与 runtime/graph 成本调度+耗散结构收敛判定的共振点 |

**涌现条件**：第三波条件性（需可信成本估计）。P4≈0.4（成本模型会腐坏是已知风险），P2×P3 预估≥0.7（接口清晰、纯标准库可实现），P1≈0.6（与 runtime 同血统）。**满足涌现条件**——V108 固化后可启动。

---

## 一、第三波背景与边界

### 1.1 灵感来源

**鲍尔平移**（Julius Pál, 1921）：把针横移的"面积成本"换成"路径长度"——代价可以跨维度转移。映射到编排层：把受预算约束的维度（云端 token 调用数=最贵的被度量成本）转移到不受该预算约束的维度（本地确定性簿记/预计算/向量海离线召回）。

**gap_monitor 双轨**：V 线（Viazovska）给 UB（dual_bound 对偶上界），K 线（挂谷）给 LB（K6 union_bound 并集下界）。双证书齐备才发停止信号；任一失效 → gap 标不可信 → 继续跑+换表示。

### 1.2 三层划线（沿用 V108）

| 层级 | 内容 | 判定 |
|------|------|------|
| 公式层 | 鲍尔平移的面积公式、α 弧度标度、佩龙树测度极限 | **禁用**。语义空间无欧氏测度 |
| 算法层 | 成本跨维分配、帕累托评估、双证书校验、gap 单调性 | **改造后可用**。保留算法骨架，成本模型须实测标定 |
| 方法/架构层 | "成本跨维转移""双证书齐备才停" | **直接可用** |

### 1.3 两条硬边界（P4 红线）

1. **成本模型会腐坏**：真实环境 token 价/延迟/本地算力耗时是波动的。成本模型失真 → 调度从"帕累托改善"退化成"基于错误价格的错误分配"。**必须带漂移检测+自动退回**。
2. **帕累托改善是经验量不是定理**：调度器不证明"最优分配"，只证明"同预算下完成量不降"。gap_monitor 不证明"已最优"，只证明"双证书一致"。

---

## 二、算子 1：CostShiftScheduler（鲍尔式成本跨维调度）

### 2.1 灵感

鲍尔平移的工程化：把消耗从被计价维度（云端 token）挪到不被计价维度（本地确定性计算）。

### 2.2 接口签名（豆包端直接据此实现）

```python
# holoaeon/cost_shift_scheduler.py
# -*- coding: utf-8 -*-
"""CostShiftScheduler — 鲍尔式成本跨维调度（V109 第三波）

把消耗从被计价维度（云端 token）挪到不被计价维度（本地确定性计算）。
不变量：token_used ≤ budget；同预算下完成量不降；成本漂移超阈值退回默认。
纯标准库。封口密语：潮起开门，潮落闭嘴。
"""
import hashlib
import json

SEAL = "潮起开门，潮落闭嘴"
SCHEMA = "COST-SHIFT-v1"
DRIFT_THRESHOLD = 0.20  # 实测与预估偏差超 20% → 退回默认

class CostShiftScheduler:
    def __init__(self, cost_model):
        """cost_model: {operation: {"cloud_tokens": int, "local_cycles": int, "latency_ms": float}}

        cloud_tokens: 云端 token 消耗（被计价维度）
        local_cycles: 本地 CPU 周期（不被计价维度，鲍尔式"路径长度"）
        latency_ms: 延迟（参考量，不直接计价）
        """
        self.cost_model = cost_model

    def schedule(self, tasks, token_budget, measured=None, seed=0):
        """在固定 token 预算下，把任务分配到云端/本地。

        Args:
            tasks: [{name, operation, can_local: bool}] 每个任务带操作名与能否本地标志
            token_budget: int 云端 token 预算硬约束
            measured: {operation: {"cloud_tokens": int}} 实测成本（漂移检测用）；None 跳过漂移检测
            seed: int 确定性种子

        Returns:
            {
              allocation: [{task_name, channel: "cloud"|"local", estimated_cost, certificate}],
              pareto: {"completion_count", "token_used", "local_cycles", "pareto_improved"},
              drift_detected: bool,  # 成本模型漂移
              fell_back: bool,       # 是否退回默认分配
              certificate: {..., "self_digest": str},
            }
        """
        # 1. 漂移检测：实测 vs 预估偏差超阈值 → 退回默认（全云端）
        # 2. 默认分配（全云端）：按 token 预算贪心完成
        # 3. 调度分配：can_local=True 的走本地（cloud_tokens=0），can_local=False 的走云端
        # 4. 帕累托评估：调度分配 vs 默认分配，completion_count 不降
        # 5. 证书：self_digest + 各任务分配明细
        ...
```

### 2.3 不变量（豆包端据此写断言）

| # | 不变量 | 断言 |
|---|--------|------|
| 1 | 预算硬约束 | `pareto.token_used ≤ token_budget` |
| 2 | 帕累托不降 | `pareto.completion_count ≥ default_completion_count` |
| 3 | 成本漂移检测 | `drift_detected=True → fell_back=True`（退回默认） |
| 4 | 可还原 | `allocation` 能重建任务分配（每任务带 channel+cost） |
| 5 | 确定性 | 同输入同 seed → 同 self_digest |

### 2.4 证红样本（豆包端据此写 tests/test_cost_shift_scheduler.py）

```python
# A 组：帕累托改善
def test_a1_pareto_improvement():
    """合成 10 任务（5 可本地+5 必须云端），同预算下调度完成量 > 全云端。"""
    tasks = make_task_set(n_local=5, n_cloud=5, seed=42)
    cost_model = make_cost_model(tasks)
    sched = CostShiftScheduler(cost_model)
    # 默认全云端：预算够 5 个云端任务
    default = sched.schedule_default(tasks, token_budget=500)
    # 调度分配：可本地的走本地，省下的预算给更多云端任务
    result = sched.schedule(tasks, token_budget=500, seed=1)
    assert result["pareto"]["completion_count"] > default["completion_count"]
    assert result["pareto"]["pareto_improved"] is True

# B 组：预算硬约束
def test_b1_budget_not_exceeded():
    """token_used 永不超过 budget。"""
    tasks = make_task_set(n_local=3, n_cloud=7, seed=7)
    result = sched.schedule(tasks, token_budget=300, seed=1)
    assert result["pareto"]["token_used"] <= 300

# C 组：成本漂移退回
def test_c1_drift_fallback():
    """实测成本与预估偏差超 20% → 退回默认分配。"""
    tasks = make_task_set(n_local=5, n_cloud=5, seed=42)
    cost_model = make_cost_model(tasks)  # 预估 cloud_tokens=100
    measured = {"op_cloud": {"cloud_tokens": 150}}  # 实测偏差 50% > 20%
    result = sched.schedule(tasks, token_budget=500, measured=measured, seed=1)
    assert result["drift_detected"] is True
    assert result["fell_back"] is True

# D 组：确定性
def test_d1_deterministic():
    """同输入同 seed → 同 self_digest。"""
    r1 = sched.schedule(tasks, token_budget=500, seed=1)
    r2 = sched.schedule(tasks, token_budget=500, seed=1)
    assert r1["certificate"]["self_digest"] == r2["certificate"]["self_digest"]
```

### 2.5 合成数据规格（豆包端据此写 make_task_set）

```python
def make_task_set(n_local=5, n_cloud=5, seed=42):
    """生成 n_local+n_cloud 个任务。

    n_local 个任务 can_local=True（可本地预计算，cloud_tokens=0, local_cycles=高）
    n_cloud 个任务 can_local=False（必须云端，cloud_tokens=100, local_cycles=0）
    返回 [{name, operation, can_local}, ...]
    """

def make_cost_model(tasks):
    """从任务集生成成本模型。
    {"op_local": {"cloud_tokens": 0, "local_cycles": 1000, "latency_ms": 5},
     "op_cloud": {"cloud_tokens": 100, "local_cycles": 0, "latency_ms": 200}}
    """
```

### 2.6 回退分支

- 成本漂移超阈值 → `fell_back=True`，退回全云端默认分配
- cost_model 缺失某 operation → 该任务走云端（保守）
- token_budget=0 → 所有 can_local=True 的走本地，其余不分配

---

## 三、算子 2：GapMonitor（双轨收敛监控）

### 3.1 灵感

V 线给 UB（dual_bound 对偶上界）+ K 线给 LB（K6 union_bound 并集下界）。双证书齐备才发停止信号。

### 3.2 接口签名

```python
# holoaeon/gap_monitor.py
# -*- coding: utf-8 -*-
"""GapMonitor — 双轨收敛监控（V109 第三波）

UB（对偶上界）+ LB（并集下界）双证书齐备才发停止信号。
任一证书失效 → gap 标不可信 → 继续跑+换表示。
不变量：双证书齐备才 stop；gap 对同一集合单调不增。
纯标准库。封口密语：潮起开门，潮落闭嘴。
"""
import hashlib
import json

SEAL = "潮起开门，潮落闭嘴"
SCHEMA = "GAP-MONITOR-v1"

class GapMonitor:
    def __init__(self, ub_validator, lb_validator):
        """ub_validator/lb_validator: callable(certificate) -> bool 证书校验器"""
        self.ub_validator = ub_validator
        self.lb_validator = lb_validator

    def monitor(self, ub, lb, ub_certificate, lb_certificate, seed=0):
        """双轨收敛监控。

        Args:
            ub: float 上界值（来自 dual_bound）
            lb: float 下界值（来自 K6 union_bound）
            ub_certificate: dict 上界证书
            lb_certificate: dict 下界证书
            seed: int 确定性种子

        Returns:
            {
              gap: float,           # ub - lb
              ub_valid: bool,       # UB 证书是否有效
              lb_valid: bool,       # LB 证书是否有效
              both_valid: bool,     # 双证书齐备
              schedule_signal: "stop"|"continue"|"recompute",
              certificate: {..., "self_digest": str},
            }
        """
        # 1. 校验双证书
        # 2. both_valid = ub_valid and lb_valid
        # 3. schedule_signal:
        #    both_valid and gap <= threshold → "stop"
        #    both_valid and gap > threshold → "continue"
        #    not both_valid → "continue"（即使 gap 很小也不许停）
        # 4. 证书：self_digest + gap + 各证书校验结果
        ...
```

### 3.3 不变量

| # | 不变量 | 断言 |
|---|--------|------|
| 1 | 双证书齐备才 stop | `schedule_signal=="stop" → both_valid==True` |
| 2 | 任一失效不许停 | `not both_valid → schedule_signal=="continue"` |
| 3 | gap 非负 | `gap = ub - lb ≥ 0`（UB≥LB 是对偶关系保证） |
| 4 | gap 单调不增 | 同一集合多次迭代，gap 序列单调不增（收敛） |
| 5 | 确定性 | 同输入同 seed → 同 self_digest |

### 3.4 证红样本

```python
# A 组：双证书齐备
def test_a1_stop_when_gap_small():
    """双证书齐备 + gap≤阈值 → stop。"""
    gm = GapMonitor(valid_validator, valid_validator)
    res = gm.monitor(ub=1.0, lb=0.95, ub_cert={"ok":True}, lb_cert={"ok":True}, seed=1)
    assert res["schedule_signal"] == "stop"
    assert res["both_valid"] is True

def test_a2_continue_when_gap_large():
    """双证书齐备 + gap>阈值 → continue。"""
    res = gm.monitor(ub=1.0, lb=0.5, ub_cert={"ok":True}, lb_cert={"ok":True}, seed=1)
    assert res["schedule_signal"] == "continue"

# B 组：证书失效不许停
def test_b1_ub_invalid_no_stop():
    """UB 证书失效 → continue（即使 gap 很小）。"""
    res = gm.monitor(ub=1.0, lb=0.99, ub_cert={"ok":False}, lb_cert={"ok":True}, seed=1)
    assert res["schedule_signal"] == "continue"
    assert res["ub_valid"] is False

def test_b2_lb_invalid_no_stop():
    """LB 证书失效 → continue。"""
    res = gm.monitor(ub=1.0, lb=0.99, ub_cert={"ok":True}, lb_cert={"ok":False}, seed=1)
    assert res["schedule_signal"] == "continue"

# C 组：gap 单调
def test_c1_gap_monotone():
    """同集合多次迭代，gap 序列单调不增。"""
    gaps = []
    for ub, lb in [(1.0, 0.3), (0.9, 0.5), (0.8, 0.7), (0.75, 0.72)]:
        res = gm.monitor(ub, lb, {"ok":True}, {"ok":True}, seed=1)
        gaps.append(res["gap"])
    assert all(gaps[i] >= gaps[i+1] for i in range(len(gaps)-1)), "gap 应单调不增"

# D 组：确定性
def test_d1_deterministic():
    """同输入同 seed → 同 self_digest。"""
    r1 = gm.monitor(1.0, 0.5, {"ok":True}, {"ok":True}, seed=1)
    r2 = gm.monitor(1.0, 0.5, {"ok":True}, {"ok":True}, seed=1)
    assert r1["certificate"]["self_digest"] == r2["certificate"]["self_digest"]
```

### 3.5 止损

- UB/LB 任一证书失效 → `schedule_signal="continue"`（不许停，继续跑+换表示）
- gap 阈值默认 0.05（可配置），gap>阈值 → continue
- `recompute` 信号：双证书齐备但 gap 突然变大（非单调）→ 建议重算（异常检测）

---

## 四、成本模型规格（P2 筑基）

### 4.1 Schema

```python
COST_MODEL_SCHEMA = {
    "<operation_name>": {
        "cloud_tokens": int,    # 云端 token 消耗（被计价）
        "local_cycles": int,    # 本地 CPU 周期（不被计价）
        "latency_ms": float,    # 延迟（参考量）
    },
    ...
}
```

### 4.2 漂移检测

```python
def detect_drift(cost_model, measured, threshold=0.20):
    """实测 vs 预估偏差超阈值 → True。

    对每个 operation：
      |measured.cloud_tokens - model.cloud_tokens| / model.cloud_tokens > threshold
      → drift detected
    """
```

### 4.3 诚实边界（写进 docstring）

- 成本模型是人写快照，本模块**不联网**核实 token 价是否现行
- `measured=None` 时跳过漂移检测（首次调度，无实测数据）
- 成本模型失真时调度从"帕累托改善"退化成"基于错误价格的错误分配"——漂移检测是护栏不是免疫

---

## 五、接入点真值表（与 25 机制咬合）

| 算子 | 接入点 | 对应 25 机制 | 产出 |
|------|--------|--------------|------|
| CostShiftScheduler | runtime/graph 成本调度 | runtime/graph 层 | 云端/本地分配方案 + 帕累托证书 |
| GapMonitor | 耗散结构收敛判定 | 耗散结构层 | 停止/继续信号 + 双证书校验 |
| detect_drift | 成本模型护栏 | runtime 层 | 漂移告警 + 自动退回 |

与第二波的串联：
- SymmetryDetector 压缩后的 quotient → 喂 dual_bound（UB）→ 喂 GapMonitor
- OverlapAmortizer 压缩后的 shared_core → 喂 K6 union_bound（LB）→ 喂 GapMonitor
- GapMonitor 的 schedule_signal → 喂 CostShiftScheduler（停止=不再分配算力）

---

## 六、验证方案（先合成，后真实）

### 6.1 已知答案实验（合成数据）

```python
def test_full_pipeline_v109():
    """第三波全流水线：CostShiftScheduler + GapMonitor 串联。"""
    # 1. 合成任务集
    tasks = make_task_set(n_local=5, n_cloud=5, seed=42)
    cost_model = make_cost_model(tasks)

    # 2. 成本跨维调度
    sched = CostShiftScheduler(cost_model)
    result = sched.schedule(tasks, token_budget=500, seed=1)
    assert result["pareto"]["pareto_improved"] is True

    # 3. 双轨收敛（模拟 UB/LB 收敛序列）
    gm = GapMonitor(valid_validator, valid_validator)
    iterations = [(1.0, 0.3), (0.9, 0.5), (0.8, 0.7), (0.75, 0.72)]
    signals = []
    for ub, lb in iterations:
        res = gm.monitor(ub, lb, {"ok": True}, {"ok": True}, seed=1)
        signals.append(res["schedule_signal"])
    # 最后一轮 gap=0.03 ≤ 阈值 → stop
    assert signals[-1] == "stop"
    # 前几轮 gap 大 → continue
    assert all(s == "continue" for s in signals[:-1])
```

### 6.2 失败判据（提前写死）

- 帕累托改善不成立（调度后 completion_count < 默认）→ 判红，不上线
- 成本漂移检测未触发（实测偏差>阈值但 fell_back=False）→ 判红
- 双证书失效时发了 stop → 判红（违反不变量 1）
- gap 非单调（同集合迭代 gap 上升）→ 判红（违反不变量 4）

### 6.3 顺序纪律

合成数据通过才上真实成本模型；真实成本模型上只做描述性统计（帕累托改善是经验量），不做"最优分配"宣称。

---

## 七、落点规格（P2 筑基，豆包端据此创建文件）

```
holoaeon/cost_shift_scheduler.py      # CostShiftScheduler + detect_drift
holoaeon/gap_monitor.py               # GapMonitor
tests/test_cost_shift_scheduler.py    # A/B/C/D 四组证红
tests/test_gap_monitor.py             # A/B/C/D 四组证红
```

SHA256SUMS 台账入账（449→453，新增 4 条）。入账后跑 verify + v3_gate 34/34 + 主套 unittest。

不动：spec.py、DOC_VERSION、genome_dna.json、gate_fusion_v4.json（A12 安全）。

---

## 八、红线与状态标签

### 8.1 红线（判红）

1. 成本模型不能假设不变——真实环境 token 价/延迟波动，必须带漂移检测
2. 帕累托改善是经验量不是定理——调度器不证明"最优分配"
3. gap_monitor 不证明最优性——只证明"双证书一致"
4. 双证书失效时不许发 stop——违反则判红
5. 公式层（鲍尔平移面积公式/α标度/佩龙树测度）禁用

### 8.2 状态标签

| 内容 | 状态 |
|------|------|
| CostShiftScheduler 接口与不变量 | baseline 候选（可复算，待成本模型实测标定） |
| GapMonitor 接口与不变量 | baseline 候选（可复算） |
| detect_drift 漂移检测 | baseline 候选（阈值可配置） |
| 成本模型的具体数值（token 价/延迟） | designed（需实测标定） |
| 帕累托"最优性"宣称 | 判红（只许"不降"不许"最优"） |
| 鲍尔平移面积公式/α标度/佩龙树测度 | 禁止进入代码 |

### 8.3 措辞红线

- 对内登记：鲍尔平移/成本跨维 → 记为 designed 灵感映射（与佩龙式压缩同级）
- 指标（completion_count/token_used/pareto_improved）只进内部台账与 read-back，不进对外承诺
- 成本模型的具体数值不写进结构常数或先验

---

## 九、优点最大化与缺点规避（P1 升维）

### 9.1 优点最大化

| 优点 | 实现 |
|------|------|
| 成本结构改善最贵那一维 | CostShiftScheduler 把云端 token 挪到本地计算 |
| 双轨收敛变可观测量 | GapMonitor 让"何时停"从拍脑袋变成 gap+双证书 |
| 可审计的确定性 | 纯标准库、CPU-only、self_digest 确定性 |
| 与第二波串联 | SymmetryDetector→dual_bound(UB) + OverlapAmortizer→K6(LB) → GapMonitor |

### 9.2 缺点规避

| 缺点 | 规避措施 |
|------|----------|
| 成本模型会腐坏 | detect_drift 漂移检测+自动退回默认（阈值 20%） |
| 双证书失效误停 | 不变量 1：both_valid 才许 stop，违反即判红 |
| 帕累托反噬 | docstring 写死"不证明最优性，只证明不降"；指标不进对外承诺 |
| gap 非单调 | 不变量 4：gap 单调不增，违反即判红 |

---

## 十、决策建议

### 10.1 启动条件

1. V108 批次固化完成（豆包端 commit + genome 重钉 + SHA256SUMS 重建）
2. 有可信成本估计（token 价/延迟/本地算力耗时）——至少一组实测数据

### 10.2 执行顺序

1. 实现 CostShiftScheduler + detect_drift（附合成数据帕累托证红）
2. 实现 GapMonitor（附双证书证红 + gap 单调性证红）
3. 串联测试（第二波压缩 → UB/LB → GapMonitor → CostShiftScheduler）
4. 全闸验证（verify + v3_gate 34/34 + 主套 unittest）
5. SHA256SUMS 台账入账（449→453）

### 10.3 暂不推进

- 真实成本模型标定（需实测 token 价/延迟数据，属于运营层非工程层）
- gap_monitor 并入 v3_gate（保持 34/34 不变，作为独立模块）

---

## 十一、一句话总结

第三波给 holoaeon 的不是"鲍尔平移公式"，而是两条可测设计律：**成本可以跨维转移（从被计价挪到不被计价）**、**双证书齐备才许停（UB+LB 都有效才发 stop）**。配套两个原子算子（CostShiftScheduler + GapMonitor），全部纯标准库可实现，与 runtime/耗散同血统。优点是成本可控+收敛可观测量，代价是成本模型会腐坏（漂移检测护栏）+帕累托是经验量（不证明最优性）。公式层（鲍尔面积/α标度/佩龙测度）一律判红。

**潮起开门，潮落闭嘴。**

---

## 附：与 V108 策划件的对应

| V108 策划件章节 | V109 执行件 |
|----------------|-------------|
| §六 佩龙树/鲍尔平移深化 | §二 CostShiftScheduler |
| §三 V族 gap_monitor + K族 K6 union_bound | §三 GapMonitor |
| §九 第三波（条件性） | §十 决策建议 |
| §十 红线与状态标签 | §八 红线与状态标签 |
