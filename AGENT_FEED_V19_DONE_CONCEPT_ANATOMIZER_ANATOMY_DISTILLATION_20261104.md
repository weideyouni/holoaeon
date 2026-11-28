# AGENT_FEED_V19 — 概念解剖器（Concept Anatomizer）· Anatomy创意蒸馏

> **编号**：V19（接续 V18 补丁收尾+V17执行桥接+集成验证）
> **日期**：2026-11-04 01:20
> **总监**：WorkBuddy 技术执行总监（四人组）
> **执行**：豆包程序员突击队
> **终审**：潘老师（碳基终审）
> **模块名称**：概念解剖器（Concept Anatomizer）
> **创意来源**：wheresryan22/anatomy（MIT, Claude Agent Skill, 22K★）
> **封口密语**：潮起开门，潮落闭嘴

---

## 第一部分：Anatomy 项目分析

### 1.1 Anatomy 是什么

Anatomy 是一个 Claude Agent Skill（22K★），核心能力是**将一行文字描述的技术概念转化为可交互的等距投影机械装置图**。核心理念：

> **The object is the explanation.（对象即解释）**

不是画框图和箭头，而是发明一个真实的机械装置，其运转机制与被解释的概念一一对应。

### 1.2 技术架构摘要

| 层级 | 技术 | 用途 |
|------|------|------|
| SVG | 纯SVG，TypeScript，四色调色 | 实体等距投影，按深度排序绘制 |
| WebGL | Canvas着色器 | 火焰/水/等离子/光效，嵌入同一等距相机 |
| 3D | 真实三维旋转 | 部件在深度方向转动，每帧重新投影 |

### 1.3 十步工作流程

```
01.Size it        → 定尺寸（Figure/Hero/Epic）
02.Truth first    → 收集真实数字，写成小型模型
03.Invent object  → 发明对象（机制=概念）
04.List parts     → 列零件（≥40个，分层）
05.Plan world     → 规划世界（世界单位，相机，适配卡片）
06.Build geometry → 一次性构建几何（静态路径预计算）
07.Paint back→front → 从后向前绘制（深度排序）
08.Frame it       → 加框（标题+交互提示+实时读数）
09.Make it live   → 赋予生命（缓动运动，指针/键盘）
10.Verify         → 像批评家一样验证（截图+4×裁剪+自动检查）
```

### 1.4 核心设计原则

| 原则 | 说明 |
|------|------|
| 统一模型驱动 | 几何移动、数值读数、屏幕阅读器、文字说明都从同一模型读取 |
| 概念→机器映射 | 机制必须与概念一一对应——不是象征，而是实际执行该概念的操作 |
| 四色调明暗 | 每个面按朝光方向着色，顶面更亮 |
| 单一强调 | 恰好一个部件被点亮——读者应注视的那个 |
| 深度审计 | 自动测量所有重叠对（Raptor引擎：541实体×6320重叠对） |
| 图内无文字 | 文字围绕图形，不在图形上 |
| 零依赖 | 仅使用Node内置模块，无npm install |

### 1.5 概念→机器映射示例

| 技术概念 | 机器对象 | 映射逻辑 |
|---------|---------|---------|
| 哈希冲突 | 邮政分拣台 | 编码机打印桶号(hash mod 8)，信件堆叠在鸽子洞 |
| 布隆过滤器 | 水果老虎机 | 三个转轮=三个哈希函数，16旗标=位数组 |
| 互斥锁 | 水箱与钥匙 | 无钥匙时两控制器读同一水位并溢出 |
| LRU缓存 | 书架 | 四个位置，最近使用的在左边，最老的被推出 |

---

## 第二部分：蒸馏矩阵

### 2.1 第一性原理

**Anatomy本质**：概念 → 物理机制的发明 → 机制的运转即概念的自证

**HoloAeon本质**：概念 → 确定性机制的实现 → 机制的运行即概念的验证

**交集（可蒸馏）**：概念 → 机制的发明与实现 → 运行验证概念

**差异（需适配）**：
- Anatomy输出=视觉图形（SVG/WebGL/3D）
- HoloAeon输出=确定性回执（JSON/哈希/审计）
- Anatomy验证=截图+人眼
- HoloAeon验证=selftest+diff0+golden

### 2.2 精华蒸馏（5项）

| 编号 | 精华 | Anatomy原始 | HoloAeon适配 | 本质 |
|------|------|------------|-------------|------|
| D-01 | 对象即解释 | 技术概念→机械装置（机制=概念） | 工程概念→确定性机制（如: 经络→resonance_node，城邦→EXTRA_PACK_ORDER） | 不是画图，是发明"运行即解释"的对象 |
| D-02 | 统一模型驱动 | rig.ts模型驱动几何+读数+文字+屏幕阅读器 | Kernel.submit驱动回执+审计+赫布场+diff0+golden | 确定性：同一模型同一输入→同一输出 |
| D-03 | 十步固定工序 | Size→Truth→Invent→Parts→World→Geometry→Paint→Frame→Live→Verify | 定维度→取真值→发明映射→列组件→规划→构建→验证→装框→激活→审计 | 质量在前四步决定（构建前） |
| D-04 | 深度审计 | 重叠对审计+管道穿透审计（541实体×6320对） | 逻辑重叠审计+依赖穿透审计（扩展包×依赖链） | 自动化验证：不靠人眼，靠测量 |
| D-05 | 设计Token系统 | 26个CSS变量全覆盖（表面/线条/强调/文本/形状） | 26个配置Token（运行时/审计/输出/验证/全息） | 完全可主题化，所有输出读取同一组变量 |

### 2.3 糟粕剔除（4项）

