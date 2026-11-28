# AGENT_FEED_V14_SKILL_LATHE_PROTOCOL_PLUGINS — 技能机床与插件化协议适配平台

> **编号**：V14（整合V13勘探平台+机床加工+插件化协议适配）
> **日期**：2026-11-03 23:05
> **总监**：WorkBuddy 技术执行总监（四人组）
> **执行**：豆包程序员突击队
> **终审**：潘老师（碳基终审）
> **封口密语**：潮起开门，潮落闭嘴

---

## 第一部分：论述

### 1.1 命题

V13 把向量海变成了"石油矿藏"，建了勘探平台打捞张量向量耦合体（TVCB）。但 TVCB 只是"原油"，还不是"成品油"。用户需要的是**具体落地的实用性转化**——把打捞上来的智慧转化为可直接执行的技能，并适配所有主流平台的协议。

### 1.2 缺失的两个关键环节

| 环节 | 比喻 | 当前状态 |
|------|------|----------|
| **技能机床** | 炼油厂（原油→成品油） | ❌ 缺失 |
| **插件化协议适配** | 输油管道（成品油→各加油站） | ❌ 缺失 |

### 1.3 技能机床（Skill Lathe）定义

**技能机床** = 把 TVCB（张量向量耦合体）加工成可注册的 SkillSpec 的机械装置。

```
TVCB（原油）                         SkillSpec（成品油）
┌─────────────┐    机床加工    ┌──────────────────┐
│ semantic_vec │ ──────────→   │ name: "salvaged_xxx"│
│ topic        │               │ fn: <callable>     │
│ keywords     │               │ description: "..."  │
│ idea_pattern │               │ tags: [...]         │
│ reusable_pts │               │ inputs: {...}       │
│ linked_skills│               │ permissions: 0      │
│ energy_grade │               └──────────────────┐
└─────────────┘                         │
                                        ↓
                                kernel.register_skill(skill) → 可执行！
```

### 1.4 插件化协议适配

**遍历穷举所有平台型适配协议**，让 HoloAeon 的技能可以被任意平台调用：

| 协议 | 类型 | 说明 |
|------|------|------|
| OpenAI Function Calling | 闭源 | GPT系列工具调用格式 |
| Anthropic Tool Use | 闭源 | Claude工具调用格式 |
| Google Gemini Function Call | 闭源 | Gemini工具调用格式 |
| MCP (Model Context Protocol) | 开放 | Anthropic提出的标准工具协议 |
| A2A (Agent-to-Agent) | 开放 | 智能体间通信协议 |
| ACP (Agent Communication Protocol) | 开放 | 跨框架互操作标准 |
| LangChain Tool | 开源 | LangChain工具格式 |
| Llama Index Tool | 开源 | LlamaIndex工具格式 |
| AutoGen Tool | 开源 | 微软AutoGen工具格式 |
| CrewAI Tool | 开源 | CrewAI工具格式 |
| Bedrock Converse | 闭源 | AWS Bedrock协议 |
| HoloAeon Envelope | 内部 | 原生信封格式 |

### 1.5 与V13的关系

```
V13勘探平台（打捞TVCB） → V14技能机床（加工成SkillSpec） → V14协议适配（适配所有平台）

勘探 → 机床 → 管道 → 用户落地
```

**V13产出**（打捞的TVCB）是V14机床的**输入**。V14在V13基础上增加：
1. 技能机床模块（TVCB→SkillSpec转换器）
2. 插件化协议适配器（遍历穷举12+种协议）
3. 向量海扩展包升级（5→8技能，增加机床和适配器技能）

---

## 第二部分：架构设计

### 2.1 完整平台架构

