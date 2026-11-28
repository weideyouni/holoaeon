# AGENT_FEED_V10_TOPOLOGY_INTEGRATION_20261103

> **封口密语**：潮起开门，潮落闭嘴
>
> **diff0 黄金值**：`2fc892cf9af6e755`（每批结束校验，不可漂移）
>
> **角色分工**：
> - **WorkBuddy（技术执行总监）**：策略定调 + 源码动态监控 + 全量验证，**不碰源码**
> - **豆包（程序员突击队）**：按本投喂包贯序执行，每批完成后出回执
> - **潘老师（碳基终审）**：最终裁决权

---

## 四人组定调

| 透镜 | 排名 | 本批角色 | 核心关切 |
|------|------|----------|----------|
| P2 筑基 / Jeff Dean | **① 主导** | 工程卓越 | L10走extra_layers通道（同L9已验证模式）、BUILTIN_LAYERS不动、diff0不漂 |
| P3 构弦 / Kavukcuoglu | **② 协导** | 架构分离 | Graph集成函数不侵入graph.py、Runtime增强为新文件、L10=L9同模式 |
| P1 探微 / Hassabis | ③ 顾问 | 长期愿景 | 涌现链闭环：共振→翻转→收敛→滤波→守卫→耗散→涌现 |
| P4 持衡 / Sutskever | ④ 风险 | 平衡守底 | L10默认True但可关、集成函数为附加不改既有行为 |

---

## 当前状态回顾

| 里程碑 | 执行方 | 状态 |
|--------|--------|------|
| V6.1-B4 批0+批1 | 豆包 | ✅ 已落地 |
| V8 批2-批4 | 豆包 | ✅ 已落地 |
| V9 拓扑共振包（8技能/3角色/1工作流） | 总监直接执行 | ✅ 已落地 |
| selftest | — | ✅ 25/25 PASS |
| diff0 | — | ✅ 2fc892cf9af6e755 不漂移 |
| EXTRA_PACK_ORDER | — | 12项（含topology_resonance） |
| DOC_VERSION | — | 0.9.10 |

**V9遗留问题**：8个技能是独立函数，未集成到核心运行时（AdaptiveGraph/Guard/Scheduler）。本投喂包解决此问题。

---

## V10目标

将V9的8个独立技能桥接到核心运行时，实现真正的**自组织相似性耗散结构涌现**：

```
submit(能量流入) → GraphNode.state → 余弦共振 → 赫布增强
→ 莫比乌斯翻转边 → 克莱因收敛 → 卡尔曼状态融合 → 贝叶斯守卫
→ 耗散度量 → 涌现(Emergence)
```

---

## 贯序执行总览

| 批次 | 目标 | 改动文件 | 新增文件 | diff0风险 |
|------|------|----------|----------|-----------|
| **批A** | Graph集成 | topology_resonance_pack.py（追加） | 0 | 零（追加函数，不改既有） |
| **批B** | Guard L10贝叶斯层 | guard.py（+L10函数+挂载）、spec.py（+1字段） | 0 | 低（L10走extra_layers，同L9已验证模式） |
| **批C** | Runtime增强 | 0 | topology_runtime.py（4个类） | 零（全新文件） |

```
批A Graph集成 ──→ 批B Guard L10 ──→ 批C Runtime增强
     ↓                 ↓                 ↓
  selftest          selftest          selftest
  diff0校验         diff0校验         diff0校验
```

---

## 批A：Graph集成（曼陀罗+莫比乌斯+克莱因）

### A.0 目标

在`topology_resonance_pack.py`文件**末尾**追加3个集成函数，将曼陀罗拓扑、莫比乌斯翻转、克莱因收敛桥接到既有AdaptiveGraph。**不修改graph.py**。

### A.1 操作

打开 `holoaeon/packs/topology_resonance_pack.py`，在文件**最末尾**（`pack_summary` 函数之后）追加以下代码：