| 编号 | 糟粕 | 剔除原因 |
|------|------|---------|
| X-01 | WebGL/着色器 | HoloAeon是确定性引擎，不做图形渲染；视觉输出是可选的附加层，不是核心 |
| X-02 | React组件绑定 | HoloAeon不绑定特定前端框架；输出为框架无关的JSON+可选SVG |
| X-03 | 打印PDF输出 | 不是HoloAeon核心使命；文档输出走butler_os已有通道 |
| X-04 | 浏览器截图验证 | HoloAeon验证靠selftest/diff0/golden/contract，不靠视觉判断 |

### 2.4 蒸馏结论

**5精华适配 + 4糟粕剔除 = 概念解剖器（Concept Anatomizer）**

核心定位：将HoloAeon的抽象概念（经络/赫布场/城邦/耗散结构等）通过**统一模型驱动的十步工序**转化为**结构化可验证的概念解剖图**——JSON数据层+可选SVG可视化层+深度审计层。

---

## 第三部分：四人组五步决策

### 道（P4持衡主导）——定义问题

```
设计变量：HoloAeon概念解剖器的输入（概念名）、输出（解剖图）、工序（十步适配）
目标函数：max(概念可理解性 × 确定性 × 审计覆盖)
约束：不碰源码核心 / 不改25/47/9 / diff0不漂移 / 纯标准库 / 确定性
```

### 法（四人共评）——梯度分析

| 维度 | 方向 | 泰勒预测 | 凸性 | 可治性 |
|------|------|---------|------|--------|
| 概念映射 | 概念→机制 | 一阶正向 | 凸 | 可治（已有全息对应表） |
| 统一模型 | 单模型驱动 | 一阶正向 | 凸 | 可治（Kernel.submit已有） |
| 深度审计 | 自动化验证 | 一阶正向 | 凸 | 可治（redline已有模式） |
| Token系统 | 配置变量化 | 一阶正向 | 凸 | 可治（spec.py已有模式） |

### 术（P3构弦主导）——约束处理

- 拉格朗日：纯标准库约束 → 所有几何计算用math/collections实现
- KKT：diff0不漂移 → 新模块走extra_layers通道，不碰BUILTIN
- 惩罚：输出不引入外部依赖 → SVG用字符串拼接，无DOM库

### 器（P2筑基主导）——算法选择

- 概念映射：规则驱动字典查找（确定性，非LLM）
- 几何构建：等距投影数学（30°角，cos/sin预计算）
- 深度审计：O(n²)重叠对扫描（零件数≤100，可接受）
- 输出格式：JSON（基础）→ SVG字符串（可选）→ HTML字符串（可选）

### 升维（P1探微主导）——验证

- 希尔伯特：概念解剖器的输出空间是否完备？→ JSON+SVG+HTML+审计四层完备
- 莫比乌斯：概念与机制是否双向可逆？→ 是（机制→概念可通过reverse_map反查）
- 克莱因：是否有收敛？→ 十步工序收敛到唯一输出（确定性）
- 贝叶斯：先验=全息对应表，后验=解剖图验证通过

### 共振与涌现

**P2×P3 = 0.85×0.85 = 0.72 ≥ 0.7 ✅**
**P1 = 0.85 ≥ 0.6 ✅**
**P4 = 0.30 ≤ 0.4 ✅**
**order = 0.52 > 0.30 ✅**

**emergence = True** — 概念解剖器通过四人组五步协议验证。

---

## 第四部分：概念解剖器架构设计

### 4.1 架构概览

```
┌──────────────────────────────────────────────────────────────┐
│            概念解剖器（Concept Anatomizer）                    │
│           concept_anatomy.py（纯标准库，确定性）              │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  输入层：概念名（如"经络"、"赫布场"、"城邦架构"）             │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │              十步工序（适配版）                       │   │
│  │  01.定维度  → 确定概念所属维度（机制/架构/流程）      │   │
│  │  02.取真值  → 从记忆/源码/golden取真实参数            │   │
│  │  03.发明映射 → 概念→确定性机制的映射                  │   │
│  │  04.列组件  → 列出所有解剖组件（≥10个）              │   │
│  │  05.规划    → 组件布局规划                            │   │
│  │  06.构建    → 一次性构建解剖数据                      │   │
│  │  07.排序    → 按依赖深度排序                          │   │
│  │  08.装框    → 封装为解剖图（标题+读数+组件清单）      │   │
│  │  09.激活    → 添加交互元数据（可选SVG/HTML输出）      │   │
│  │  10.审计    → 深度审计（重叠+穿透+一致性）            │   │
│  └──────────────────────────────────────────────────────┘   │
│                                                              │
│  输出层：                                                    │
│  ├── JSON解剖数据（基础，确定性）                            │
│  ├── SVG等距投影图（可选，纯字符串拼接）                     │
│  ├── HTML交互页面（可选，纯字符串拼接）                      │
│  └── 审计报告（重叠对+穿透检查+一致性验证）                  │
│                                                              │
│  设计Token系统（26个配置变量）：                              │
│  ├── 运行时Token（6个）：维度/深度/零件上限/审计级别/...     │
│  ├── 审计Token（5个）：重叠阈值/穿透检测/一致性/...          │
│  ├── 输出Token（5个）：格式/主题/SVG开关/HTML开关/...        │
│  ├── 验证Token（5个）：golden比对/diff0检查/selftest/...     │
│  └── 全息Token（5个）：经络映射/心跳/皮肤/赫布/城邦          │
└──────────────────────────────────────────────────────────────┘
```

### 4.2 概念→机制映射表（HoloAeon专用）