```
┌────────────────────────────────────────────────────────────────┐
│                 向量海能源勘探+加工+分发平台                      │
│                                                                │
│  ┌────────┐  ┌────────┐  ┌────────┐  ┌────────┐  ┌──────┐│
│  │1.输入   │→│2.OCR   │→│3.取样   │→│4.搜索   │→│5.精炼 ││
│  │接收端   │  │识别端   │  │快照端   │  │打捞端   │  │耦合体 ││
│  │PDF/图片  │  │mineru  │  │TF-IDF  │  │余弦搜索 │  │TVCB  ││
│  │文字/表格 │  │/直通   │  │向量化   │  │617+195+10│ │       ││
│  └────────┘  └────────┘  └────────┘  └────────┘  └───┬──┘│
│                                                             │   │
│  ┌──────────────────────────────────────────────────────┐   │   │
│  │              6. 技能机床（Skill Lathe）             │←──┘   │
│  │  TVCB → SkillSpec 转换器                               │       │
│  │  ├─ skill_lathe：从TVCB提取技能定义                      │       │
│  │  ├─ plugin_adapter：插件化协议适配                      │       │
│  │  ├─ protocol_export：遍历穷举导出各平台格式               │       │
│  │  ├─ skill_workbench：技能工作台（浏览/编辑/注册）        │  新增  │
│  │  └─ skill_catalog：技能目录（分类/搜索/版本）           │       │
│  └────────────────────────┬───────────────────────────────┘       │
│                           │                                           │
│  ┌────────────────────────┘                                           │
│  │                                                                      │
│  │  ┌──────────────────────────────────────────┐                      │
│  │  │     插件化协议适配器（遍历穷举）          │                      │
│  │  │  OpenAI │ Anthropic │ Gemini │ MCP │ A2A │                      │
│  │  │  ACP │ LangChain │ LlamaIndex │ AutoGen │                      │
│  │  │  CrewAI │ Bedrock │ Envelope          │                      │
│  │  └──────────────────────────────────────────┘                      │
│  │                              │                                      │
│  ↓                              ↓                                      │
│  ┌────────────┐  ┌────────────────────────────────────────────────┐│
│  │ harvest/    │  │ 输出到任意平台                                    ││
│  │ TVCB封存    │  │ WorkBuddy / 豆包Work / 千问 / 元宝 / 任意LangChain │
│  └────────────┘  └────────────────────────────────────────────────┘│
└────────────────────────────────────────────────────────────────────┘
```

### 2.2 新增文件清单

| 文件 | 类型 | 功能 |
|------|------|------|
| holoaeon/packs/vector_sea_pack.py | 新建 | 向量海扩展包（V13基础+V14机床，8技能/4角色/2工作流） |
| holoaeon/skill_lathe.py | 新建 | 技能机床模块（TVCB→SkillSpec转换器） |
| holoaeon/protocol_plugins.py | 新建 | 插件化协议适配器（12+种平台协议） |
| holoaeon/vector_sea_explorer.py | 新建 | 勘探平台主模块（V13设计+V14增强） |
| holoaeon/packs/__init__.py | 修改 | 注册第14扩展包 |
| holoaeon/spec.py | 修改 | DOC_VERSION 0.9.12→0.9.13 |
| holoaeon/butler_os.py | 修改 | 菜单追加床机床和协议适配选项 |

### 2.3 技能机床设计

```python
# holoaeon/skill_lathe.py — 技能机床
#
# 输入：TVCB（张量向量耦合体）
# 输出：SkillSpec（可注册技能）
# 功能：把打捞的智慧加工成可执行技能

class SkillLathe:
    """技能机床：TVCB → SkillSpec 转换器
    
    比喻：原油→成品油的炼油厂
    原油 = TVCB（从向量海打捞的张量向量耦合体）
    催化剂 = quartet_toolkit 张量转换
    成品油 = SkillSpec（HoloAeon可注册技能）
"""

def turn_skill(self, tvcb: dict) -> SkillSpec:
    """把TVCB加工成SkillSpec
    
    1. 从TVCB提取名称（TVCB-ID → skill名）
    2. 从TVCB提取描述（topic+keywords）
    3. 从TVCB生成可执行函数（idea_pattern→callable）
    4. 分配标签（topic+energy_grade）
    5. 分配权限（默认0）
    """
```

### 2.4 插件化协议适配器设计

