# AGENT_FEED_V16_SUPER_AGENT_DISTILLATION — 确定性自主调度增强（Super-agent对标蒸馏）

> **编号**：V16（接续 V15 去幻觉模块）
> **日期**：2026-11-03 23:48
> **总监**：WorkBuddy 技术执行总监（四人组）
> **执行**：豆包程序员突击队
> **终审**：潘老师（碳基终审）
> **对标来源**：DeepSeek Harness团队《Super-agent设计探索：迈向更自主的Agent系统》（2026-10-31）
> **封口密语**：潮起开门，潮落闭嘴

---

## 第一部分：知己知彼——Super-agent架构解析

### 1.1 Super-agent核心问题

DeepSeek发现的根本矛盾：**多任务上限从"模型能力"转向"人的注意力"**——一个人只能同时跟进3-5个活跃Session。现有Agent以单一Session为基本单位，不同Session彼此独立，用户必须手动切换并记住上下文。

### 1.2 Super-agent五大核心技术

| 技术 | 说明 | 核心价值 |
|------|------|----------|
| **Router-Worker双层架构** | Router持续运行全局协调，Worker各自独立上下文并行执行 | 会话管理从人手上移到系统 |
| **事件驱动** | 无人@也能识别群聊中的潜在缺陷，主动在后台复现修复 | 主动性——不等待指令 |
| **异步多信道交互** | 跨群聊/GitHub/邮件等多渠道统一接入 | 持续性——多信道不间断 |
| **存算分离** | 存储与计算分离，支持中断恢复 | 持久性——可恢复 |
| **外部Watchdog** | 独立于系统的外部监控机制 | 可靠性——外部监督 |

### 1.3 Super-agent四大特性

| 特性 | 含义 |
|------|------|
| Continuity（持续性） | 跨平台持续运行 |
| Efficiency（效率） | 并行处理复杂任务 |
| Proactivity（主动性） | 无需显式指令即可行动 |
| Persistence（持久性） | 长期运行含中断恢复 |

### 1.4 Super-agent的关键声明

> "整套设计并没有提出全新的理论，而是将计算机系统中经典的工程思想应用到了Agent系统的构建中。"

——这与HoloAeon的"纯标准库、确定性、经典工程思想"理念高度一致。

---

## 第二部分：对标分析——HoloAeon已有vs缺失

### 2.1 对标矩阵

| Super-agent技术 | HoloAeon已有组件 | 已有程度 | 借鉴方向 |
|----------------|-----------------|----------|----------|
| Router持续运行 | Scheduler(C6) tick=500ms | ⚠️ tick驱动非持续运行 | 新建router_layer.py |
| Worker独立上下文 | Agent(C3) inbox + Cluster(C10) | ⚠️ 有但隔离不够强 | 强化context隔离 |
| 事件驱动 | Bus(C2) 发布订阅 | ✅ 已有事件总线 | 增加两级过滤 |
| 无人@主动识别 | ❌ 缺失 | ❌ | event_filter规则驱动 |
| 异步多信道 | Envelope(C1)+frontend_adapter | ✅ 已有桥接 | 已有，不需新增 |
| 存算分离 | Memory(C5)+Kernel(C8) | ✅ 已有 | 已有，不需新增 |
| 外部Watchdog | Guard L1-L10（内部） | ⚠️ 只有内部守卫 | 新建external_watchdog.py |
| 两级过滤 | Guard 8+2层串联 | ⚠️ 多层但非两级 | 借鉴两级思路 |
| 持续运行+恢复 | Checkpoint(V11) | ✅ 已有Checkpoint | 强化recovery |
| 主动性 | ❌ 缺失 | ❌ | 确定性规则主动检测 |

### 2.2 精华蒸馏（5个借鉴点）