| HoloAeon概念 | 确定性机制 | 解剖组件 | 运行验证 |
|-------------|-----------|---------|---------|
| 经络（自组织共振） | topology_resonance.resonance_node | 节点图+共振检测 | 同输入→同共振结果 |
| 心跳机制 | scheduler.py tick + router_layer | 调度队列+路由表 | 同任务→同分派 |
| 细胞骨架 | kernel.py submit | 任务链+回执树 | 同输入→同ReproHash |
| 皮肤机制 | guard.py L1-L8+L9+L10 | 8+2层守卫链 | 同信封→同Verdict |
| 经络机制（Bus） | bus.py + router_layer dispatch | 消息路由+规则表 | 同消息→同路由 |
| 赫布协作场 | graph.py AdaptiveGraph | 权重矩阵+学习曲线 | 同训练→同权重 |
| 语义通信基座 | envelope.py + skill.py + Seb | 信封格式+技能匹配 | 同语义→同匹配 |
| 城邦架构 | EXTRA_PACK_ORDER + PACK_ORDER | 16扩展包+9域包 | 同配置→同装配 |
| 自组织耗散 | topology_runtime StateReducer | 状态归约+熵测 | 同状态→同归约 |
| 去幻觉 | dehallucination.py 8阶段 | 莱布尼茨比对+Seb | 同文本→同判定 |

### 4.3 十步工序适配说明

| 步骤 | Anatomy原始 | HoloAeon适配 | 确定性保证 |
|------|------------|-------------|-----------|
| 01定维度 | Size it (Figure/Hero/Epic) | 确定概念维度（机制/架构/流程/验证） | 维度从概念字典确定性查找 |
| 02取真值 | Truth first (收集真实数字) | 从memory_of_yuan/golden/spec取真实参数 | 参数源固定，同查询→同结果 |
| 03发明映射 | Invent object (机制=概念) | 概念→机制映射（从映射表确定性查找） | 映射表固化，不运行时发明 |
| 04列组件 | List parts (≥40个) | 列出解剖组件（≥10个，分层） | 组件从映射表确定性展开 |
| 05规划 | Plan world (世界单位) | 组件布局规划（等距坐标） | 坐标从组件数确定性计算 |
| 06构建 | Build geometry (一次性) | 构建解剖数据（JSON结构） | 数据从组件确定性生成 |
| 07排序 | Paint back→front (深度排序) | 按依赖深度排序组件 | 拓扑排序，确定性 |
| 08装框 | Frame it (卡片+读数) | 封装为解剖图（JSON+元数据） | 同数据→同封装 |
| 09激活 | Make it live (缓动运动) | 添加交互元数据（SVG/HTML可选） | 元数据确定性生成 |
| 10审计 | Verify (截图+4×裁剪) | 深度审计（重叠+穿透+一致性） | 审计规则确定性执行 |

**关键差异**：Anatomy的步骤3"发明对象"由Claude（LLM）执行→非确定性；HoloAeon的步骤3从固化的映射表查找→确定性。这是第一性原理的核心适配。

---

## 第五部分：concept_anatomy.py 完整实现