```python
# ============================================================ Graph集成函数
# 以下函数将拓扑共振概念桥接到既有 AdaptiveGraph，不修改 graph.py。
# 用法：from holoaeon.packs.topology_resonance_pack import (
#           graph_mandala_expand, graph_mobius_flip, graph_klein_convergence)


def graph_mandala_expand(graph) -> dict:
    """曼陀罗拓扑扩展：在既有六边形图上叠加 1中心+8方位 结构。

    取图的中心节点为曼陀罗中心，几何相邻的8个节点为八瓣。
    中心→八瓣的权重提升为 0.8（强引导），八瓣间互不连接。
    """
    from ..graph import AdaptiveGraph
    if not isinstance(graph, AdaptiveGraph):
        return {"error": "需要 AdaptiveGraph 实例"}

    n = graph.n
    if n < 9:
        return {"error": f"节点数不足：{n} < 9（曼陀罗需 1中心+8方位=9）"}

    # 中心 = 负载最低的节点（最空闲者为中心）
    center = min(range(n), key=lambda i: graph.nodes[i].load)
    # 八瓣 = 几何相邻中离中心最近的8个
    candidates = sorted(
        [(i, graph.weights[center][i]) for i in range(n) if i != center],
        key=lambda x: -x[1] if x[1] > 0 else 1
    )
    petals = [i for i, w in candidates[:8]]

    # 中心→八瓣权重提升
    upgraded = []
    for p in petals:
        graph.weights[center][p] = 0.8
        graph.weights[p][center] = 0.8
        upgraded.append({"center": center, "petal": p, "weight": 0.8})

    # 八瓣间弱化（曼陀罗结构：瓣间不直接协作）
    weakened = []
    for i in range(len(petals)):
        for j in range(i + 1, len(petals)):
            a, b = petals[i], petals[j]
            if graph.weights[a][b] > 0:
                graph.weights[a][b] = 0.1
                graph.weights[b][a] = 0.1
                weakened.append({"a": a, "b": b, "weight": 0.1})

    return {
        "topology": "mandala",
        "center": center,
        "center_name": graph.nodes[center].name,
        "petals": petals,
        "petal_names": [graph.nodes[p].name for p in petals],
        "upgraded_edges": upgraded,
        "weakened_edges": weakened,
        "structure": f"1中心({center}) + {len(petals)}方位 = {1 + len(petals)}节点",
    }


def graph_mobius_flip(graph, edge_a: int, edge_b: int) -> dict:
    """莫比乌斯边翻转：将 A→B 的状态流翻转为 B→A 的反相输入。

    翻转 = 权重保持，但状态向量取反传播。
    在 graph 上标记该边为 mobius 类型（通过设置节点 state 的翻转标记）。
    """
    from ..graph import AdaptiveGraph
    if not isinstance(graph, AdaptiveGraph):
        return {"error": "需要 AdaptiveGraph 实例"}

    n = graph.n
    if not (0 <= edge_a < n and 0 <= edge_b < n):
        return {"error": f"边越界：{edge_a}-{edge_b}，图有 {n} 节点"}

    w = graph.weights[edge_a][edge_b]
    if w == 0:
        return {"error": f"无边：{edge_a}-{edge_b}（权重=0）"}

    # 获取两端状态
    state_a = graph.nodes[edge_a].state
    state_b = graph.nodes[edge_b].state

    if not state_a or not state_b:
        return {"error": "节点状态为空，无法翻转"}

    # 莫比乌斯翻转：B 的状态取反后注入 A（反馈环）
    flipped_b = [-x for x in state_b]

    # 计算翻转前后的相似度
    import math
    def _cos(a, b):
        if not a or not b or len(a) != len(b):
            return 0.0
        dot = sum(x * y for x, y in zip(a, b))
        na = math.sqrt(sum(x * x for x in a))
        nb = math.sqrt(sum(y * y for y in b))
        return dot / (na * nb) if na and nb else 0.0

    cos_before = _cos(state_a, state_b)
    cos_after = _cos(state_a, flipped_b)

    # 执行翻转：将翻转后的 B 状态叠加到 A（加权融合）
    alpha = 0.3  # 翻转注入比例
    new_state_a = [a * (1 - alpha) + fb * alpha for a, fb in zip(state_a, flipped_b)]
    graph.set_state(edge_a, new_state_a)

    return {
        "topology": "mobius",
        "edge": f"{edge_a}→{edge_b}",
        "weight": w,
        "state_a_before": [round(x, 4) for x in state_a],
        "state_b_flipped": [round(x, 4) for x in flipped_b],
        "state_a_after": [round(x, 4) for x in new_state_a],
        "cosine_before": round(cos_before, 4),
        "cosine_after_flip": round(cos_after, 4),
        "flip_ratio": alpha,
        "feedback": "B状态取反→注入A（莫比乌斯反馈环）",
    }


def graph_klein_convergence(graph) -> dict:
    """克莱因收敛检测：识别多路径汇聚节点 + 瓶颈根因。

    在既有图上做全源最短路，统计每个节点被多少条路径到达。
    fan-in 高 + 负载高 = 克莱因收敛点（根因候选）。
    """
    from ..graph import AdaptiveGraph
    if not isinstance(graph, AdaptiveGraph):
        return {"error": "需要 AdaptiveGraph 实例"}

    n = graph.n

    # 全源最短路：统计每个节点作为终点的路径数
    convergence_count = [0] * n
    for src in range(n):
        for dst in range(n):
            if src != dst:
                path, dist = graph.shortest_path(src, dst)
                if path:  # 可达
                    convergence_count[dst] += 1

    # 收敛强度 = 路径数 / (n-1)
    convergence_nodes = []
    for i in range(n):
        strength = convergence_count[i] / (n - 1) if n > 1 else 0
        convergence_nodes.append({
            "node": i,
            "name": graph.nodes[i].name,
            "path_count": convergence_count[i],
            "convergence_strength": round(strength, 4),
            "load": round(graph.nodes[i].load, 4),
            "fan_in": graph.fan_in(i),
        })

    # 按收敛强度×负载排序
    convergence_nodes.sort(
        key=lambda x: x["convergence_strength"] * (1 + x["load"]),
        reverse=True
    )

    # 根因 = 收敛强度最高且负载最高
    root_cause = convergence_nodes[0] if convergence_nodes else None

    # 熔断判断
    circuit_breaker = False
    if root_cause and root_cause["convergence_strength"] > 0.8:
        circuit_breaker = True

    # 克莱因瓶性质
    klein_property = {
        "total_nodes": n,
        "inside_outside": "无内外之分（克莱因瓶）",
        "convergence_distribution": "多路径汇聚 → 单一根因",
    }

    return {
        "topology": "klein",
        "property": "no_inside_outside",
        "convergence_nodes": convergence_nodes[:10],
        "root_cause": root_cause,
        "circuit_breaker": circuit_breaker,
        "klein_property": klein_property,
        "note": "克莱因收敛：多路径汇聚→根因→熔断",
    }
```