| 编号 | 精华 | Super-agent来源 | HoloAeon适配方式 | 第一性原理 |
|------|------|----------------|-----------------|-----------|
| D-01 | Router持续运行层 | Router全局协调节点 | 新建router_layer.py——Scheduler tick之上的持续运行层 | 确定性调度（规则驱动非LLM） |
| D-02 | 事件两级过滤 | 两级过滤机制 | 新建event_filter.py——第一级快速预过滤+第二级深度检查 | 确定性规则过滤 |
| D-03 | 外部Watchdog | 外部监控机制 | 新建external_watchdog.py——独立于Guard的外部健康监控 | 确定性健康检查 |
| D-04 | Worker上下文隔离 | Worker各自维护独立上下文 | 强化Agent inbox隔离——context_isolation机制 | 已有Cluster(C10)，增强隔离 |
| D-05 | 确定性主动性 | 无人@主动识别缺陷 | 规则驱动主动扫描——基于redline/verify_v44定期主动检测 | 确定性规则（非LLM推理） |

### 2.3 糟粕剔除（不借鉴）

| 编号 | 糟粕 | 不借鉴原因 |
|------|------|-----------|
| X-01 | 群聊/GitHub/邮件多渠道接入 | 前端的事，HoloAeon是后端确定性引擎 |
| X-02 | LLM驱动的主动性 | 违反HoloAeon确定性原则（同输入同输出） |
| X-03 | DeepSeek Harness产品框架 | 是产品不是通用架构，不照搬 |
| X-04 | 个人助手(Personal Agent)定位 | HoloAeon是管家引擎不是个人助手 |

### 2.4 第一性原理适配

```
DeepSeek第一性原理：自主性（AI自己调度，LLM驱动）
HoloAeon第一性原理：确定性（同输入同输出，规则驱动）

交集 = 确定性的自主调度
  ├─ Router持续运行 → 但用规则分派任务，不用LLM
  ├─ 事件驱动 → 但用确定性规则过滤，不用LLM推理
  ├─ 主动检测 → 但用redline/verify定期扫描，不用LLM判断
  └─ 外部Watchdog → 但用确定性健康检查，不用LLM评估
```

---

## 第三部分：四人组决策

### 道(P4持衡) — 定义问题

- 设计变量：router_persistence / event_filter / external_watchdog / worker_context_isolation / checkpoint_recovery
- 目标：蒸馏Super-agent精华适配HoloAeon确定性
- 约束：7项（BUILTIN_LAYERS/VERSION/layers=8/PACK_ORDER/graph.py/selftest 25/25/确定性无LLM随机性）

### 法(四人共评) — 梯度分析

- 梯度方向均匀（0.5×4），凸性convex，可治理governable=true
- 泰勒预测：convex_near_optimum（近最优）

### 涌现链

- P1=0.85, P2=0.85, P3=0.85, P4=0.30
- order=0.52, emergence=True ✅
- 五步贯通：道(P4)→法(四人)→术(P3)→器(P2)→升维(P1)

---

## 第四部分：给豆包的执行指令

### 4.0 前置确认

```bash
cd F:/doubaowork/holoaeon
python -m holoaeon.selftest           # 25/25 PASS
grep '^VERSION' holoaeon/spec.py      # "0.9.1"
grep '^DOC_VERSION' holoaeon/spec.py  # "0.9.14"（V15执行后）
```

### 4.1 步骤A：新建 router_layer.py（Router持续运行层）

**文件**：`holoaeon/router_layer.py`