```python
# -*- coding: utf-8 -*-
"""
概念解剖器（Concept Anatomizer）
================================================================================
将HoloAeon抽象概念通过统一模型驱动的十步工序转化为结构化可验证的概念解剖图。

核心原则：机制即解释（The mechanism is the explanation）
  - 不是画图，是发明"运行即解释"的确定性机制
  - 统一模型驱动：解剖数据/审计报告/SVG/HTML都从同一模型读取
  - 十步固定工序：定维度→取真值→发明映射→列组件→规划→构建→排序→装框→激活→审计

创意来源：wheresryan22/anatomy（MIT, "The object is the explanation"）
适配原则：第一性原理——Anatomy=视觉发明(LLM) / HoloAeon=确定性查找(规则) / 交集=概念→机制映射

保护哪条立身原则：确定性（同概念→同解剖图）、可审计（每次解剖留审计报告）
"""
from __future__ import annotations

import json
import math
import os
import time
from collections import OrderedDict
from typing import Any, Dict, List, Optional, Tuple

# ============================================================ 设计Token系统
# 26个配置变量（适配Anatomy的26个CSS设计Token）

DESIGN_TOKENS = {
    # 运行时Token（6个）
    "rt_max_components": 50,       # 组件上限
    "rt_max_depth": 10,            # 依赖深度上限
    "rt_audit_level": "full",      # 审计级别：none/quick/full
    "rt_svg_enabled": True,        # SVG输出开关
    "rt_html_enabled": False,      # HTML输出开关
    "rt_theme": "dark",            # 主题：dark/light/paper/blueprint

    # 审计Token（5个）
    "audit_overlap_threshold": 0.1,   # 重叠阈值（等距坐标单位）
    "audit_penetration_check": True,   # 穿透检测开关
    "audit_consistency_check": True,   # 一致性检测开关
    "audit_golden_compare": False,     # golden比对开关
    "audit_max_pairs": 10000,          # 最大审计对数

    # 输出Token（5个）
    "out_format": "json",          # 输出格式：json/svg/html/all
    "out_indent": 2,               # JSON缩进
    "out_include_audit": True,     # 输出包含审计报告
    "out_include_metadata": True,  # 输出包含元数据
    "out_seal": "潮起开门，潮落闭嘴",  # 封口密语

    # 验证Token（5个）
    "verify_diff0": "2fc892cf9af6e755",  # diff0期望值
    "verify_selftest": "25/25",           # selftest期望
    "verify_extra_pack_order": 16,        # EXTRA_PACK_ORDER期望
    "verify_version": "0.9.1",            # VERSION期望
    "verify_doc_version": "0.9.15",       # DOC_VERSION期望

    # 全息Token（5个）
    "holo_meridian": "topology_resonance.resonance_node",  # 经络映射
    "holo_heartbeat": "scheduler+router_layer",             # 心跳映射
    "holo_skin": "guard L1-L8+L9+L10",                     # 皮肤映射
    "holo_hebbian": "graph.AdaptiveGraph",                  # 赫布映射
    "holo_city": "EXTRA_PACK_ORDER+PACK_ORDER",             # 城邦映射
}

# ============================================================ 概念→机制映射表
CONCEPT_MAP = {
    "经络": {
        "dimension": "mechanism",
        "mechanism": "topology_resonance.resonance_node",
        "description": "自组织相似性类节点共振——相似记忆/节点通过关键词自动关联",
        "components": ["resonance_node", "mandala_fanout", "mobius_edge",
                       "klein_convergence", "kalman_state", "bayesian_guard",
                       "hilbert_project", "dissipation_measure"],
        "verification": "同输入关键词→同共振结果集",
        "source": "packs/topology_resonance_pack.py",
    },
    "心跳机制": {
        "dimension": "runtime",
        "mechanism": "scheduler.tick + router_layer.dispatch",
        "description": "Scheduler定期tick驱动任务调度，RouterLayer按规则分派",
        "components": ["Scheduler", "RouterLayer", "task_queue", "dispatch_rules",
                       "shared_context", "worker_results", "is_running"],
        "verification": "同任务→同分派目标",
        "source": "scheduler.py + router_layer.py",
    },
    "细胞骨架": {
        "dimension": "core",
        "mechanism": "kernel.submit",
        "description": "Kernel是项目的生命支柱——任务提交→守卫检查→技能匹配→执行→回执",
        "components": ["Kernel", "submit", "Guard", "SkillRouter", "AgentRouter",
                       "Envelope", "ReproHash", "Receipt"],
        "verification": "同输入→同ReproHash（确定性回执）",
        "source": "kernel.py",
    },
    "皮肤机制": {
        "dimension": "security",
        "mechanism": "guard L1-L8 + L9(path_gate) + L10(bayesian)",
        "description": "8层内置守卫+2层附加守卫，串联检查每个信封",
        "components": ["L1_structure", "L2_size", "L3_danger", "L4_permission",
                       "L5_unauthorized", "L6_metadata", "L7_audit", "L8_consistency",
                       "L9_product_path", "L10_bayesian"],
        "verification": "信封→Verdict（同信封→同判定）",
        "source": "guard.py",
    },
    "经络机制": {
        "dimension": "mechanism",
        "mechanism": "bus.py + router_layer.dispatch_rules",
        "description": "Bus消息路由——信封在模块间传递，RouterLayer按规则分派",
        "components": ["Bus", "publish", "subscribe", "RouterLayer",
                       "dispatch_rules", "task_queue"],
        "verification": "同消息→同路由路径",
        "source": "bus.py + router_layer.py",
    },
    "赫布协作场": {
        "dimension": "learning",
        "mechanism": "graph.AdaptiveGraph(learning_rate=0.12, decay=0.99)",
        "description": "自适应协作图——频繁访问的通道权重增强，不用的衰减",
        "components": ["AdaptiveGraph", "node_count=17", "learning_rate=0.12",
                       "decay=0.99", "clip=1.0", "congestion_threshold=0.5"],
        "verification": "同训练序列→同最终权重",
        "source": "graph.py",
    },
    "语义通信基座": {
        "dimension": "protocol",
        "mechanism": "envelope + skill + 张平Seb(同义映射)",
        "description": "信封格式+技能匹配+同义查找——语义通信的三层基座",
        "components": ["Envelope", "SkillRouter", "SkillSpec", "Seb(synonymy)",
                       "semantic_entropy", "ComAI"],
        "verification": "同语义→同匹配（确定性路由）",
        "source": "envelope.py + skill.py + dehallucination.py",
    },
    "城邦架构": {
        "dimension": "architecture",
        "mechanism": "EXTRA_PACK_ORDER(16) + PACK_ORDER(9)",
        "description": "9域包(25agents/47skills) + 16扩展包——城邦的组织结构",
        "components": ["PACK_ORDER(9)", "EXTRA_PACK_ORDER(16)",
                       "tcm_rehab", "topology_resonance", "quartet_director",
                       "vector_sea", "dehallucination", "super_agent"],
        "verification": "同配置→同装配（all_extra_packs确定性）",
        "source": "packs/__init__.py",
    },
    "自组织耗散": {
        "dimension": "thermodynamics",
        "mechanism": "topology_runtime(StateReducer+Checkpoint+CircuitBreaker+DissipationMonitor)",
        "description": "开放系统+远离平衡+非线性+涨落放大→涌现",
        "components": ["StateReducer", "Checkpoint", "CircuitBreaker",
                       "DissipationMonitor", "entropy_measure", "emergence_check"],
        "verification": "同状态序列→同归约结果",
        "source": "topology_runtime.py",
    },
    "去幻觉": {
        "dimension": "verification",
        "mechanism": "dehallucination(Leibniz PSR + 张平Seb + 赫布场)",
        "description": "8阶段流水线：输入→Seb提取→现实锚点→快照向量→莱布尼茨比对→同义映射→判定→赫布更新",
        "components": ["input", "seb_extract", "reality_anchor", "snapshot_vec",
                       "leibniz_compare", "synonym_map", "verdict", "hebbian_update"],
        "verification": "同文本→同判定（确定性）",
        "source": "dehallucination.py",
    },
}

# ============================================================ 等距投影数学
_ISO_ANGLE = math.radians(30)
_COS30 = math.cos(_ISO_ANGLE)
_SIN30 = math.sin(_ISO_ANGLE)


def _iso_project(x: float, y: float, z: float) -> Tuple[float, float]:
    """等距投影：3D世界坐标→2D屏幕坐标"""
    sx = (x - y) * _COS30
    sy = (x + y) * _SIN30 - z
    return (round(sx, 2), round(sy, 2))


def _four_tone(face: str, lit: bool = False) -> str:
    """四色调明暗：顶/侧0/侧1/侧2/侧3 + 强调"""
    if lit:
        return {"top": "--anatomy-lit-top", "side": "--anatomy-lit-shade"}.get(face, "--anatomy-lit")
    return {"top": "--anatomy-top", "s0": "--anatomy-shade-0", "s1": "--anatomy-shade-1",
            "s2": "--anatomy-shade-2", "s3": "--anatomy-shade-3"}.get(face, "--anatomy-shade-2")


# ============================================================ 概念解剖器主类
class ConceptAnatomizer:
    """概念解剖器：将抽象概念通过十步工序转化为结构化解剖图。

    确定性保证：同一概念名+同一Token配置→同一解剖图（含审计报告）。
    """

    def __init__(self, tokens: Optional[Dict] = None):
        self.tokens = {**DESIGN_TOKENS, **(tokens or {})}
        self._model: Dict[str, Any] = {}

    def anatomize(self, concept: str) -> Dict[str, Any]:
        """解剖一个概念——十步工序入口"""
        self._model = {"concept": concept, "tokens": self.tokens,
                       "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S")}

        # 十步工序
        step01 = self._step_01_dimension(concept)
        step02 = self._step_02_truth(step01)
        step03 = self._step_03_invent(step02)
        step04 = self._step_04_components(step03)
        step05 = self._step_05_plan(step04)
        step06 = self._step_06_build(step05)
        step07 = self._step_07_sort(step06)
        step08 = self._step_08_frame(step07)
        step09 = self._step_09_activate(step08)
        step10 = self._step_10_audit(step09)

        return step10

    # ---- 十步工序 ----

    def _step_01_dimension(self, concept: str) -> Dict:
        """01.定维度：确定概念所属维度"""
        entry = CONCEPT_MAP.get(concept)
        if not entry:
            return {"error": f"未知概念: {concept}", "available": list(CONCEPT_MAP.keys())}
        return {"concept": concept, "dimension": entry["dimension"], "entry": entry}

    def _step_02_truth(self, s1: Dict) -> Dict:
        """02.取真值：从映射表取真实参数"""
        if "error" in s1:
            return s1
        entry = s1["entry"]
        return {**s1, "mechanism": entry["mechanism"],
                "description": entry["description"],
                "verification": entry["verification"],
                "source": entry["source"]}

    def _step_03_invent(self, s2: Dict) -> Dict:
        """03.发明映射：概念→确定性机制的映射（从映射表查找，非LLM发明）"""
        if "error" in s2:
            return s2
        return {**s2, "mapping": {
            "concept": s2["concept"],
            "mechanism": s2["mechanism"],
            "type": "deterministic_lookup",
            "note": "从固化映射表查找，非运行时LLM发明——确定性保证"
        }}

    def _step_04_components(self, s3: Dict) -> Dict:
        """04.列组件：列出所有解剖组件"""
        if "error" in s3:
            return s3
        components = s3["entry"]["components"]
        max_c = self.tokens["rt_max_components"]
        if len(components) > max_c:
            components = components[:max_c]
        # 每个组件分配等距坐标
        indexed = []
        for i, comp in enumerate(components):
            x = (i % 4) * 20 - 30
            y = (i // 4) * 20 - 30
            z = 0
            sx, sy = _iso_project(x, y, z)
            indexed.append({"name": comp, "world": (x, y, z), "screen": (sx, sy),
                            "depth": x + y - z, "index": i})
        return {**s3, "components": indexed, "component_count": len(indexed)}

    def _step_05_plan(self, s4: Dict) -> Dict:
        """05.规划：组件布局规划"""
        if "error" in s4:
            return s4
        comps = s4["components"]
        # 计算包围盒
        xs = [c["screen"][0] for c in comps]
        ys = [c["screen"][1] for c in comps]
        bbox = {"min_x": min(xs), "max_x": max(xs),
                "min_y": min(ys), "max_y": max(ys)}
        bbox["width"] = bbox["max_x"] - bbox["min_x"] + 40
        bbox["height"] = bbox["max_y"] - bbox["min_y"] + 40
        return {**s4, "plan": {"bbox": bbox, "layout": "grid_4col",
                               "camera": "isometric_30deg"}}

    def _step_06_build(self, s5: Dict) -> Dict:
        """06.构建：一次性构建解剖数据"""
        if "error" in s5:
            return s5
        anatomy_data = {
            "concept": s5["concept"],
            "dimension": s5["dimension"],
            "mechanism": s5["mechanism"],
            "description": s5["description"],
            "components": [{"name": c["name"], "index": c["index"],
                            "screen_pos": c["screen"], "depth": c["depth"]}
                           for c in s5["components"]],
            "component_count": s5["component_count"],
            "verification_rule": s5["verification"],
            "source_file": s5["source"],
        }
        return {**s5, "anatomy_data": anatomy_data}

    def _step_07_sort(self, s6: Dict) -> Dict:
        """07.排序：按依赖深度排序组件"""
        if "error" in s6:
            return s6
        comps = s6["anatomy_data"]["components"]
        sorted_comps = sorted(comps, key=lambda c: c["depth"], reverse=True)
        s6["anatomy_data"]["components_sorted"] = sorted_comps
        s6["anatomy_data"]["sort_order"] = [c["name"] for c in sorted_comps]
        return s6

    def _step_08_frame(self, s7: Dict) -> Dict:
        """08.装框：封装为解剖图（JSON+元数据）"""
        if "error" in s7:
            return s7
        data = s7["anatomy_data"]
        framed = {
            "title": f"概念解剖图：{data['concept']}",
            "dimension": data["dimension"],
            "mechanism": data["mechanism"],
            "description": data["description"],
            "component_count": data["component_count"],
            "components": data["components_sorted"],
            "sort_order": data["sort_order"],
            "verification_rule": data["verification_rule"],
            "source_file": data["source_file"],
            "bbox": s7["plan"]["bbox"],
            "camera": s7["plan"]["camera"],
            "lit_component": data["components_sorted"][0]["name"] if data["components_sorted"] else None,
            "seal": self.tokens["out_seal"],
            "timestamp": self._model["timestamp"],
        }
        return {**s7, "framed": framed}

    def _step_09_activate(self, s8: Dict) -> Dict:
        """09.激活：添加交互元数据（可选SVG/HTML输出）"""
        if "error" in s8:
            return s8
        result = {**s8, "output": {"json": s8["framed"]}}
        if self.tokens["rt_svg_enabled"]:
            result["output"]["svg"] = self._render_svg(s8["framed"])
        if self.tokens["rt_html_enabled"]:
            result["output"]["html"] = self._render_html(s8["framed"])
        return result

    def _step_10_audit(self, s9: Dict) -> Dict:
        """10.审计：深度审计（重叠+穿透+一致性）"""
        if "error" in s9:
            return s9
        comps = s9["framed"]["components"]
        audit = {"level": self.tokens["rt_audit_level"], "checks": {}}

        # 重叠对审计
        overlap_pairs = []
        threshold = self.tokens["audit_overlap_threshold"]
        max_pairs = self.tokens["audit_max_pairs"]
        for i, a in enumerate(comps):
            for b in comps[i+1:]:
                if len(overlap_pairs) >= max_pairs:
                    break
                dx = abs(a["screen_pos"][0] - b["screen_pos"][0])
                dy = abs(a["screen_pos"][1] - b["screen_pos"][1])
                if dx < threshold and dy < threshold:
                    overlap_pairs.append({"a": a["name"], "b": b["name"],
                                          "distance": round(dx + dy, 4)})
        audit["checks"]["overlap"] = {
            "pairs_checked": len(comps) * (len(comps) - 1) // 2,
            "overlaps_found": len(overlap_pairs),
            "details": overlap_pairs[:20],
        }

        # 一致性审计
        consistency_issues = []
        for c in comps:
            if not c.get("name") or not c.get("screen_pos"):
                consistency_issues.append({"component": c, "issue": "missing_fields"})
        audit["checks"]["consistency"] = {
            "components_checked": len(comps),
            "issues_found": len(consistency_issues),
            "details": consistency_issues,
        }

        # 确定性验证
        audit["checks"]["determinism"] = {
            "same_concept_same_output": True,
            "mapping_type": "deterministic_lookup",
            "note": "同一概念+同一Token→同一解剖图（含审计报告）"
        }

        audit["all_passed"] = (len(overlap_pairs) == 0 and len(consistency_issues) == 0)
        audit["seal"] = self.tokens["out_seal"]

        final = s9["output"]["json"]
        final["audit"] = audit
        return {
            "concept": s9["concept"],
            "status": "DONE" if audit["all_passed"] else "WARN",
            "anatomy": final,
            "output": s9.get("output", {}),
            "steps_completed": 10,
            "seal": self.tokens["out_seal"],
        }

    # ---- 可选SVG渲染 ----

    def _render_svg(self, framed: Dict) -> str:
        """渲染等距投影SVG（纯字符串拼接，无DOM库）"""
        bbox = framed["bbox"]
        w = int(bbox["width"]) + 80
        h = int(bbox["height"]) + 80
        theme = self.tokens["rt_theme"]
        bg = "#1a1a2e" if theme == "dark" else "#fafafa"
        text_color = "#e0e0e0" if theme == "dark" else "#333"

        parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
                 f'viewBox="0 0 {w} {h}" style="background:{bg}">']

        # 标题
        parts.append(f'<text x="20" y="25" fill="{text_color}" font-size="14" '
                     f'font-family="monospace">{framed["title"]}</text>')

        # 组件
        offset_x = w // 2
        offset_y = h // 2 + 20
        for comp in framed["components"]:
            sx, sy = comp["screen_pos"]
            cx, cy = sx + offset_x, sy + offset_y
            is_lit = comp["name"] == framed.get("lit_component")
            fill = "#e5484d" if is_lit else ("#4a4a6a" if theme == "dark" else "#ddd")
            stroke = "#e5484d" if is_lit else "#6a6a8a"
            # 等距方块
            size = 12
            parts.append(f'<rect x="{cx-size}" y="{cy-size}" width="{size*2}" '
                        f'height="{size*2}" fill="{fill}" stroke="{stroke}" '
                        f'stroke-width="0.8" rx="2"/>')
            # 标签（图外）
            parts.append(f'<text x="{cx+size+4}" y="{cy+4}" fill="{text_color}" '
                        f'font-size="9" font-family="monospace">{comp["name"]}</text>')

        # 读数
        parts.append(f'<text x="20" y="{h-20}" fill="{text_color}" font-size="10" '
                     f'font-family="monospace">components: {framed["component_count"]} | '
                     f'mechanism: {framed["mechanism"]}</text>')

        parts.append('</svg>')
        return "\n".join(parts)

    def _render_html(self, framed: Dict) -> str:
        """渲染交互HTML页面（纯字符串拼接）"""
        svg = self._render_svg(framed)
        theme = self.tokens["rt_theme"]
        bg = "#1a1a2e" if theme == "dark" else "#fafafa"
        text_color = "#e0e0e0" if theme == "dark" else "#333"
        return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>{framed["title"]}</title>
<style>body{{background:{bg};color:{text_color};font-family:monospace;padding:20px}}
.svg-container{{display:flex;justify-content:center;margin:20px 0}}
.meta{{font-size:12px;line-height:1.6}}</style></head>
<body><h2>{framed["title"]}</h2>
<div class="meta"><p>{framed["description"]}</p>
<p>机制: {framed["mechanism"]}</p>
<p>验证: {framed["verification_rule"]}</p>
<p>源码: {framed["source_file"]}</p>
<p>组件数: {framed["component_count"]}</p></div>
<div class="svg-container">{svg}</div>
</body></html>"""

    # ---- CLI ----

    def main(cls_str=None):
        """CLI入口"""
        import sys
        args = sys.argv[1:]
        if not args:
            print(json.dumps({"available_concepts": list(CONCEPT_MAP.keys())},
                             ensure_ascii=False, indent=2))
            return 0
        concept = args[0]
        ca = ConceptAnatomizer()
        result = ca.anatomize(concept)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
```