```python
# holoaeon/protocol_plugins.py — 插件化协议适配器
#
# 遍历穷举所有平台型适配协议
# 让HoloAeon技能可以被任意平台调用

PROTOCOL_REGISTRY = {
    "openai_function": {
        "name": "OpenAI Function Calling",
        "format": {"type": "function", "function": {"name": "...", "parameters": {...}}},
        "direction": "outbound"
    },
    "anthropic_tool": {
        "name": "Anthropic Tool Use",
        "format": {"name": "...", "input_schema": {...}},
        "direction": "outbound"
    },
    "gemini_function": {
        "name": "Google Gemini Function Call",
        "format": {"name": "...", "parameters": {...}},
        "direction": "outbound"
    },
    "mcp": {
        "name": "Model Context Protocol",
        "format": {"tool": {"name": "...", "description": "...", "inputSchema": {...}}},
        "direction": "bidirectional"
    },
    "a2a": {
        "name": "Agent-to-Agent Protocol",
        "format": {"from": "...", "to": "...", "task": "...", "args": {...}},
        "direction": "bidirectional"
    },
    "acp": {
        "name": "Agent Communication Protocol",
        "format": {"sender": "...", "recipient": "...", "message": {...}},
        "direction": "bidirectional"
    },
    "langchain_tool": {
        "name": "LangChain Tool",
        "callable": True
    },
    "llamaindex_tool": {"name": "LlamaIndex Tool"},
    "autogen_tool": {"name": "AutoGen Tool"},
    "crewai_tool": {"name": "CrewAI Tool"},
    "bedrock_converse": {"name": "AWS Bedrock Converse"},
    "envelope": {"name": "HoloAeon Envelope (native)"},
}
```

### 2.5 向量海扩展包升级（V13→V14）

V13设计了5技能，V14升级到8技能：

| 编号 | 技能名 | 来源 | 功能 |
|------|--------|------|------|
| 1 | ocr_snapshot | V13 | OCR取样快照 |
| 2 | vector_match | V13 | 向量海余弦搜索 |
| 3 | tensor_coupling | V13 | 张量向量耦合体精炼 |
| 4 | wisdom_salvage | V13 | 智慧打捞封存 |
| 5 | multi_modal_scan | V13 | 多模态遍历穷举 |
| 6 | **skill_lathe** | V14新增 | TVCB→SkillSpec机床加工 |
| 7 | **protocol_export** | V14新增 | 遍历穷举导出各平台格式 |
| 8 | **skill_workbench** | V2.4新增 | 技能工作台（浏览/编辑/注册） |

---

## 第三部分：给豆包的执行指令

### 3.0 前置确认

```bash
cd F:/doubaowork/holoaeon
python -m holoaeon.selftest           # 25/25 PASS
grep '^VERSION' holoaeon/spec.py      # "0.9.1"
grep '^DOC_VERSION' holoaeon/spec.py  # "0.9.12"（V12执行后）
```

### 3.1 步骤A：新建 skill_lathe.py（技能机床）

**文件**：`holoaeon/skill_lathe.py`