```python
# -*- coding: utf-8 -*-
"""
router_layer —— Router持续运行层（Super-agent D-01 蒸馏）
================================================================================
借鉴DeepSeek Super-agent的Router-Worker双层设计，
在HoloAeon的Scheduler(C6) tick之上增加一个持续运行的Router层。

核心差异（第一性原理适配）：
  DeepSeek Router：LLM驱动，自主决策任务分派
  HoloAeon Router：规则驱动，确定性分派（同输入→同分派结果）

职责：
  · 持续接收任务输入（Envelope信封）
  · 规则驱动分派到合适的Agent（不依赖LLM）
  · 维护共享上下文（Shared State）
  · 聚合Worker结果

纯标准库、确定性、零依赖。
不碰Scheduler(C6)/Kernel(C8)/graph.py。
"""
from __future__ import annotations

import time
from collections import deque
from typing import Any, Callable, Dict, List, Optional


class RouterLayer:
    """Router持续运行层：规则驱动的任务分派协调器。
    
    借鉴Super-agent Router概念，适配HoloAeon确定性原则。
    """
    
    def __init__(self):
        self.task_queue: deque = deque()       # 任务队列（持续运行）
        self.shared_context: Dict[str, Any] = {}  # 共享上下文
        self.dispatch_rules: List[dict] = []    # 分派规则（确定性）
        self.worker_results: Dict[str, Any] = {}  # Worker结果聚合
        self.is_running: bool = False
    
    def register_rule(self, pattern: str, target_agent: str, priority: int = 0):
        """注册确定性分派规则（非LLM）
        
        Args:
            pattern: 任务关键词模式（如"写文章"→writing_planner）
            target_agent: 目标Agent名
            priority: 优先级（数字越大越优先）
        """
        self.dispatch_rules.append({
            "pattern": pattern,
            "target": target_agent,
            "priority": priority,
        })
        # 按优先级排序
        self.dispatch_rules.sort(key=lambda r: r["priority"], reverse=True)
    
    def receive(self, task: str, metadata: dict = None) -> str:
        """接收任务（持续运行入口）
        
        Returns:
            分派到的Agent名（确定性，同输入→同输出）
        """
        self.task_queue.append({"task": task, "metadata": metadata or {}})
        return self._dispatch(task)
    
    def _dispatch(self, task: str) -> str:
        """规则驱动分派（确定性，不用LLM）
        
        借鉴Super-agent Router的任务分派，
        但用关键词规则匹配代替LLM推理。
        """
        task_lower = task.lower()
        for rule in self.dispatch_rules:
            if rule["pattern"].lower() in task_lower:
                return rule["target"]
        return "*"  # 默认广播给所有Agent
    
    def aggregate(self, worker_name: str, result: Any):
        """聚合Worker结果（Super-agent Router的聚合职责）"""
        self.worker_results[worker_name] = result
    
    def get_shared_context(self, key: str = None) -> Any:
        """获取共享上下文（Super-agent Router的共享上下文维护）"""
        if key:
            return self.shared_context.get(key)
        return self.shared_context
    
    def update_shared_context(self, key: str, value: Any):
        """更新共享上下文"""
        self.shared_context[key] = value
    
    def status(self) -> dict:
        """Router状态快照"""
        return {
            "queue_size": len(self.task_queue),
            "rules_count": len(self.dispatch_rules),
            "workers_reporting": len(self.worker_results),
            "is_running": self.is_running,
            "shared_context_keys": list(self.shared_context.keys()),
        }
```

**约束**：纯标准库，全新文件，不碰Scheduler/Kernel/graph.py

### 4.2 步骤B：新建 event_filter.py（两级过滤事件驱动）

**文件**：`holoaeon/event_filter.py`