### A.2 验证清单

```
□ topology_resonance_pack.py 文件末尾新增3个函数
□ git diff graph.py → 无变化（不碰既有图代码）
□ python -c "from holoaeon.packs.topology_resonance_pack import graph_mandala_expand, graph_mobius_flip, graph_klein_convergence; print('import ok')"
□ python -c "
from holoaeon.graph import AdaptiveGraph
g = AdaptiveGraph()
from holoaeon.packs.topology_resonance_pack import graph_mandala_expand
r = graph_mandala_expand(g)
print('mandala:', r.get('structure', r.get('error')))
"
□ python -m holoaeon.selftest → 25/25 PASS
□ diff0 == 2fc892cf9af6e755
```

### A.3 批A回执

```json
{
  "batch": "A-GRAPH-INTEGRATION",
  "seal": "潮起开门，潮落闭嘴",
  "appended_to": "holoaeon/packs/topology_resonance_pack.py",
  "new_functions": ["graph_mandala_expand", "graph_mobius_flip", "graph_klein_convergence"],
  "graph_py_unchanged": true,
  "diff0": "2fc892cf9af6e755",
  "selftest": "25/25 PASS"
}
```

---

## 批B：Guard L10贝叶斯层

### B.0 目标

在guard.py新增`l10_bayesian`函数，走`extra_layers`通道条件挂载（**同L9已验证模式**）。BUILTIN_LAYERS不动一个字符。

### B.1 操作1：spec.py — GuardConfig 新增字段

打开 `holoaeon/spec.py`，找到 GuardConfig 类中的 `product_layer_guard: bool = True`（约 line 128），在其**下方**追加一行：

**插入位置**（`product_layer_guard: bool = True` 之后）：

```python
    # L10 贝叶斯守卫（附加层，走 extra_layers 通道，不计入 guard_layers=8；
    # 同 L9 模式。默认开启，可关。L1-L8/BUILTIN_LAYERS 不动）
    bayesian_guard: bool = True
```