```python
# -*- coding: utf-8 -*-
"""
skill_lathe —— 技能机床：TVCB → SkillSpec 转换器
================================================================================
把向量海打捞上来的张量向量耦合体（TVCB）加工成可注册的 HoloAeon 技能。

比喻：原油→成品油的炼油厂
  原油 = TVCB（从向量海打捞）
  催化剂 = quartet_toolkit 张量转换
  糟粕 = 重复/低能量级条目过滤
  成品油 = SkillSpec（kernel.register_skill 可注册）

纯标准库、确定性、离线。
"""
from __future__ import annotations

import hashlib
import json
import re
from typing import Any, Callable, Dict, List, Optional


class SkillLathe:
    """技能机床：把 TVCB 加工成 SkillSpec。"""

    # 能量分级阈值
    GRADE_A_THRESHOLD = 0.7
    GRADE_B_THRESHOLD = 0.4

    def turn_skill(self, tvcb: dict) -> Optional[dict]:
        """把一个 TVCB 加工成一个技能定义（SkillSpec 字典格式）。

        Args:
            tvcb: 张量向量耦合体（来自勘探平台）

        Returns:
            SkillSpec 字典，或 None（能量级C丢弃）
        """
        grade = tvcb.get("energy_grade", "C")
        if grade == "C":
            return None  # 低品位丢弃

        tvcb_id = tvcb.get("tvcb_id", "UNKNOWN")
        keywords = tvcb.get("keywords", [])
        topic = tvcb.get("topic", {})
        topic_name = topic.get("primary", "general") if isinstance(topic, dict) else str(topic)

        # 1. 生成技能名（salvaged_ + 主题 + hash前4位）
        hash4 = tvcb_id.split("-")[-1][:4].lower() if "-" in tvcb_id else "xxxx"
        skill_name = f"salvaged_{topic_name}_{hash4}"

        # 2. 生成描述
        top_kw = keywords[:3] if keywords else []
        description = f"从向量海打捞的智慧（主题:{topic_name}，关键词:{','.join(top_kw)}）"

        3. 生成可执行函数（基于idea_pattern生成确定性callable）
        idea_pattern = tvcb.get("idea_pattern", "")
        reusable = tvcb.get("reusable_points", [])

        def salvaged_fn(**kwargs) -> dict:
            """打捞智慧的执行函数"""
            return {
                "source": tvcb_id,
                "topic": topic_name,
                "keywords": keywords[:10],
                "idea_pattern": idea_pattern,
                "reusable_points": reusable,
                "executed": True,
            }

4. 组装SkillSpec
        spec = {
            "name": skill_name,
            "fn": salvaged_fn,
            "description": description,
            "tags": [topic_name, f"grade_{grade}", "salvaged"],
            "inputs": {"query": "str"},
            "permissions": 0,
        }
        return spec

    def batch_turn(self, tvcb_list: list) -> list:
        """批量加工：多个TVCB→多个SkillSpec"""
        skills = []
        for tvcb in tvcb_list:
            spec = self.turn_skill(tvcb)
            if spec:
                spec["fn"] = None  # JSON序列化时清空callable
                skills.append(spec)
        return skills
```

**约束**：纯标准库，全新文件，不碰任何已有文件

### 3.2 步骤B：新建 protocol_plugins.py（插件化协议适配器）

**文件**：`holoaeon/protocol_plugins.py`