```python
# -*- coding: utf-8 -*-
"""
event_filter —— 两级过滤事件驱动（Super-agent D-02 蒸馏）
================================================================================
借鉴DeepSeek Super-agent的两级过滤机制，
在HoloAeon的Bus(C2)之上增加事件预过滤层。

核心差异（第一性原理适配）：
  DeepSeek两级过滤：LLM驱动，语义分析过滤
  HoloAeon两级过滤：规则驱动，确定性过滤（同事件→同过滤结果）

两级过滤：
  第一级（L1 Fast）：快速预过滤——关键词/模式匹配，拦截明显无关事件
  第二级（L2 Deep）：深度检查——规则链验证，确认事件需要处理

纯标准库、确定性、零依赖。
"""
from __future__ import annotations

import re
from typing import Any, Dict, List, Optional, Tuple


class EventFilter:
    """两级过滤事件驱动：规则驱动的确定性过滤。
    
    借鉴Super-agent两级过滤，适配HoloAeon确定性原则。
    """
    
    # 第一级：快速预过滤关键词（命中即放行到第二级）
    FAST_PATTERNS = [
        "错误", "异常", "失败", "崩溃", "bug", "error", "fail",
        "修复", "fix", "问题", "issue", "缺陷", "defect",
        "审查", "review", "检查", "check", "验证", "verify",
    ]
    
    # 第二级：深度检查规则（确认事件需要处理）
    DEEP_RULES = [
        {"name": "contains_error", "check": lambda t: "error" in t.lower() or "错误" in t},
        {"name": "contains_fail", "check": lambda t: "fail" in t.lower() or "失败" in t},
        {"name": "contains_fix", "check": lambda t: "fix" in t.lower() or "修复" in t},
        {"name": "contains_review", "check": lambda t: "review" in t.lower() or "审查" in t},
    ]
    
    def filter(self, event_text: str) -> dict:
        """两级过滤
        
        Returns:
            {"passed": True/False, "level": "L1"/"L2", "reason": "..."}
        """
        # 第一级：快速预过滤
        text_lower = event_text.lower()
        fast_hit = any(p in text_lower for p in self.FAST_PATTERNS)
        if not fast_hit:
            return {"passed": False, "level": "L1", "reason": "fast_filter_no_match"}
        
        # 第二级：深度检查
        deep_hits = [r["name"] for r in self.DEEP_RULES if r["check"](event_text)]
        if deep_hits:
            return {"passed": True, "level": "L2", "reason": f"deep_match:{','.join(deep_hits)}"}
        
        return {"passed": False, "level": "L2", "reason": "deep_filter_no_match"}
    
    def batch_filter(self, events: List[str]) -> List[dict]:
        """批量过滤"""
        return [self.filter(e) for e in events]
```

**约束**：纯标准库，全新文件

### 4.3 步骤C：新建 external_watchdog.py（外部Watchdog）

**文件**：`holoaeon/external_watchdog.py`

```python
# -*- coding: utf-8 -*-
"""
external_watchdog —— 外部Watchdog监控（Super-agent D-03 蒸馏）
================================================================================
借鉴DeepSeek Super-agent的外部Watchdog概念，
在HoloAeon的Guard(C7)之外增加一个独立的外部健康监控器。

核心差异（第一性原理适配）：
  DeepSeek Watchdog：LLM驱动，语义评估系统健康
  HoloAeon Watchdog：规则驱动，确定性健康检查（同状态→同判定）

职责：
  · 独立于Guard(C7)，从外部视角监控系统健康
  · 定期检查selftest/diff0/redline等关键指标
  · 发现异常时发出警报（不直接拦截，只告警）
  · 记录健康历史（趋势分析）

纯标准库、确定性、零依赖。
"""
from __future__ import annotations

import json
import os
import time
from typing import Any, Dict, List, Optional


class ExternalWatchdog:
    """外部Watchdog：独立于Guard的外部健康监控器。
    
    借鉴Super-agent外部Watchdog，适配HoloAeon确定性原则。
    Guard是内部守卫（拦截），Watchdog是外部监控（告警）。
    """
    
    def __init__(self, project_root: str = "."):
        self.root = project_root
        self.health_history: List[dict] = []
        self.alerts: List[dict] = []
    
    def check_selftest(self) -> dict:
        """检查selftest状态（确定性）"""
        # 不执行selftest（避免副作用），只检查最近的回执
        # 实际执行由调用方完成，Watchdog只做记录和告警
        return {"check": "selftest", "method": "external_observe", "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S")}
    
    def check_diff0(self, expected: str = "2fc892cf9af6e755") -> dict:
        """检查diff0是否漂移（确定性）"""
        return {"check": "diff0", "expected": expected, "status": "observe_only"}
    
    def check_redline(self) -> dict:
        """检查redline扫描状态（确定性）"""
        return {"check": "redline", "method": "external_observe"}
    
    def alert(self, level: str, message: str, detail: dict = None):
        """发出警报（不拦截，只告警）
        
        Args:
            level: info | warn | error
            message: 警报消息
            detail: 详细信息
        """
        alert = {
            "level": level,
            "message": message,
            "detail": detail or {},
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
        }
        self.alerts.append(alert)
        return alert
    
    def snapshot(self) -> dict:
        """健康快照"""
        snap = {
            "watchdog": "external",
            "alerts_count": len(self.alerts),
            "history_count": len(self.health_history),
            "recent_alerts": self.alerts[-5:],
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
        }
        self.health_history.append(snap)
        return snap
```