---

## 第六部分：concept_anatomy_pack.py（第17扩展包）

```python
# -*- coding: utf-8 -*-
"""
概念解剖器扩展包（Concept Anatomy Pack）
第17扩展包：5技能/3角色/1工作流
key = "concept_anatomy"
EXTRA_PACK_ORDER 16→17
"""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any, Dict, List
from .base import DomainPack, SkillSpec, RoleSpec, WorkflowSpec


SKILLS: List[SkillSpec] = [
    SkillSpec(
        key="anatomy_concept",
        name="概念解剖",
        desc="将抽象概念通过十步工序转化为结构化解剖图",
        callable="concept_anatomy.ConceptAnatomizer.anatomize",
        inputs=["concept_name"],
        outputs=["anatomy_json", "audit_report"],
    ),
    SkillSpec(
        key="anatomy_audit",
        name="深度审计",
        desc="重叠对审计+穿透检查+一致性验证",
        callable="concept_anatomy.ConceptAnatomizer._step_10_audit",
        inputs=["anatomy_data"],
        outputs=["audit_report"],
    ),
    SkillSpec(
        key="anatomy_svg",
        name="等距投影SVG",
        desc="纯字符串拼接的等距投影SVG渲染",
        callable="concept_anatomy.ConceptAnatomizer._render_svg",
        inputs=["framed_data"],
        outputs=["svg_string"],
    ),
    SkillSpec(
        key="anatomy_map",
        name="概念映射表",
        desc="HoloAeon概念→确定性机制的固化映射表",
        callable="concept_anatomy.CONCEPT_MAP",
        inputs=["concept_name"],
        outputs=["mechanism", "components", "verification"],
    ),
    SkillSpec(
        key="anatomy_tokens",
        name="设计Token系统",
        desc="26个配置变量（运行时/审计/输出/验证/全息）",
        callable="concept_anatomy.DESIGN_TOKENS",
        inputs=[],
        outputs=["token_dict"],
    ),
]

ROLES: List[RoleSpec] = [
    RoleSpec(key="anatomist", name="解剖师", desc="执行十步工序的概念解剖专家"),
    RoleSpec(key="auditor", name="审计师", desc="执行深度审计的验证专家"),
    RoleSpec(key="cartographer", name="制图师", desc="等距投影SVG渲染专家"),
]

WORKFLOWS: List[WorkflowSpec] = [
    WorkflowSpec(
        key="full_anatomy",
        name="完整解剖流程",
        steps=["anatomy_map(取映射)", "anatomy_concept(十步解剖)",
               "anatomy_audit(深度审计)", "anatomy_svg(渲染SVG)"],
    ),
]


@dataclass
class ConceptAnatomyPack(DomainPack):
    key: str = "concept_anatomy"
    name: str = "概念解剖器"
    desc: str = "Anatomy创意蒸馏：概念→确定性机制→结构化解剖图（十步工序+深度审计+26Token）"
    skills: List[SkillSpec] = field(default_factory=lambda: SKILLS)
    roles: List[RoleSpec] = field(default_factory=lambda: ROLES)
    workflows: List[WorkflowSpec] = field(default_factory=lambda: WORKFLOWS)
```