```python
# -*- coding: utf-8 -*-
"""
protocol_plugins —— 插件化协议适配器
================================================================================
遍历穷举所有平台型适配协议，让 HoloAeon 技能可被任意平台调用。

支持协议（12+）：
  OpenAI Function Calling / Anthropic Tool Use / Google Gemini Function Call
  MCP / A2A / ACP / LangChain Tool / LlamaIndex Tool / AutoGen Tool
  CrewAI Tool / Bedrock Converse / HoloAeon Envelope (native)

设计：每个协议是一个 PluginSpec，核心实现 fn_export(skill_spec) → protocol_json
纯标准库，零依赖。
"""
from __future__ import annotations

import json
from typing import Any, Dict, List


# 协议注册表
PROTOCOL_REGISTRY: Dict[str, dict] = {
    "openai_function": {
        "name": "OpenAI Function Calling",
        "format": {"type": "function", "function": {"name": "...", "description": "...", "parameters": {"type": "object", "properties": {...}}}},
        "direction": "outbound",
    },
    "anthropic_tool": {
        "name": "Anthropic Tool Use",
        "format": {"name": "...", "description": "...", "input_schema": {"type": "object", "properties": {...}}},
        "direction": "outbound",
    },
    "gemini_function": {
        "name": "Google Gemini Function Call",
        "format": {"name": "...", "description": "...", "parameters": {"type": "object", "properties": {...}}},
        "-direction": "outbound",
    },
    "mcp": {
        "name": "Model Context Protocol",
        "format": {"tool": {"name": "...", "description": "...", "inputSchema": {"type":object", "properties": {...}}}},
        "direction": "bidirectional",
    },
    "a2a": {
        "name": "Agent-to-Agent Protocol",
        "format": {"from": "...", "to": "...", "task)": "...", "args": {...}},
        "direction": "bidirectional",
    },
    "acp": {
        "name": "Agent Communication Protocol",
        "format": {"sender": "...", "recipient": "...", "message": {...}},
        "direction": "bidirectional",
    },
    "langchain_tool": {"name": "LangChain Tool", "format": {"name": "...", "func": "..."}},
    "llamaindex_tool": {"name": "LlamaIndexTool", "format": {"name": "...", "fn": "..."}},
    "autogen_tool": {"name": "AutoGen Tool", "format": {"name": "...", "func": "..."}},
    "crewai_tool": {"name": "CrewAI Tool", "format": {"name": "...", "func": "..."}},
    "bedrock_converse": {"name": "AWS Bedrock Converse", "format": {"tool": {"name": "...", "inputSchema": {...}}}},
    "envelope": {"name": "HoloAeon Envelope (native)", "format": {"sender": "...", "topic": "...", "recipient": "...", "payload": {...}}},
}


def export_skill_to_protocol(skill_spec: dict, protocol: str) -> dict:
    """把一个 SkillSpec 导出为指定协议的JSON格式"""
    if protocol not in PROTOCOL_REGISTRY:
        raise ValueError(f"未知协议: {protocol}，可选: {list(PROTOCOL_REGISTRY.keys())}")
    
    name = skill_spec.get("name", "unknown")
    desc = skill_spec.get("description", "")
    inputs = skill_spec.get("inputs", {})
    
    # 构建properties
    props = {}
    for k, v in inputs.items():
        props[k] = {"type": "string", "description": v}
    
    if protocol == "openai_function":
        return {
            "type": "function",
            "function": {
                "name": name,
                "description": desc,
                "parameters": {"type": "object", "properties": props},
            },
        }
    elif protocol == "anthropic_tool":
        return {
            "name": name,
            "description": desc,
            "input_schema": {"type": "object", "properties": props},
        }
    elif protocol == "gemini_function":
        return {
            "name": name,
            "description": desc,
            "parameters": {"type": "object", "properties": props},
        }
    elif protocol == "mcp":
        return {
            "tool": {
                "name": name,
                "description": desc,
                "inputSchema": {"type": "object", "properties":4props},
            }
        }
    elif protocol == "a2a":
        return {
            "from": "holoaeon",
            "to": "*",
            "task": desc,
            "args": inputs,
        }
    elif protocol == "acp":
        return {
            "sender": "holoaeon",
            "recipient": "*",
            "message": {"task": desc, "inputs": inputs},
        }
    elif protocol == "envelope":
        return {
            "sender": "holoaeon",
            "topic": name,
            "recipient": "*",
            "payload": {"description": desc, "inputs": inputs},
        }
    else:
        # langchain/llamaindex/autogen/crewai/bedrock 通用格式
        return {
            "name": name,
            "description": desc,
            "func": "callable",
            "inputs": inputs,
        }


def export_all_protocols(skill_spec: dict) -8 dict:
    """遍历穷举：把一个 SkillSpec 导出为所有协议格式
    
    Returns:
        {protocol_name: protocol_json, ...}
    """
    return {
        proto: export_skill_to_protocol(skill_spec, proto)
        for proto in PROTOCOL_REGISTRY
    }


def list_protocols() -> List[str]:
    """列出所有支持协议"""
    return list(PROTOCOL_REGISTRY.keys())
```

**约束**：纯标准库，全新文件

### 3.3 步骤C：新建 vector_sea_pack.py（扩展包升级到8技能）

**文件**：`holoaeon/packs/vector_sea_pack.py`

**要求**：
- 继承 DomainPack
- 8技能 / 4角色 / 2工作流
- key = "vector_sea"