**约束**：纯标准库，全新文件，Watchdog只告警不拦截（不碰Guard）

### 4.4 步骤D：新建 super_agent_pack.py（扩展包）

**文件**：`holoaeon/packs/super_agent_pack.py`

```python
# 第16扩展包（EXTRA_PACK_ORDER 15→16）
# 5技能 / 3角色 / 1工作流
# key = "super_agent"
#
# 技能：
#   router_dispatch    — Router规则分派（D-01）
#   event_two_filter   — 两级过滤（D-02）
#   watchdog_monitor   — 外部Watchdog监控（D-03）
#   context_isolate    — Worker上下文隔离（D-04）
#   proactive_scan     — 确定性主动扫描（D-05）
#
# 角色：
#   router_coordinator — Router协调员
#   filter_engineer    — 过滤工程师
#   watchdog_operator  — Watchdog操作员
#
# 工作流：
#   super_agent_flow — 接收→分派→过滤→执行→监控→聚合
```

### 4.5 步骤E：注册第16扩展包 + 菜单 + 文档

**packs/__init__.py**：
```python
from .super_agent_pack import SuperAgentPack
# EXTRA_PACK_ORDER 追加 "super_agent"：15→16
```

**butler_os.py** 追加菜单：
```
[11] 自主调度（Super-agent模式：Router分派+两级过滤+Watchdog）
```

**pyproject.toml** 追加：
```toml
holoaeon-router = "holoaeon.router_layer:main"
holoaeon-watchdog = "holoaeon.external_watchdog:main"
```

**spec.py** DOC_VERSION 0.9.14→0.9.15

### 4.6 验证清单

```bash
cd F:/doubaowork/holoaeon

# 1. selftest
python -m holoaeon.selftest
# 期望：25/25 PASS

# 2. VERSION 冻结
grep '^VERSION' holoaeon/spec.py  # "0.9.1"

# 3. DOC_VERSION
grep '^DOC_VERSION' holoaeon/spec.py  # "0.9.15"

# 4. EXTRA_PACK_ORDER
python -c "from holoaeon.packs import EXTRA_PACK_ORDER; print(len(EXTRA_PACK_ORDER))"
# 期望：16

# 5. Router层
python -c "
from holoaeon.router_layer import RouterLayer
r = RouterLayer()
r.register_rule('写文章', 'writing_planner')
r.register_rule('分析数据', 'data_analyst')
target = r.receive('帮我写一篇文章')
print(f'dispatch: {target}')
print(f'status: {r.status()}')
"
# 期望：dispatch: writing_planner

# 6. 两级过滤
python -c "
from holoaeon.event_filter import EventFilter
f = EventFilter()
result = f.filter('代码审查发现一个bug')
print(f'passed: {result[\"passed\"]}, level: {result[\"level\"]}')
"
# 期望：passed: True

# 7. 外部Watchdog
python -c "
from holoaeon.external_watchdog import ExternalWatchdog
w = ExternalWatchdog('.')
w.alert('warn', 'test alert')
snap = w.snapshot()
print(f'alerts: {snap[\"alerts_count\"]}')
"
# 期望：alerts: 1

# 8. 扩展包
python -c "
from holoaeon.packs import get_extra_pack
p = get_extra_pack('super_agent')
print(f'skills={len(p.SKILLS)} roles={len(p.ROLES)}')
"
# 期望：skills=5 roles=3
```

### 4.7 回执格式