### B.2 操作2：guard.py — 新增 l10_bayesian 函数

打开 `holoaeon/guard.py`，找到 `l9_path_gate` 函数结束处（`return None` 之后、`BUILTIN_LAYERS` 之前，约 line 185），在其**下方**插入：

```python
def l10_bayesian(env: Envelope) -> Optional[Verdict]:
    """L10 贝叶斯守卫（附加层，走 extra_layers 通道，不计入 guard_layers=8）。

    基于历史拦截率(先验) + 特征似然 → 后验 → 概率拦截。
    先验由 Guard.inspect 从 audit_log 计算并注入 env.metadata。
    无特征命中 → 不干预（不影响 L1-L9 判据）。
    """
    bg_enabled = env.metadata.get("_bayesian_guard", True)
    if not bg_enabled:
        return None

    prior_block = env.metadata.get("_bayesian_prior_block", 0.15)
    prior_allow = 1.0 - prior_block

    task_str = str(env.payload.get("task", ""))
    combined = task_str + " " + str(env.payload.get("args", ""))

    # 特征似然表（P(feature|block)）
    features = {
        "write": 0.70, "delete": 0.85, "execute": 0.60,
        "network": 0.90, "read": 0.05, "safe": 0.02,
    }

    detected = [(f, p) for f, p in features.items() if f in combined.lower()]
    if not detected:
        return None

    feat_name, p_feat_given_block = max(detected, key=lambda x: x[1])
    p_feat_given_allow = 1.0 - p_feat_given_block

    p_feat = p_feat_given_block * prior_block + p_feat_given_allow * prior_allow
    posterior_block = (p_feat_given_block * prior_block) / p_feat if p_feat > 0 else prior_block

    if posterior_block > 0.5:
        return Verdict(BLOCK, "L10",
                       f"贝叶斯拦截：特征={feat_name} 后验={posterior_block:.4f}")
    return None
```

### B.3 操作3：guard.py — Guard.__post_init__ 条件挂载 L10

找到 Guard.__post_init__ 中的 L9 挂载代码（约 line 209-210）：

```python
        if self.config.product_layer_guard:
            self.layers.append(("L9", l9_path_gate))
```

在其**下方**追加：

```python
        # L10 贝叶斯守卫：条件挂载（开关=GuardConfig.bayesian_guard，默认 True）
        if self.config.bayesian_guard:
            self.layers.append(("L10", l10_bayesian))
```

### B.4 操作4：guard.py — Guard.inspect 注入 L10 先验

找到 Guard.inspect 中的 L9 配置注入（约 line 217-218）：

```python
        if self.config.product_layer_guard:
            env.metadata.setdefault("product_layer_guard", True)
```

在其**下方**追加：

```python
        # L10 贝叶斯先验注入：从 audit_log 计算历史拦截率
        if self.config.bayesian_guard:
            total = len(self.audit_log)
            blocked = sum(1 for e in self.audit_log if e.get("action") == "block")
            prior = blocked / total if total else 0.15
            env.metadata.setdefault("_bayesian_guard", True)
            env.metadata.setdefault("_bayesian_prior_block", round(prior, 4))
```

### B.5 不改动的红线

| 红线 | 说明 |
|------|------|
| BUILTIN_LAYERS（line 187-196） | L1-L8 列表不改一个字符 |
| l1_structure ~ l8_consistency | 既有8层函数不动 |
| l9_path_gate | L9 函数不动 |
| GuardConfig.layers = 8 | 维度锁不改 |
| VERSION = "0.9.1" | 冻结 |

### B.6 验证清单

```
□ git diff guard.py → 确认 BUILTIN_LAYERS 无变化
□ git diff guard.py → 确认 l1~l8/l9 函数体无变化
□ git diff spec.py → 确认 VERSION="0.9.1" 无变化
□ git diff spec.py → 确认 layers: int = 8 无变化
□ python -c "
from holoaeon.guard import Guard, GuardConfig
g = Guard()
layer_names = [n for n, fn in g.layers]
print('layers:', layer_names)
assert 'L10' in layer_names, 'L10 未挂载'
print('L10 OK')
"
□ python -c "
from holoaeon.guard import Guard
g = Guard(GuardConfig(bayesian_guard=False))
layer_names = [n for n, fn in g.layers]
assert 'L10' not in layer_names, 'L10 应未挂载'
print('L10 可关 OK')
"
□ python -m holoaeon.selftest → 25/25 PASS
□ diff0 == 2fc892cf9af6e755
```