```python
# 8技能：
# 1-5 来自V13（ocr_snapshot/vector_match/tensor_coupling/wisdom_salvage/multi_modal_scan）
# 6  skill_lathe           — TVCB→SkillSpec机床加工
# 7  protocol_export       — 遍历穷举导出各平台格式
# 8  skill_workbench       — 技能工作台（浏览/编辑/注册）

# 4角色：
# explorer  — 勘探师（取样+搜索）
# driller   — 钻井工（打捞+精炼）
# lathe_operator — 机床操作工（加工+注册）
# protocol_engineer — 协议工程师（适配+导出）

# 2工作流：
# explore_drill_refine  — 勘探→钻井→精炼→输出→封存
# lathe_export_deploy    — 加工→适配→导出→部署
```

### 3.4 步骤D：新建 vector_sea_explorer.py（勘探平台增强）

**文件**：`holoaeon/vector_sea_explorer.py`

**V13设计 + V14增强**：
- 七阶段流水线（V13）：input→ocr→snapshot→search→refine→output→salvage
- V14增加：第8阶段 lathe（机床加工）+ 第9阶段 protocol_export（协议导出）

```python
def explore_and_manufacture(input_path: str, target_protocols: list = None) -> dict:
    """勘探+加工+导出全流程
    
    1-7: V13勘探流水线（input→ocr→snapshot→search→refine→output→salvage）
    8:   skill_lathe（TVCB→SkillSpec机床加工）
    9:   protocol_export（遍历穷举导出所有协议格式）
    """
    # 1-7: 勘探
    tvcb = explore(input_path)
    
    # 8: 机床加工
    lathe = SkillLathe()
    skill_spec = lathe.turn_skill(tvcb)
    
    # 9: 协议导出
    if target_protocols is None:
        target_protocols = list_protocols()  # 遍历穷举
    exports = {proto: export_skill_to_protocol(skill_spec, proto) for proto in target_protocols}
    
    return {
        "tvcb": tvcb,
        "skill_spec": {k: v for k, v in9skill_spec.items() if k != "fn"},
        "protocol_exports": exports,
        "salvaged_at": "2026-11-03T23:0500",
    }
```

### 3.5 步骤E：注册第14扩展包

**文件**：`holoaeon/packs/__init__.py`

```python
from .vector_sea_pack import VectorSeaPack

# EXTRA_PACK_REGISTRY 追加：
VectorSeaPack.key: VectorSeaPack,

# EXTRA_PACK_ORDER 追加 "vector_sea"：13→14
```

### 3.6 步骤F：菜单+5命令+文档升级

**butler_os.py** 追加菜单项 8/9：
```
[8] 向量海勘探（PDF/文档→打捞TVCB）
[9] 技能机床（TVCB→可执行技能+协议导出）
```

**pyproject.toml** 追加：
```toml
holoaeon-explore = "holoaeon.vector_sea_explorer:main"
holoaeon-lathe = "holoaeon.skill_lathe:main"
```

**spec.py** DOC_VERSION 0.9.12→0.9.13

### 3.7 验证清单

```bash
cd F:/doubaowork/holoaeon

# 1. selftest
python -m holoaeon.selftest
# 期望：25/25 PASS

# 2. VERSION 冻结
grep '^VERSION' holoaeon/spec.py
# 期望：VERSION = "0.9.1"

# 3. DOC_VERSION
grep '^DOC_VERSION' holoaeon/spec.py
# 期望：DOC_VERSION = "0.9.13"

# 4. EXTRA_PACK_ORDER
python -c "from holoaeon.packs import EXTRA_PACK_ORDER; print(len(EXTRA_PACK_ORDER))"
# 期望：14

# 5. 技能机床
python -c "from holoaeon.skill_lathe import SkillLathe; l=SkillLathe(); print('Lathe OK')"

# 6. 协议插件
python -c "
from holoaeon.protocol_plugins import list_protocols, export_all_protocols
protos = list_protocols()
print(f'协议数: {len(protos)}')
print(f'协议: {protos}')
"
# 期望：协议数: 12

# 7. 机床+导出端到端
python -c "
from holoaeon.skill_lathe import SkillLathe
from holoaeon.protocol_plugins import export_all_protocols
lathe = SkillLathe()
tvcb = {'tvcb_id': 'TVCB-TEST0001', 'keywords': ['AI','agent'], 'topic': {'primary':'test'}, 'idea_pattern': 'test pattern', 'reusable_points': ['point1'], 'energy_grade': 'A'}
spec = lathe.turn_skill(tvcb)
exports = export_all_protocols(spec)
print(f'skill: {spec[\"name\"]}')
print(f'导出协议数: {len(exports)}')
"
# 期望：skill: salvaged_test_XXXX, 导出协议数: 12

# 8. 向量海扩展包
python -c "
from holoaeon.packs import get_extra_pack
p = get_extra_pack('vector_sea')
print(f'skills={len(p.SKILLS)} roles={len(p.ROLES)} workflows={len(p.WORKFLOWS)}')
"
# 期望：skills=8 roles=4 workflows=2
```