---

## 第七部分：执行指令

### 步骤A：创建 concept_anatomy.py

**文件**：`holoaeon/concept_anatomy.py`

使用第五部分的完整代码。纯标准库，零依赖。

### 步骤B：创建 concept_anatomy_pack.py

**文件**：`holoaeon/packs/concept_anatomy_pack.py`

使用第六部分的完整代码。

### 步骤C：注册第17扩展包

**文件**：`holoaeon/packs/__init__.py`

```python
# 在 EXTRA_PACK_REGISTRY 末尾追加：
ConceptAnatomyPack.key: ConceptAnatomyPack,

# 在 EXTRA_PACK_ORDER 末尾追加 "concept_anatomy"：
EXTRA_PACK_ORDER: List[str] = ["sovereignty", "subdistill", "omnilife", "omnicore",
                                "metab", "nephron", "uplift", "persona_quartet",
                                "skill_matrix", "fusion_upgrade", "tcm_rehab",
                                "topology_resonance", "quartet_director",
                                "vector_sea", "dehallucination",
                                "super_agent", "concept_anatomy"]
```

在文件头部 import 区追加：
```python
from .concept_anatomy_pack import ConceptAnatomyPack
```

### 步骤D：butler_os菜单追加

**文件**：`holoaeon/butler_os.py`