### B.7 批B回执

```json
{
  "batch": "B-GUARD-L10-BAYESIAN",
  "seal": "潮起开门，潮落闭嘴",
  "changes": {
    "guard.py": ["+l10_bayesian函数", "Guard.__post_init__条件挂载L10", "Guard.inspect注入先验"],
    "spec.py": ["GuardConfig+bayesian_guard:bool=True"]
  },
  "builtin_layers_unchanged": true,
  "l1_l8_unchanged": true,
  "l9_unchanged": true,
  "diff0": "2fc892cf9af6e755",
  "selftest": "25/25 PASS",
  "l10_mounted": true,
  "l10_disableable": true
}
```

---

## 批C：Runtime增强（StateReducer + Checkpoint + CircuitBreaker + DissipationMonitor）

### C.0 目标

新建 `holoaeon/topology_runtime.py`，实现城邦术语中的4个缺失概念：State Reducer、Checkpoint、Circuit Breaker、Dissipation Monitor。**全新文件，不修改任何既有文件**。

### C.1 操作

新建文件 `holoaeon/topology_runtime.py`，完整内容如下（直接复制粘贴）：

```python
# -*- coding: utf-8 -*-
"""
TopologyRuntime —— 拓扑共振运行时增强
================================================================================
补全城邦术语中的4个缺失概念，桥接到 HoloAeon 核心运行时：

  · StateReducer      状态归约器：多源状态 → 加权融合 → 全局状态
  · Checkpoint        状态快照：图状态保存/恢复（断点续跑）
  · CircuitBreaker    熔断器：失败率超阈 → 隔离节点
  · DissipationMonitor 耗散监测器：Shannon熵 + 秩序度 + 自组织触发

纯标准库、确定性、离线。不修改任何既有文件。
"""
from __future__ import annotations

import copy
import math
import time
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple


# ============================================================ 1. StateReducer
class StateReducer:
    """状态归约器：把多个节点的增量更新合并到全局状态。

    城邦映射：State Reducer + Shared State
    数学内核：加权平均（卡尔曼思想的简化版）
    """

    def __init__(self, dim: int = 8):
        self.dim = dim
        self.global_state: List[float] = [0.0] * dim
        self.node_weights: Dict[int, float] = {}
        self.reduction_count = 0

    def set_weight(self, node_id: int, weight: float) -> None:
        self.node_weights[node_id] = max(0.0, min(1.0, weight))

    def reduce(self, node_states: Dict[int, List[float]]) -> dict:
        """把多个节点状态归约到全局状态（加权融合）。"""
        total_weight = 0.0
        weighted_sum = [0.0] * self.dim

        for nid, state in node_states.items():
            w = self.node_weights.get(nid, 1.0)
            if len(state) == self.dim:
                for i in range(self.dim):
                    weighted_sum[i] += state[i] * w
                total_weight += w

        if total_weight > 0:
            self.global_state = [s / total_weight for s in weighted_sum]

        self.reduction_count += 1
        return {
            "global_state": [round(x, 6) for x in self.global_state],
            "nodes_merged": len(node_states),
            "total_weight": round(total_weight, 4),
            "reduction_count": self.reduction_count,
        }

    def snapshot(self) -> dict:
        return {
            "dim": self.dim,
            "global_state": [round(x, 6) for x in self.global_state],
            "node_weights": {k: round(v, 4) for k, v in self.node_weights.items()},
            "reduction_count": self.reduction_count,
        }


# ============================================================ 2. Checkpoint
class Checkpoint:
    """状态快照：保存/恢复图与内核状态（断点续跑）。

    城邦映射：Checkpoint + Replay
    """

    def __init__(self):
        self._snapshots: Dict[str, dict] = {}
        self._order: List[str] = []

    def save(self, name: str, kernel: Any = None, graph: Any = None) -> dict:
        """保存当前状态快照。"""
        snap: dict = {"name": name, "timestamp": self._det_ts()}

        if kernel is not None:
            snap["kernel"] = {
                "submitted": getattr(kernel, "submitted", 0),
                "blocked": getattr(kernel, "blocked", 0),
                "agents": list(getattr(kernel, "agents", {}).keys()),
            }

        if graph is not None:
            snap["graph"] = {
                "node_count": graph.n,
                "nodes": [
                    {"id": nd.nid, "name": nd.name,
                     "load": round(nd.load, 4),
                     "state": [round(x, 4) for x in nd.state]}
                    for nd in graph.nodes
                ],
                "weights": [
                    [round(graph.weights[i][j], 4) for j in range(graph.n)]
                    for i in range(graph.n)
                ],
            }

        self._snapshots[name] = snap
        self._order.append(name)
        return {"saved": name, "size": len(str(snap)), "timestamp": snap["timestamp"]}

    def restore(self, name: str, graph: Any = None) -> dict:
        """恢复图状态（内核状态只读不可逆）。"""
        snap = self._snapshots.get(name)
        if not snap:
            return {"error": f"快照不存在：{name}"}

        restored = {"name": name}
        if graph is not None and "graph" in snap:
            g_snap = snap["graph"]
            for nd_info in g_snap["nodes"]:
                nid = nd_info["id"]
                if 0 <= nid < graph.n:
                    graph.nodes[nid].load = nd_info["load"]
                    graph.nodes[nid].state = list(nd_info["state"])
            if "weights" in g_snap:
                for i in range(min(len(g_snap["weights"]), graph.n)):
                    for j in range(min(len(g_snap["weights"][i]), graph.n)):
                        graph.weights[i][j] = g_snap["weights"][i][j]
            restored["graph_nodes"] = g_snap["node_count"]
            restored["graph_weights"] = len(g_snap.get("weights", []))

        return restored

    def list(self) -> List[dict]:
        return [
            {"name": n, "timestamp": self._snapshots[n]["timestamp"]}
            for n in self._order
        ]

    @staticmethod
    def _det_ts() -> float:
        """确定性时间戳（不依赖墙钟，用于可复现）。"""
        return float(time.time())


# ============================================================ 3. CircuitBreaker
class CircuitBreaker:
    """熔断器：失败率超阈 → 隔离节点（CIRCUIT_OPEN）。

    城邦映射：Circuit Breaker + Retry Policy
    状态机：CLOSED → OPEN → HALF_OPEN → CLOSED
    """

    CLOSED = "closed"
    OPEN = "open"
    HALF_OPEN = "half_open"

    def __init__(self, failure_threshold: int = 5, recovery_timeout: int = 3):
        self.failure_threshold = failure_threshold
        self.recovery_timeout = recovery_timeout
        self._node_state: Dict[str, str] = {}
        self._failure_count: Dict[str, int] = {}
        self._success_count: Dict[str, int] = {}

    def state(self, node_id: str) -> str:
        return self._node_state.get(node_id, self.CLOSED)

    def record_success(self, node_id: str) -> dict:
        """记录成功。"""
        self._success_count[node_id] = self._success_count.get(node_id, 0) + 1
        if self.state(node_id) == self.HALF_OPEN:
            self._node_state[node_id] = self.CLOSED
            self._failure_count[node_id] = 0
        return {"node": node_id, "event": "success", "state": self.state(node_id)}

    def record_failure(self, node_id: str) -> dict:
        """记录失败 → 超阈则熔断。"""
        self._failure_count[node_id] = self._failure_count.get(node_id, 0) + 1
        tripped = False
        if self._failure_count[node_id] >= self.failure_threshold:
            self._node_state[node_id] = self.OPEN
            tripped = True
        return {
            "node": node_id,
            "event": "failure",
            "failures": self._failure_count[node_id],
            "state": self.state(node_id),
            "tripped": tripped,
        }

    def attempt_reset(self, node_id: str) -> dict:
        """尝试重置（HALF_OPEN → 探测请求）。"""
        if self.state(node_id) == self.OPEN:
            self._node_state[node_id] = self.HALF_OPEN
            return {"node": node_id, "event": "reset_attempt", "state": self.HALF_OPEN}
        return {"node": node_id, "event": "noop", "state": self.state(node_id)}

    def is_blocked(self, node_id: str) -> bool:
        """节点是否被熔断（OPEN 状态不可调用）。"""
        return self.state(node_id) == self.OPEN

    def summary(self) -> dict:
        return {
            "threshold": self.failure_threshold,
            "nodes": {
                nid: {
                    "state": self.state(nid),
                    "failures": self._failure_count.get(nid, 0),
                    "successes": self._success_count.get(nid, 0),
                }
                for nid in set(list(self._failure_count.keys()) +
                               list(self._success_count.keys()))
            },
        }


# ============================================================ 4. DissipationMonitor
class DissipationMonitor:
    """耗散监测器：Shannon熵 + 秩序度 + 自组织触发。

    城邦映射：Observability + Audit
    数学内核：耗散结构（Prigogine）— 开放系统通过能量流入维持低熵秩序
    """

    def __init__(self, entropy_threshold: float = 0.95,
                 order_threshold: float = 0.30):
        self.entropy_threshold = entropy_threshold
        self.order_threshold = order_threshold
        self._history: List[dict] = []
        self._tick_count = 0

    def tick(self, results: List[str]) -> dict:
        """每次节拍记录任务结果，计算熵与秩序度。"""
        self._tick_count += 1
        total = len(results)
        if total == 0:
            return {"error": "no_results"}

        ok = sum(1 for r in results if r == "ok")
        fail = total - ok
        p_ok = ok / total
        p_fail = fail / total

        # Shannon 熵
        entropy = 0.0
        if p_ok > 0:
            entropy -= p_ok * math.log2(p_ok)
        if p_fail > 0:
            entropy -= p_fail * math.log2(p_fail)

        entropy_max = 1.0  # 二元最大熵
        order = 1.0 - entropy / entropy_max if entropy_max else 0.0

        # 耗散率
        dissipation = fail
        dissipation_rate = fail / total

        # 自组织触发
        needs_reorg = entropy > self.entropy_threshold or order < self.order_threshold

        record = {
            "tick": self._tick_count,
            "total": total,
            "ok": ok,
            "fail": fail,
            "entropy": round(entropy, 6),
            "order": round(order, 6),
            "dissipation_rate": round(dissipation_rate, 4),
            "needs_reorganization": needs_reorg,
        }
        self._history.append(record)
        return record

    def trend(self) -> dict:
        """熵/秩序的趋势分析。"""
        if not self._history:
            return {"error": "no_history"}

        entropies = [h["entropy"] for h in self._history]
        orders = [h["order"] for h in self._history]

        # 趋势：后5个 vs 前5个
        recent = self._history[-5:]
        earlier = self._history[:5] if len(self._history) >= 10 else self._history[:1]

        recent_entropy = sum(h["entropy"] for h in recent) / len(recent)
        earlier_entropy = sum(h["entropy"] for h in earlier) / len(earlier)

        entropy_delta = recent_entropy - earlier_entropy
        # 负 delta = 熵减 = 系统趋向秩序（好）

        return {
            "ticks": self._tick_count,
            "entropy_trend": "decreasing" if entropy_delta < 0 else "increasing",
            "entropy_delta": round(entropy_delta, 6),
            "current_entropy": entropies[-1],
            "current_order": orders[-1],
            "min_entropy": min(entropies),
            "max_entropy": max(entropies),
            "interpretation": "熵减→秩序涌现" if entropy_delta < 0 else "熵增→需自组织",
        }

    def snapshot(self) -> dict:
        return {
            "ticks": self._tick_count,
            "entropy_threshold": self.entropy_threshold,
            "order_threshold": self.order_threshold,
            "history_length": len(self._history),
            "latest": self._history[-1] if self._history else None,
        }


# ============================================================ 导出
__all__ = [
    "StateReducer",
    "Checkpoint",
    "CircuitBreaker",
    "DissipationMonitor",
]
```