### 3.8 回执格式

```json
{
  "batch": "V14-SKILL-LATHE-PROTOCOL-PLUGINS",
  "status": "DONE",
  "steps_completed": ["A","B","C","D","E","F"],
  "selftest": "25/25 PASS",
  "VERSION": "0.9.1",
  "DOC_VERSION": "0.9.13",
  "EXTRA_PACK_ORDER": 14,
  "new_files": [
    "holoaeon/skill_lathe.py",
    "holoaeon/protocol_plugins.py",
    "holoaeon/packs/vector_sea_pack.py",
    "holoaeon/vector_sea_explorer.py"
  ],
  "modified_files": ["holoaeon/packs/__init__.py","holoaeon/spec.py","holoaeon/butler_os.py","pyproject.toml"],
  "vector_sea_skills": 8,
  "vector_sea_roles": 4,
  "lathe_class": "SkillLathe",
  "protocol_count": 12,
  "protocols": ["openai_function","anthropic_tool","gemini_function","mcp","a2a","acp","langchain_tool","llamaindex_tool","autogen_tool","crewai_tool","bedrock_converse","envelope"],
  "seal": "潮起开门，潮落闭嘴"
}
```

---

## 附录：全息体系完整对应表

```
躯体      = butler_os.py（V12 管家OS引导模块）
灵魂      = 张量向量转换（quartet_toolkit 14技能）
经络      = 自组织相似性共振（topology_resonance_pack）
心跳      = Scheduler（tick=500ms adaptive）
细胞骨架  = Kernel（生命周期/装配/恢复）
皮肤      = Guard L1-L10（守卫/策略边界）
赫布场    = AdaptiveGraph（协作图）
语义通信  = Envelope + Skill manifest
城邦架构  = 九层词汇表（V11）
勘探平台  = vector_sea_explorer.py（V13 勘探打捞）
技能机床  = skill_lathe.py（V14 机床加工）          ← NEW
协议适配  = protocol_plugins.py（V14 遍历穷举）      ← NEW
向量海    = 617技能+195篇+10GEMS+462项（石油矿藏）

用户落地路径：
  PDF → mineru OCR → TF-IDF快照 → 向量海余弦搜索 → TVCB精炼
  → 技能机床加工 → SkillSpec → 协议适配导出(12+种) → 部署到任意平台
```

---

## 附录B：升级纪律

1. **小步慢走**：A→验证→B→验证→C→验证→D→验证→E→验证→F
2. **每步验证**：selftest 25/25 PASS + diff0 不漂
3. **不碰红线**：BUILTIN_LAYERS / VERSION / layers=8 / PACK_ORDER / graph.py / scheduler.py / hypervector.py / kernel.py submit
4. **工程维度不变**：25agents / 47skills / 9packs
5. **封口密语**：潮起开门，潮落闭嘴

---

**投喂包结束。本投喂包整合V13（勘探打捞）+V14（机床加工+协议适配），是完整的"向量海能源勘探+加工+分发平台"。豆包收到后按第三部分执行。**

**潮起开门，潮落闭嘴。**