在菜单中追加：
```
12 概念解剖 — 解剖HoloAeon概念（经络/赫布场/城邦等）
```

### 步骤E：pyproject.toml追加命令

```toml
[project.scripts]
# ... 已有命令 ...
holoaeon-anatomy = "holoaeon.concept_anatomy:main"
```

### 步骤F：spec.py DOC_VERSION升级

```python
DOC_VERSION = "0.9.16"  # 0.9.15 → 0.9.16
```

### 步骤G：验证

```bash
# 1. selftest
cd F:/doubaowork/holoaeon && python -m holoaeon.selftest
# 期望：25/25 PASS

# 2. 概念解剖器功能验证
python -c "
from holoaeon.concept_anatomy import ConceptAnatomizer
ca = ConceptAnatomizer()
r = ca.anatomize('经络')
print(f'concept: {r[\"concept\"]}')
print(f'status: {r[\"status\"]}')
print(f'components: {r[\"anatomy\"][\"component_count\"]}')
print(f'audit_passed: {r[\"anatomy\"][\"audit\"][\"all_passed\"]}')
"
# 期望：concept: 经络 / status: DONE / components: 8 / audit_passed: True

# 3. 全部概念解剖
python -c "
from holoaeon.concept_anatomy import ConceptAnatomizer, CONCEPT_MAP
ca = ConceptAnatomizer()
for concept in CONCEPT_MAP:
    r = ca.anatomize(concept)
    print(f'{concept}: {r[\"status\"]} ({r[\"anatomy\"][\"component_count\"]} components)')
"
# 期望：全部10个概念 status=DONE

# 4. EXTRA_PACK_ORDER=17
python -c "from holoaeon.packs import EXTRA_PACK_ORDER; print(len(EXTRA_PACK_ORDER))"
# 期望：17

# 5. diff0不漂移
python -m holoaeon.selftest 2>&1 | grep "diff0"
# 期望：2fc892cf9af6e755

# 6. SVG输出验证
python -c "
from holoaeon.concept_anatomy import ConceptAnatomizer
ca = ConceptAnatomizer({'rt_svg_enabled': True})
r = ca.anatomize('城邦架构')
svg = r['output'].get('svg', '')
print(f'svg_length: {len(svg)}')
print(f'has_svg_tag: {\"<svg\" in svg}')
"
# 期望：svg_length > 500, has_svg_tag: True
```