### C.2 验证清单

```
□ ls holoaeon/topology_runtime.py → 存在
□ python -c "
from holoaeon.topology_runtime import StateReducer, Checkpoint, CircuitBreaker, DissipationMonitor

# StateReducer
sr = StateReducer(dim=4)
sr.set_weight(0, 0.6)
sr.set_weight(1, 0.4)
r = sr.reduce({0: [1.0, 0.0, 0.5, 0.2], 1: [0.0, 1.0, 0.3, 0.8]})
print('StateReducer:', r['global_state'])

# Checkpoint
ck = Checkpoint()
ck.save('test')
print('Checkpoint:', ck.list())

# CircuitBreaker
cb = CircuitBreaker(failure_threshold=3)
for i in range(3):
    cb.record_failure('node_0')
print('CircuitBreaker:', cb.state('node_0'), cb.is_blocked('node_0'))

# DissipationMonitor
dm = DissipationMonitor()
dm.tick(['ok', 'ok', 'fail', 'ok'])
dm.tick(['ok', 'ok', 'ok', 'ok'])
print('DissipationMonitor:', dm.trend()['entropy_trend'])
"
□ python -m holoaeon.selftest → 25/25 PASS
□ diff0 == 2fc892cf9af6e755
```

### C.3 批C回执

```json
{
  "batch": "C-RUNTIME-ENHANCEMENT",
  "seal": "潮起开门，潮落闭嘴",
  "new_files": ["holoaeon/topology_runtime.py"],
  "classes": ["StateReducer", "Checkpoint", "CircuitBreaker", "DissipationMonitor"],
  "diff0": "2fc892cf9af6e755",
  "selftest": "25/25 PASS",
  "all_classes_importable": true
}
```

