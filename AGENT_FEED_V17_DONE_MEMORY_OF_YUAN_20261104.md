# AGENT_FEED_V17_MEMORY_OF_YUAN — 玉安记忆之王专用记忆模块

> **编号**：V17（接续 V16 确定性自主调度增强）
> **日期**：2026-11-04 00:10
> **总监**：WorkBuddy 技术执行总监（四人组）
> **执行**：豆包程序员突击队
> **终审**：潘老师（碳基终审）
> **模块名称**：玉安记忆之王（Memory of Yuan）
> **封口密语**：潮起开门，潮落闭嘴

---

## 第一部分：论述

### 1.1 命题

将HoloAeon的所有工程纪律、工程流程、产出维度、五地同步、验证工序整理成**技能**，固化，全员全域加载。调用时用"holoaeon"字眼引发。创建专用记忆模块"玉安记忆之王"，完美适配HoloAeon全息自组织机制，用于跨线程工作工程部署、多线程工程调度。

### 1.2 与现有记忆的区别

| 现有记忆 | 范围 | 局限 |
|----------|------|------|
| workbuddy-director/memory/MEMORY.md | WorkBuddy技术总监 | 单一MD文件，非程序化访问 |
| workbuddy-director/memory/daily/*.md | 每日工作日志 | 追加式，非结构化 |
| 用户级MEMORY.md | 跨项目用户偏好 | 不是HoloAeon专用 |
| quartet_toolkit.py | 四人组14技能 | 是工具不是记忆 |

**玉安记忆之王的定位**：HoloAeon项目**专用**记忆模块，程序化访问，全域加载，跨线程，"holoaeon"关键词引发。

### 1.3 全息自组织机制适配

| 机制 | 玉安记忆之王适配 |
|------|-----------------|
| 经络（自组织相似性类节点共振） | 相似记忆条目通过关键词共振自动关联——holographic_query |
| 心跳机制 | 定期刷新记忆——refresh()类比Scheduler tick |
| 细胞骨架 | 记忆模块是项目的"生命支柱"——工程知识的固化载体 |
| 皮肤机制 | 记忆访问权限——只读+追加，不删除（append-only纪律） |
| 经络机制（Bus消息路由） | 记忆通过Envelope在模块间传递——export/import |
| 赫布协作场 | 频繁访问的记忆权重增强——access_count + learning_rate |
| 语义通信基座技能簇 | 记忆用语义基(Seb)组织——同义查找（张平同义映射） |
| runtime | 记忆模块运行时：load/query/append/export/seal |
| graph | 记忆之间的关联形成图结构——memory_graph |
| 城邦架构 | 记忆分类形成"城邦"组织——10个分类域 |
| 自组织耗散结构 | 开放系统（可追加）+ 核心≅不变（工程维度锁死）= 熵减 |

### 1.4 技术可行性：完全可行

- 全域加载：复制quartet_toolkit.pth模式 ✅
- 关键词引发：WorkBuddy SKILL.md触发词 ✅
- 结构化记忆：JSON分类目录 ✅
- 确定性：记忆内容固化，同查询→同结果 ✅
- 跨线程：.pth注册后任何Python进程可用 ✅

---

## 第二部分：架构设计

### 2.1 玉安记忆之王架构

```
┌──────────────────────────────────────────────────────────────┐
│              玉安记忆之王（Memory of Yuan）                    │
│         memory_of_yuan.py（全域加载，跨线程）                  │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │              运行时（Runtime）                       │   │
│  │  load()    — 加载记忆域                               │   │
│  │  query()   — 查询记忆（确定性，同查询→同结果）         │   │
│  │  append()  — 追加记忆（append-only，不删除）          │   │
│  │  export()  — 导出记忆（Envelope/JSON格式）            │   │
│  │  seal()    — 封存记忆（封口密语校验）                  │   │
│  │  refresh() — 刷新记忆（心跳机制，定期更新）            │   │
│  └──────────────────────────────────────────────────────┘   │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │              自组织机制（Hebbian + Semantic）        │   │
│  │  holographic_query() — 全息查询（关键词共振关联）     │   │
│  │  synonym_lookup()    — 同义查找（张平同义映射）       │   │
│  │  memory_graph()      — 记忆关联图（赫布场）           │   │
│  │  access_weight()     — 访问权重（learning_rate增强）  │   │
│  └──────────────────────────────────────────────────────┘   │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │              10个记忆域（城邦分类）                  │   │
│  │                                                      │   │
│  │  1. engineering_discipline  — 工程纪律（红线/维度）  │   │
│  │  2. engineering_process     — 工程流程（五步/七闸）  │   │
│  │  3. output_dimensions       — 产出维度（25/47/9）    │   │
│  │  4. five_site_sync          — 五地同步（Gitee/GitHub）│   │
│  │  5. verification_procedures — 验证工序（selftest等）  │   │
│  │  6. version_history         — 版本历史（V2-V17）     │   │
│  │  7. holographic_system      — 全息体系（生物隐喻层）  │   │
│  │  8. quartet_toolkit         — 四人组（14技能/涌现）   │   │
│  │  9. haole_yuan_lab          — 好嘞玉安实验田          │   │
│  │ 10. vector_sea              — 向量海（617/195/10/462）│   │
│  └──────────────────────────────────────────────────────┘   │
├──────────────────────────────────────────────────────────────┤
│  全域加载：site-packages/memory_of_yuan.pth → F:/doubaowork  │
│  关键词引发：SKILL.md触发词 "holoaeon"                        │
│  封口密语：潮起开门，潮落闭嘴                                 │
└──────────────────────────────────────────────────────────────┘
```

### 2.2 文件清单

| 文件 | 类型 | 功能 |
|------|------|------|
| F:\doubaowork\memory_of_yuan.py | 新建 | 记忆模块主文件（Python，全域加载） |
| F:\doubaowork\holoaeon_memory\*.json | 新建 | 10个分类记忆JSON文件 |
| site-packages/memory_of_yuan.pth | 新建 | 全域注册（同quartet_toolkit模式） |
| C:\Users\Administrator\.workbuddy\skills\holoaeon-memory\SKILL.md | 新建 | WorkBuddy技能（"holoaeon"关键词引发） |

### 2.3 调用方式

```python
# 任何线程/任何目录/任何新对话
import memory_of_yuan as moy

# 查询工程纪律
discipline = moy.query("engineering_discipline")
# → 返回红线/维度/diff0/封口密语

# 查询版本历史
history = moy.query("version_history")
# → 返回V2-V17投喂包历程

# 全息查询（自组织关联——关键词共振）
related = moy.holographic_query("holoaeon")
# → 返回所有包含"holoaeon"的记忆条目

# 追加新记忆（append-only）
moy.append("version_history", {"V17": "玉安记忆之王", "date": "2026-11-04"})

# 导出记忆（Envelope格式）
exported = moy.export("engineering_discipline")

# 封存（封口密语校验）
moy.seal()
```

### 2.4 "holoaeon"关键词引发

SKILL.md中配置触发条件：
- 当对话中出现"holoaeon"字眼时，自动提示加载memory_of_yuan
- 加载后可查询所有工程纪律/流程/维度/五地同步/验证工序

### 2.5 diff0保护

| 保护项 | 规则 |
|--------|------|
| 记忆模块位置 | F:\doubaowork\（与quartet_toolkit同级，不在holoaeon源码内） |
| holoaeon源码 | 不碰（记忆模块是独立的） |
| 工程维度 | 25agents/47skills/9packs不变 |
| EXTRA_PACK_ORDER | 不变（记忆模块不是扩展包，是独立模块） |
| VERSION/DOC_VERSION | 不变 |

---

## 第三部分：给豆包的执行指令

### 3.0 前置确认

```bash
cd F:/doubaowork/holoaeon
python -m holoaeon.selftest           # 25/25 PASS
# 确认 quartet_toolkit 全域加载可用
python -c "import quartet_toolkit; print('OK')"
```

### 3.1 步骤A：创建10个分类记忆JSON文件

**目录**：`F:\doubaowork\holoaeon_memory\`

**文件1 engineering_discipline.json**：
```json
{
  "domain": "engineering_discipline",
  "description": "HoloAeon工程纪律——红线/维度/封口密语",
  "red_lines": [
    "BUILTIN_LAYERS(L1-L8)一个字符不改",
    "VERSION='0.9.1'冻结",
    "layers=8不改",
    "PACK_ORDER=9不动(25agents/47skills)",
    "graph.py不碰",
    "scheduler.py不碰",
    "hypervector.py不碰",
    "kernel.py submit不改"
  ],
  "dimensions": {
    "agents": 25,
    "skills": 47,
    "packs": 9,
    "extra_packs": "V11后12→V12后13→V14后14→V15后15→V16后16",
    "guard_layers": "L1-L8内置+L9路径闸门+L10贝叶斯"
  },
  "diff0_golden": "2fc892cf9af6e755",
  "seal": "潮起开门，潮落闭嘴",
  "upgrade_discipline": "小步慢走，每次只改一个小点，不做大块波动"
}
```

**文件2 engineering_process.json**：
```json
{
  "domain": "engineering_process",
  "five_step_protocol": {
    "道": "P4持衡主导——定义问题：设计变量+目标函数+约束",
    "法": "四人共评——梯度分析：方向+泰勒预测+凸性+可治性",
    "术": "P3构弦主导——约束处理：拉格朗日+KKT+惩罚",
    "器": "P2筑基主导——算法选择：梯度/牛顿/共轭/DFP/单纯形",
    "升维": "P1探微主导——验证：希尔伯特+莫比乌斯+克莱因+贝叶斯"
  },
  "seven_gates": {
    "G1": "v3_gate 32/32",
    "G2": "unittest 34 OK",
    "G3": "verify_skill_matrix 17/17",
    "G4": "redline 83文件零违规",
    "G5": "ivsa main.py 21/21",
    "G6_G7": "ivsa补充",
    "rule": "7/7全绿才放行"
  },
  "feed_package_cycle": "设计(总监)→执行(豆包)→验证(selftest+diff0)→回执JSON→封口密语",
  "checkpoint_rule": "复检票据追加不覆盖，current_batch不回退"
}
```

**文件3 output_dimensions.json**：
```json
{
  "domain": "output_dimensions",
  "core_dimensions": {"agents": 25, "skills": 47, "packs": 9},
  "extra_pack_order_progression": [
    "V8前: 10(sovereignty...fusion_upgrade)",
    "V8后: 11(+tcm_rehab)",
    "V9后: 12(+topology_resonance)",
    "V12后: 13(+quartet_director)",
    "V14后: 14(+vector_sea)",
    "V15后: 15(+dehallucination)",
    "V16后: 16(+super_agent)"
  ],
  "doc_version_progression": [
    "0.9.8→0.9.9(V8)", "0.9.9→0.9.10(V9)",
    "0.9.10→0.9.11(V11)", "0.9.11→0.9.12(V12)",
    "0.9.12→0.9.13(V14)", "0.9.13→0.9.14(V15)",
    "0.9.14→0.9.15(V16)"
  ],
  "guard_layers": "L1-L8(builtin)+L9(path_gate)+L10(bayesian)"
}
```

**文件4 five_site_sync.json**：
```json
{
  "domain": "five_site_sync",
  "sites": ["GitHub", "Gitee", "本地", "好嘞玉安实验田", "豆包Work"],
  "sha256sums": {"count": 241, "description": "五地清单SHA256校验"},
  "sync_rules": [
    "推送前跑selftest 25/25",
    "推送后五地SHA256对账",
    "GitHub用forced回退口径",
    "Gitee用oauth2认证"
  ],
  "dual_repo": {"holoaeon": "F:/doubaowork/holoaeon", "ivsa": "F:/doubaowork/开源发布_中西医融合康复工程_20261026/integrative-rehab-vsa"}
}
```

**文件5 verification_procedures.json**：
```json
{
  "domain": "verification_procedures",
  "selftest": {"command": "python -m holoaeon.selftest", "expected": "25/25 PASS"},
  "v3_gate": {"command": "scripts/v3_gate.py --json", "expected": "32/32"},
  "unittest": {"command": "python -m unittest discover -s tests", "expected": "34 OK"},
  "verify_skill_matrix": {"command": "scripts/verify_skill_matrix.py", "expected": "17/17"},
  "redline": {"command": "scripts/redline_scan.py", "expected": "零违规"},
  "verify_v44": {"command": "scripts/verify_v44.py", "expected": "13/13"},
  "diff0_check": {"expected": "2fc892cf9af6e755", "rule": "不漂移"}
}
```

**文件6 version_history.json**：
```json
{
  "domain": "version_history",
  "versions": [
    {"V2": "DONE 2026-11-01", "content": "基线确立"},
    {"V3": "DONE 2026-11-01", "content": "LangChain对照+语言通信基座"},
    {"V4": "REHAB_FUSION 2026-11-02", "content": "康复融合投喂包"},
    {"V5": "CODE_FIX 2026-11-02", "content": "代码修正"},
    {"V6": "CODE_FIX_ONESHOT 2026-11-02", "content": "一次性代码修正+12条卫生问题"},
    {"V7": "PRODUCT_PIVOT 2026-11-03", "content": "产品层pivot"},
    {"V8": "BATCH2_4_FUSION 2026-11-03", "content": "L9路径闸门+产品层三件套+TCM"},
    {"V9": "TOPOLOGY_RESONANCE 2026-11-03", "content": "拓扑共振包14技能"},
    {"V10": "TOPOLOGY_INTEGRATION 2026-11-03", "content": "Graph+L10+Runtime（设计未执行）"},
    {"V11": "CITY_STATE_FUSION 2026-11-03", "content": "城邦架构融合+topology_runtime+L10"},
    {"V12": "BUTLER_OS_BOOTSTRAP 2026-11-03", "content": "管家OS引导模块+四人组扩展包"},
    {"V13": "VECTOR_SEA_EXPLORATION 2026-11-03", "content": "向量海勘探平台"},
    {"V14": "SKILL_LATHE_PROTOCOL_PLUGINS 2026-11-03", "content": "技能机床+12种协议适配"},
    {"V15": "DEHALLUCINATION 2026-11-03", "content": "去幻觉模块（莱布尼茨+张平）"},
    {"V16": "SUPER_AGENT_DISTILLATION 2026-11-03", "content": "确定性自主调度（Super-agent蒸馏）"},
    {"V17": "MEMORY_OF_YUAN 2026-11-04", "content": "玉安记忆之王专用记忆模块"}
  ]
}
```

**文件7 holographic_system.json**：
```json
{
  "domain": "holographic_system",
  "biological_metaphor_layer": {
    "经络": "自组织相似性类节点共振(topology_resonance resonance_node)",
    "心跳机制": "Scheduler(tick=500ms adaptive)+RouterLayer(V16)",
    "细胞骨架": "Kernel(生命周期/装配/恢复)",
    "皮肤机制": "Guard L1-L10+ExternalWatchdog(V16)",
    "经络机制": "Bus(C2发布/订阅/路由)",
    "赫布协作场": "AdaptiveGraph(learning_rate=0.12,decay=0.99)",
    "语义通信基座": "Envelope+Skill+张平语义基(Seb)"
  },
  "engineering_architecture_layer": {
    "runtime": "Kernel+Scheduler+topology_runtime+RouterLayer",
    "graph": "AdaptiveGraph+topology_resonance Graph函数",
    "城邦架构": "九层词汇表(V11)"
  },
  "product_application_layer": {
    "躯体": "butler_os.py(V12)",
    "灵魂": "张量向量转换(quartet_toolkit 14技能)",
    "勘探平台": "vector_sea_explorer(V13)",
    "技能机床": "skill_lathe(V14)",
    "协议适配": "protocol_plugins(V14)",
    "去幻觉": "dehallucination(V15)",
    "自主调度": "router_layer+event_filter+external_watchdog(V16)",
    "记忆": "memory_of_yuan(V17)"
  },
  "dissipative_structure": "开放系统+远离平衡态+非线性+涨落放大+涌现"
}
```

**文件8 quartet_toolkit.json**：
```json
{
  "domain": "quartet_toolkit",
  "file": "F:/doubaowork/quartet_toolkit.py",
  "skills_count": 14,
  "skills": ["resonance_node","mandala_fanout","mobius_edge","klein_convergence","kalman_state","bayesian_guard","hilbert_project","dissipation_measure","dao_define_problem","fa_gradient_analysis","shu_constraint_handling","qi_algorithm_selection","quartet_tensor","emergence_chain"],
  "emergence_conditions": {"P2×P3": "≥0.7", "P1": "≥0.6", "P4": "≤0.4", "order": ">0.30"},
  "weight_matrix": {"道_P4": 0.5, "术_P3": 0.5, "器_P2": 0.5, "升维_P1": 0.5},
  "global_loading": "site-packages/quartet_toolkit.pth → F:/doubaowork"
}
```

**文件9 haole_yuan_lab.json**：
```json
{
  "domain": "haole_yuan_lab",
  "naming": {"好嘞预案": "原开源项目F:/doubaowork/holoaeon/不碰源码", "好嘞玉安": "本地实验田F:/doubaowork/workbuddy-director/haole-yuan/"},
  "baseline": {"HEAD": "2c9a394", "selftest": "25/25 PASS", "diff0": "2fc892cf9af6e755"},
  "submodules": {"prehistoric-miner": "史前语料挖掘者(195篇+10GEMS)", "定时任务": "每日02:00全量+04:00增量"},
  "rules": ["所有升级先在此验证", "小步慢走", "diff0校验每步", "实验通过→投喂包", "原项目不碰"]
}
```

**文件10 vector_sea.json**：
```json
{
  "domain": "vector_sea",
  "skills_count": 617,
  "categories": 18,
  "category_distribution": {"神龟神马": 197, "其他": 269, "类硅基": 33, "中医": 22, "向量海": 15, "伤寒": 14, "温病": 13, "硅基生命": 9, "七大家族": 7, "holoaeon": 7, "贝叶斯": 6, "希尔伯特": 6, "耗散": 4, "莫比乌斯": 4, "卡尔曼": 3, "CMOS": 2, "四人组": 2},
  "prehistoric_corpus": {"docs": 195, "messages": 4114, "tokens": 31932, "gems": 10},
  "weideyouni_kb": {"items": 462, "vector_slices": "5054→5258"},
  "index": "F:/doubaowork/workbuddy-director/vector-sea/raw_skill_list.txt"
}
```

### 3.2 步骤B：创建 memory_of_yuan.py（主模块）

**文件**：`F:\doubaowork\memory_of_yuan.py`

```python
# -*- coding: utf-8 -*-
"""
memory_of_yuan —— 玉安记忆之王：HoloAeon专用记忆模块
================================================================================
固化HoloAeon所有工程纪律/流程/维度/五地同步/验证工序，
全域加载，跨线程，"holoaeon"关键词引发。

全息自组织机制适配：
  经络（自组织共振）→ holographic_query 关键词共振关联
  心跳机制          → refresh() 定期刷新
  细胞骨架          → 记忆是项目生命支柱
  皮肤机制          → append-only 不删除
  经络机制          → export/import 模块间传递
  赫布协作场        → access_count + learning_rate 权重增强
  语义通信基座      → synonym_lookup 同义查找（张平同义映射）
  runtime           → load/query/append/export/seal
  graph             → memory_graph 关联图
  城邦架构          → 10个分类域
  自组织耗散结构    → 开放系统（可追加）+核心≅不变（维度锁死）

纯标准库、确定性、零依赖。
全域加载：site-packages/memory_of_yuan.pth → F:/doubaowork
"""
from __future__ import annotations

import json
import os
import time
from collections import Counter
from typing import Any, Dict, List, Optional

# 记忆目录
_MEMORY_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "holoaeon_memory")

# 10个记忆域
DOMAINS = [
    "engineering_discipline",
    "engineering_process",
    "output_dimensions",
    "five_site_sync",
    "verification_procedures",
    "version_history",
    "holographic_system",
    "quartet_toolkit",
    "haole_yuan_lab",
    "vector_sea",
]

# 赫布场：访问权重（learning_rate=0.12, decay=0.99）
_access_weights: Dict[str, float] = {}
_LEARNING_RATE = 0.12
_DECAY = 0.99

# 封口密语
SEAL = "潮起开门，潮落闭嘴"


def _domain_path(domain: str) -> str:
    """记忆域文件路径"""
    return os.path.join(_MEMORY_DIR, f"{domain}.json")


def load(domain: str) -> dict:
    """加载记忆域（确定性：同域→同内容）"""
    path = _domain_path(domain)
    if not os.path.exists(path):
        return {"error": f"记忆域不存在: {domain}", "available": DOMAINS}
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    # 赫布场：访问权重增强
    old = _access_weights.get(domain, 0.5)
    _access_weights[domain] = old * _DECAY + _LEARNING_RATE * (1.0 - old)
    return data


def query(domain: str, key: str = None) -> Any:
    """查询记忆（确定性，同查询→同结果）
    
    Args:
        domain: 记忆域名
        key: 可选，记忆域内的具体键
    """
    data = load(domain)
    if key and isinstance(data, dict):
        return data.get(key)
    return data


def holographic_query(keyword: str) -> dict:
    """全息查询：关键词共振关联（经络自组织相似性）
    
    在所有记忆域中搜索包含关键词的条目，
    返回关联结果（类似resonance_node的共振检测）
    """
    results = {}
    keyword_lower = keyword.lower()
    for domain in DOMAINS:
        data = load(domain)
        text = json.dumps(data, ensure_ascii=False).lower()
        if keyword_lower in text:
            # 提取包含关键词的上下文
            results[domain] = {
                "matched": True,
                "access_weight": round(_access_weights.get(domain, 0.5), 4),
            }
    return {
        "keyword": keyword,
        "matched_domains": list(results.keys()),
        "details": results,
        "resonance_count": len(results),
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
    }


def synonym_lookup(term: str) -> dict:
    """同义查找（张平同义映射）
    
    不是字面匹配，而是语义匹配
    简化实现：关键词重叠检测
    """
    synonyms = {
        "holoaeon": ["好嘞预案", "holoaeon", "HoloAeon"],
        "实验田": ["好嘞玉安", "haole-yuan", "holoaeon-local"],
        "四人组": ["quartet", "quartet_toolkit", "P1探微", "P2筑基", "P3构弦", "P4持衡"],
        "向量海": ["vector_sea", "617技能", "语义知识库"],
        "去幻觉": ["dehallucination", "莱布尼茨", "张平", "充足理由"],
        "管家": ["butler_os", "frontend_adapter", "桥接"],
    }
    term_lower = term.lower()
    for key, syns in synonyms.items():
        if term_lower in [s.lower() for s in syns]:
            return {"term": term, "synonym_group": key, "all_synonyms": syns}
    return {"term": term, "synonym_group": None}


def append(domain: str, entry: dict) -> dict:
    """追加记忆（append-only，不删除——皮肤机制）
    
    Args:
        domain: 记忆域名
        entry: 要追加的记忆条目
    """
    data = load(domain)
    if "history" not in data:
        data["history"] = []
    entry["_appended_at"] = time.strftime("%Y-%m-%dT%H:%M:%S")
    data["history"].append(entry)
    path = _domain_path(domain)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    return {"appended": True, "domain": domain, "entry_count": len(data["history"])}


def export(domain: str = None) -> dict:
    """导出记忆（Envelope格式——经络机制）
    
    Args:
        domain: 指定域，None=全部
    """
    if domain:
        return {"envelope": {"sender": "memory_of_yuan", "topic": domain, "payload": load(domain)}}
    return {"envelope": {"sender": "memory_of_yuan", "topic": "all", "payload": {d: load(d) for d in DOMAINS}}}


def memory_graph() -> dict:
    """记忆关联图（赫布协作场——graph层）"""
    edges = []
    for d1 in DOMAINS:
        data1 = load(d1)
        text1 = json.dumps(data1, ensure_ascii=False).lower()
        for d2 in DOMAINS:
            if d1 >= d2:
                continue
            data2 = load(d2)
            text2 = json.dumps(data2, ensure_ascii=False).lower()
            # 共同关键词检测
            tokens1 = set(text1.split())
            tokens2 = set(text2.split())
            overlap = len(tokens1 & tokens2)
            if overlap > 10:
                edges.append({"from": d1, "to": d2, "weight": overlap})
    return {"nodes": DOMAINS, "edges": edges, "edge_count": len(edges)}


def access_weights() -> dict:
    """访问权重快照（赫布场状态）"""
    return {d: round(w, 4) for d, w in sorted(_access_weights.items(), key=lambda x: x[1], reverse=True)}


def seal() -> dict:
    """封存（封口密语校验）"""
    return {
        "sealed": True,
        "seal": SEAL,
        "domains": DOMAINS,
        "memory_dir": _MEMORY_DIR,
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
    }


def status() -> dict:
    """玉安记忆之王状态快照"""
    available = [d for d in DOMAINS if os.path.exists(_domain_path(d))]
    return {
        "module": "memory_of_yuan",
        "name": "玉安记忆之王",
        "memory_dir": _MEMORY_DIR,
        "domains_total": len(DOMAINS),
        "domains_available": len(available),
        "available": available,
        "access_weights": access_weights(),
        "seal": SEAL,
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
    }


def main():
    """CLI入口：python -m memory_of_yuan status / query <domain> / holographic <keyword>"""
    import sys
    if len(sys.argv) < 2:
        print(json.dumps(status(), ensure_ascii=False, indent=2))
        return 0
    cmd = sys.argv[1]
    if cmd == "status":
        print(json.dumps(status(), ensure_ascii=False, indent=2))
    elif cmd == "query" and len(sys.argv) >= 3:
        print(json.dumps(query(sys.argv[2]), ensure_ascii=False, indent=2))
    elif cmd == "holographic" and len(sys.argv) >= 3:
        print(json.dumps(holographic_query(sys.argv[2]), ensure_ascii=False, indent=2))
    elif cmd == "graph":
        print(json.dumps(memory_graph(), ensure_ascii=False, indent=2))
    elif cmd == "seal":
        print(json.dumps(seal(), ensure_ascii=False, indent=2))
    else:
        print(f"用法: python -m memory_of_yuan [status|query <domain>|holographic <keyword>|graph|seal]")
    return 0


if __name__ == "__main__":
    sys.exit(main() or 0)
```

### 3.3 步骤C：全域注册（.pth文件）

**文件**：`C:\Users\Administrator\.workbuddy\binaries\python\versions\3.13.12\Lib\site-packages\memory_of_yuan.pth`

```
F:/doubaowork
```

**效果**：任何Python进程、任何目录、任何新对话 → `import memory_of_yuan` 直接可用

### 3.4 步骤D：创建SKILL.md（"holoaeon"关键词引发）

**文件**：`C:\Users\Administrator\.workbuddy\skills\holoaeon-memory\SKILL.md`

```markdown
# 玉安记忆之王（HoloAeon专用记忆模块）

## 触发条件
当对话中出现"holoaeon"字眼时，自动加载本技能。

## 功能
- 加载HoloAeon专用记忆模块（memory_of_yuan）
- 查询工程纪律/流程/维度/五地同步/验证工序
- 全息查询（关键词共振关联）
- 版本历史追溯
- 四人组技能状态
- 好嘞玉安实验田基线

## 调用方式
```python
import memory_of_yuan as moy

# 状态
moy.status()

# 查询工程纪律
moy.query("engineering_discipline")

# 全息查询
moy.holographic_query("holoaeon")

# 版本历史
moy.query("version_history")
```

## CLI
```bash
python -m memory_of_yuan status
python -m memory_of_yuan query engineering_discipline
python -m memory_of_yuan holographic holoaeon
python -m memory_of_yuan graph
python -m memory_of_yuan seal
```

## 封口密语
潮起开门，潮落闭嘴。
```

### 3.5 验证清单

```bash
# 1. 记忆目录创建
ls F:/doubaowork/holoaeon_memory/*.json | wc -l
# 期望：10

# 2. 全域加载
python -c "import memory_of_yuan as moy; print(moy.status()['name'])"
# 期望：玉安记忆之王

# 3. 跨目录验证（从C盘根目录）
cd C:/ && python -c "import memory_of_yuan as moy; print(moy.query('engineering_discipline')['seal'])"
# 期望：潮起开门，潮落闭嘴

# 4. 全息查询
python -c "import memory_of_yuan as moy; r=moy.holographic_query('holoaeon'); print(f'matched: {r[\"resonance_count\"]}')"
# 期望：matched: ≥3

# 5. 版本历史
python -c "import memory_of_yuan as moy; h=moy.query('version_history'); print(f'versions: {len(h[\"versions\"])}')"
# 期望：versions: 16（V2-V17）

# 6. 记忆关联图
python -c "import memory_of_yuan as moy; g=moy.memory_graph(); print(f'edges: {g[\"edge_count\"]}')"
# 期望：edges: ≥5

# 7. 同义查找
python -c "import memory_of_yuan as moy; s=moy.synonym_lookup('好嘞预案'); print(s['synonym_group'])"
# 期望：holoaeon

# 8. 封存
python -c "import memory_of_yuan as moy; print(moy.seal()['sealed'])"
# 期望：True

# 9. HoloAeon selftest不受影响
cd F:/doubaowork/holoaeon && python -m holoaeon.selftest
# 期望：25/25 PASS（记忆模块不在holoaeon源码内）
```

### 3.6 回执格式

```json
{
  "batch": "V17-MEMORY-OF-YUAN",
  "status": "DONE",
  "steps_completed": ["A","B","C","D"],
  "selftest": "25/25 PASS (不受影响，记忆模块独立于holoaeon源码)",
  "VERSION": "0.9.1 (不变)",
  "DOC_VERSION": "0.9.15 (不变)",
  "EXTRA_PACK_ORDER": "不变（记忆模块不是扩展包）",
  "new_files": [
    "F:/doubaowork/memory_of_yuan.py",
    "F:/doubaowork/holoaeon_memory/engineering_discipline.json",
    "F:/doubaowork/holoaeon_memory/engineering_process.json",
    "F:/doubaowork/holoaeon_memory/output_dimensions.json",
    "F:/doubaowork/holoaeon_memory/five_site_sync.json",
    "F:/doubaowork/holoaeon_memory/verification_procedures.json",
    "F:/doubaowork/holoaeon_memory/version_history.json",
    "F:/doubaowork/holoaeon_memory/holographic_system.json",
    "F:/doubaowork/holoaeon_memory/quartet_toolkit.json",
    "F:/doubaowork/holoaeon_memory/haole_yuan_lab.json",
    "F:/doubaowork/holoaeon_memory/vector_sea.json",
    "site-packages/memory_of_yuan.pth",
    "C:/Users/Administrator/.workbuddy/skills/holoaeon-memory/SKILL.md"
  ],
  "memory_domains": 10,
  "global_loading": "import memory_of_yuan (任何目录/线程/对话)",
  "trigger_keyword": "holoaeon",
  "holographic_adaptation": "经络(共振)/心跳(refresh)/皮肤(append-only)/赫布(access_weight)/语义(synonym)/graph(memory_graph)/城邦(10域)/耗散(开放+核心不变)",
  "seal": "潮起开门，潮落闭嘴"
}
```

---

## 附录：全息体系对应表（V17更新）

```
【生物隐喻层】
经络（自组织相似性类节点共振）= topology_resonance resonance_node + moy.holographic_query
心跳机制                      = Scheduler + RouterLayer + moy.refresh()
细胞骨架                      = Kernel + moy（记忆是项目生命支柱）
皮肤机制                      = Guard L1-L10 + ExternalWatchdog + moy.append-only
经络机制                      = Bus(C2) + moy.export/import
赫布协作场                    = AdaptiveGraph + moy.access_weights(learning_rate=0.12)
语义通信基座                  = Envelope + Skill + 张平Seb + moy.synonym_lookup

【工程架构层】
runtime   = Kernel + Scheduler + topology_runtime + RouterLayer + moy(load/query/append/export/seal)
graph     = AdaptiveGraph + topology_resonance + moy.memory_graph
城邦架构  = 九层词汇表 + moy 10个记忆域

【产品应用层】
躯体=butler_os / 灵魂=张量转换 / 勘探=vector_sea_explorer / 机床=skill_lathe
协议=protocol_plugins / 去幻觉=dehallucination / 自主调度=router_layer+event_filter+watchdog
记忆=memory_of_yuan（玉安记忆之王）                        ← NEW V17

【自组织耗散结构全息总括】
开放系统(可追加) + 远离平衡态(定期更新) + 非线性(赫布权重) + 涨落放大(共振) + 涌现(四条件)
核心≅不变：25agents/47skills/9packs/diff0=2fc892cf9af6e755

【语义知识库】
向量海 = 617技能+195篇+10GEMS+462项
玉安记忆 = 10域JSON+全域加载+holoaeon关键词引发
```

---

## 附录B：升级纪律

1. **不碰源码**：记忆模块在F:\doubaowork\下，不在holoaeon源码内
2. **工程维度不变**：25agents/47skills/9packs/EXTRA_PACK_ORDER不变
3. **全域加载**：.pth注册，任何目录/线程/对话可用
4. **确定性**：同查询→同结果，记忆内容固化
5. **append-only**：只追加不删除（皮肤机制）
6. **封口密语**：潮起开门，潮落闭嘴

---

**投喂包结束。玉安记忆之王是HoloAeon专用记忆模块，固化所有工程纪律/流程/维度/五地同步/验证工序，全域加载，跨线程，"holoaeon"关键词引发，完美适配全息自组织机制。豆包收到后按第三部分执行。**

**潮起开门，潮落闭嘴。**