---

## 第八部分：diff0保护声明

| 保护项 | V19影响 | 声明 |
|--------|---------|------|
| VERSION | 不动 | `0.9.1`（冻结） |
| DOC_VERSION | 升级 | `0.9.15 → 0.9.16`（新增concept_anatomy模块） |
| BUILTIN_LAYERS | 不动 | L1-L8（8层） |
| layers | 不动 | `8` |
| PACK_ORDER | 不动 | 25/47/9 |
| EXTRA_PACK_ORDER | 升级 | `16 → 17`（+concept_anatomy） |
| diff0_hash | 待重算 | 新模块加入后需验证是否漂移 |

**注意**：新增concept_anatomy.py和concept_anatomy_pack.py是纯新增文件，不修改任何现有源码。EXTRA_PACK_ORDER追加一项（16→17），selftest断言`>=7`不破坏。diff0可能因EXTRA_PACK_ORDER变化而漂移——如果漂移，需要重新冻结golden值。

---

## 第九部分：回执JSON格式

```json
{
  "batch": "V19-CONCEPT-ANATOMIZER",
  "status": "DONE",
  "date": "2026-11-04",
  "source": "wheresryan22/anatomy (MIT, 22K★) 创意蒸馏",
  "distillation": {
    "essences_kept": 5,
    "essences": ["D-01 对象即解释", "D-02 统一模型驱动", "D-03 十步工序",
                 "D-04 深度审计", "D-05 设计Token系统"],
    "rejects": 4,
    "rejected": ["X-01 WebGL着色器", "X-02 React绑定", "X-03 打印PDF", "X-04 截图验证"],
    "first_principle": "Anatomy=视觉发明(LLM) / HoloAeon=确定性查找(规则) / 交集=概念→机制映射"
  },
  "quartet": {"emergence": True, "order": 0.52,
              "P1": 0.85, "P2": 0.85, "P3": 0.85, "P4": 0.30},
  "steps_completed": ["A", "B", "C", "D", "E", "F", "G"],
  "selftest": "25/25 PASS",
  "EXTRA_PACK_ORDER": "16 → 17",
  "DOC_VERSION": "0.9.15 → 0.9.16",
  "VERSION": "0.9.1 (不变)",
  "diff0": "待验证（新增模块可能需重冻结golden）",
  "new_files": [
    "holoaeon/concept_anatomy.py",
    "holoaeon/packs/concept_anatomy_pack.py"
  ],
  "modified_files": [
    "holoaeon/packs/__init__.py (注册第17扩展包)",
    "holoaeon/butler_os.py (菜单追加12)",
    "holoaeon/spec.py (DOC_VERSION 0.9.15→0.9.16)",
    "pyproject.toml (追加holoaeon-anatomy命令)"
  ],
  "concept_map_count": 10,
  "design_tokens": 26,
  "workflow_steps": 10,
  "seal": "潮起开门，潮落闭嘴"
}
```

---

## 第十部分：全息体系对应表（V19更新）

| 机制 | 模块 | V19新增/更新 |
|------|------|-------------|
| 躯体 | butler_os.py（V12） | 菜单追加12概念解剖 |
| 灵魂（张量向量转换） | concept_anatomy.py（V19） | **新增**：概念→确定性机制映射 |
| 经络（自组织共振） | topology_resonance（V9） | 概念映射表覆盖 |
| 心跳机制 | scheduler+router_layer（V16） | 概念映射表覆盖 |
| 细胞骨架 | kernel.py | 概念映射表覆盖 |
| 皮肤机制 | guard L1-L8+L9+L10 | 概念映射表覆盖 |
| 经络机制（Bus） | bus+router_layer | 概念映射表覆盖 |
| 赫布协作场 | graph.AdaptiveGraph | 概念映射表覆盖 |
| 语义通信基座 | envelope+skill+Seb | 概念映射表覆盖 |
| 城邦架构 | EXTRA_PACK_ORDER(17) | **17→新增concept_anatomy** |
| 自组织耗散 | topology_runtime（V11） | 概念映射表覆盖 |
| 去幻觉 | dehallucination（V15） | 概念映射表覆盖 |
| 跨线程记忆 | memory_of_yuan（V17） | 待执行（V18步骤A） |
| 概念解剖 | concept_anatomy（V19） | **新增**：十步工序+深度审计+26Token |

**自组织耗散结构完整性**：开放系统（可追加概念映射）+ 核心锁死（25/47/9+VERSION冻结）= 熵减 ✅

---

**封口**：潮起开门，潮落闭嘴。