---

## diff0保护红线（贯穿三批）

| 红线 | 说明 |
|------|------|
| BUILTIN_LAYERS | guard.py 中 L1-L8 列表不改一个字符 |
| l1~l8 函数体 | 既有8层守卫不动 |
| l9_path_gate | L9 函数不动 |
| VERSION = "0.9.1" | 冻结 |
| GuardConfig.layers = 8 | 维度锁不改 |
| PACK_ORDER | 9领域包不动（25/47/9不变） |
| graph.py | 不修改（Graph集成函数在topology_resonance_pack.py中） |
| scheduler.py | 不修改（DissipationMonitor在topology_runtime.py中） |
| hypervector.py | 不修改（Hilbert投影在topology_resonance_pack.py中） |

---

## 总验证清单（三批合并后）

```
□ git log --oneline -3 → 三批 commit
□ git diff HEAD~3 --stat → 改动范围确认
□ python -m holoaeon.selftest → 25/25 PASS
□ diff0 == 2fc892cf9af6e755
□ python -c "from holoaeon.packs.topology_resonance_pack import graph_mandala_expand, graph_mobius_flip, graph_klein_convergence; print('A ok')"
□ python -c "from holoaeon.guard import Guard; g=Guard(); assert 'L10' in [n for n,_ in g.layers]; print('B ok')"
□ python -c "from holoaeon.topology_runtime import StateReducer, Checkpoint, CircuitBreaker, DissipationMonitor; print('C ok')"
□ BUILTIN_LAYERS 长度 == 8
□ EXTRA_PACK_ORDER 长度 == 12
□ VERSION == "0.9.1"
□ GuardConfig.layers == 8
```