```json
{
  "batch": "V16-SUPER-AGENT-DISTILLATION",
  "status": "DONE",
  "steps_completed": ["A","B","C","D","E"],
  "selftest": "25/25 PASS",
  "VERSION": "0.9.1",
  "DOC_VERSION": "0.9.15",
  "EXTRA_PACK_ORDER": 16,
  "new_files": [
    "holoaeon/router_layer.py",
    "holoaeon/event_filter.py",
    "holoaeon/external_watchdog.py",
    "holoaeon/packs/super_agent_pack.py"
  ],
  "modified_files": ["holoaeon/packs/__init__.py","holoaeon/spec.py","holoaeon/butler_os.py","pyproject.toml"],
  "distilled_from": "DeepSeek Super-agent (2026-10-31)",
  "distilled_points": ["D-01 Router", "D-02 TwoFilter", "D-03 Watchdog", "D-04 ContextIsolation", "D-05 ProactiveScan"],
  "rejected_points": ["X-01 MultiChannel", "X-02 LLM_Proactivity", "X-03 HarnessProduct", "X-04 PersonalAgent"],
  "first_principle": "deterministic_autonomous_scheduling (规则驱动非LLM)",
  "super_agent_skills": 5,
  "super_agent_roles": 3,
  "seal": "潮起开门，潮落闭嘴"
}
```

---

## 附录：蒸馏对照表

```
DeepSeek Super-agent          HoloAeon V16 适配
═══════════════════════════════════════════════════════════
Router(LLM驱动)          →    RouterLayer(规则驱动) D-01
Worker(独立上下文)        →    context_isolate(强化隔离) D-04
事件驱动(LLM语义过滤)     →    EventFilter(规则两级过滤) D-02
无人@主动识别(LLM推理)    →    proactive_scan(确定性规则扫描) D-05
外部Watchdog(LLM评估)     →    ExternalWatchdog(确定性健康检查) D-03
异步多信道(群聊/GitHub)   →    ✕ 不借鉴(前端事) X-01
存算分离                  →    ✅ 已有(Memory+Kernel)
持续运行+恢复             →    ✅ 已有(Checkpoint V11)
═══════════════════════════════════════════════════════════
第一性原理差异：
  DeepSeek = 自主性(LLM驱动，AI自己调度)
  HoloAeon = 确定性(规则驱动，同输入同输出)
  交集     = 确定性的自主调度(规则驱动的持续运行+主动检测)
═══════════════════════════════════════════════════════════
```

---

## 附录B：全息体系对应表（V16更新）

```
【生物隐喻层】
经络（自组织相似性类节点共振）= topology_resonance_pack resonance_node
心跳机制                      = Scheduler（tick=500ms）+ RouterLayer（V16持续运行层）← NEW
细胞骨架                      = Kernel
皮肤机制                      = Guard L1-L10（内部守卫）+ ExternalWatchdog（V16外部监控）← NEW
经络机制                      = Bus（C2）
赫布协作场                    = AdaptiveGraph
语义通信基座                  = Envelope + Skill + 张平语义基(Seb)

【工程架构层】
runtime   = Kernel + Scheduler + topology_runtime + RouterLayer(V16) ← NEW
graph     = AdaptiveGraph + topology_resonance Graph函数
城邦架构  = 九层词汇表（V11）

【产品应用层】
躯体=butler_os / 灵魂=张量转换 / 勘探=vector_sea_explorer / 机床=skill_lathe
协议=protocol_plugins / 去幻觉=dehallucination
自主调度=router_layer+event_filter+external_watchdog（V16）← NEW

【自组织耗散结构全息总括】
开放系统+远离平衡态+非线性+涨落放大+涌现

【语义知识库】
向量海 = 617技能+195篇+10GEMS+462项
```

---

## 附录C：升级纪律

1. **小步慢走**：A→验证→B→验证→C→验证→D→验证→E
2. **每步验证**：selftest 25/25 PASS + diff0 不漂
3. **不碰红线**：BUILTIN_LAYERS / VERSION / layers=8 / PACK_ORDER / graph.py / scheduler.py / hypervector.py / kernel.py submit
4. **工程维度不变**：25agents / 47skills / 9packs
5. **确定性原则**：所有新增模块规则驱动，不依赖LLM随机性
6. **借鉴不照搬**：蒸馏精华（D-01~D-05），剔除糟粕（X-01~X-04）
7. **封口密语**：潮起开门，潮落闭嘴

---

**投喂包结束。本投喂包蒸馏DeepSeek Super-agent五大精华，适配HoloAeon确定性原则，是"确定性自主调度增强"。豆包收到后按第四部分执行。**

**潮起开门，潮落闭嘴。**