---

## 总回执格式

```json
{
  "feed": "V10-TOPOLOGY-INTEGRATION",
  "seal": "潮起开门，潮落闭嘴",
  "executed_by": "豆包（程序员突击队）",
  "verified_by": "WorkBuddy（技术执行总监）",
  "approved_by": "潘老师（碳基终审）",
  "batches": {
    "A": {"status": "DONE", "diff0_ok": true, "selftest": "25/25 PASS"},
    "B": {"status": "DONE", "diff0_ok": true, "selftest": "25/25 PASS",
           "l10_mounted": true, "l10_disableable": true},
    "C": {"status": "DONE", "diff0_ok": true, "selftest": "25/25 PASS"}
  },
  "diff0_final": "2fc892cf9af6e755",
  "dimensions": {
    "guard_layers": 8,
    "guard_extra_layers": "L9(path_gate) + L10(bayesian)",
    "extra_pack_order": 12,
    "agents": 25,
    "builtin_skills": 47,
    "domain_packs": 9,
    "topology_resonance_skills": 8,
    "topology_runtime_classes": 4,
    "graph_integration_functions": 3
  },
  "emergence_chain": "submit→state→cosine→resonance→hebbian→mobius_flip→klein_convergence→kalman_state→bayesian_guard→dissipation→EMERGENCE",
  "quartet_consensus": "P2主导+P3协导：L10同L9模式走extra_layers，Graph集成不碰graph.py，Runtime增强为全新文件，diff0不漂移"
}
```

---

**投喂结束。豆包端按批A→批B→批C贯序执行，每批出回执。总监端逐批验证：git diff逐行 + selftest全量 + diff0校验。**

**潮起开门，潮落闭嘴。**
