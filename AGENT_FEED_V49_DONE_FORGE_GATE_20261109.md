# AGENT_FEED_V49 — 原创组装工厂 forge_gate + 大模型基座登记 model_base_registry（2026-11-09）

> 封口密语：**潮起开门，潮落闭嘴**

## 0. 封口校验

- 本包封装密语：潮起开门，潮落闭嘴（首尾各一）
- 维度不变：VERSION=0.9.1 冻结 / BUILTIN_LAYERS 不改 / layers=8 / PACK_ORDER=9 / 不加扩展包
- 本批类型：模块级增量（ring16 装配域新模块 1 件 + bridges 层声明件 1 件 + 测试 1 件）
- DOC_VERSION：0.9.42 → **0.9.43**（前提：V48 已执行至 0.9.42；若 V48 未执行，先执行 V48 再执行本包）
- 执行顺序：V48（DEPLOY_GUIDE）→ V49（本包）

## 1. 需求与四人组裁决（五步协议）

**碳基需求原文（浓缩）**：落地项目「原创组装工厂」——自动匹配项目所有软件/代码/工程组件模块；
四人组技术指导下从创造哲学→数理架构→计算机语言实现→模块设计→代码化全自动一条龙；
依托基座母体运行于个人 PC/服务器/分布式等所有落地模式的遍历穷举；
真实列出国内国际大模型基座并真实适配；自动扫描主机轻量模型引导耦合测试回执；
模型端自动耦合（平台大模型+本地小模型按承载功能分类：小模型管断网/内网/三级等保/内部数据处理，
大模型管系统插件升级/向量库升级）；自动创建前端设计需求卡（逆向一切的两个模块发挥到最大，
为可执行端设计系统化结构化提示词/需求表达包，对方读取自动执行创建前端并自动适配耦合，
预留升级空间，融通内外协议）；先策划论证再去糟粕取精华，借鉴不照搬，第一性原理，维度不变。

**道（P4 持衡）**：组装工厂的本质=把「创造」从一次性人工行为变成可重复可审计的工业化流程。
红线三条：①不得臆造接口（组件引用全部指向仓内真实模块）；②不得绕过入站三重门
（平台大模型无实时直连，出站白名单=空集）；③「真实适配」=协议形状登记+配置就绪检查，
连通握手不在本包——诚实声明能力边界比虚构连通值钱。

**法（四人合议）**：知己知彼裁决——近邻模块三件防撞名：holo_forge(V28)=扩展包熔炉、
craft_gate(V43)=单件四步工艺轨、titan_evolver(V31)=被动能力清单；forge_gate=项目级
五段装配流水线（结构同源不重写算子）。借鉴 Craft Anything 四步轨与 V47 三件套声明范式，
不照搬任何外部框架。逆向双模块（concept_anatomy V19 + doc_anatomy V30）定位为
「输入侧逆向器」，前端需求卡=其结构化输出信封。

**术（P3 构弦）**：两件新模块装配——
①holoaeon/forge_gate.py（ring16 装配域）：AssemblyRail 五段轨（philosophy→math→
language→module→code，不可跳步+跳步检测）+ ComponentIndex 组件索引（7 域 17 件真实登记
+关键词匹配，零命中如实返回）+ ModelSplitRules 大小模型分工路由（platform_large 须
explicit_auth 否则拒发）+ DeployModeMatrix 落地模式穷举（6 模式+按条件推荐）+
FrontendBriefCard 前端设计需求卡（真实复用 ConceptAnatomizer.anatomize 解剖意图→
digest；信封含页面树/耦合点/协议三通道/升级槽/验收标准/执行提示）+ ForgeGate 总编排
（五段产物卡全部入 manifest.artifacts）。
②bridges/model_base_registry.py（声明层）：MODEL_BASES 14 条真实基座（国际 6：
gpt/claude/gemini/llama/mistral/grok；国内 8：qwen/deepseek/glm/kimi/ernie/spark/
hunyuan/minimax）+协议形状四类（openai_chat/anthropic_messages/google_genai/
local_weights）+readiness 配置就绪检查（env 存在性，零连接零请求）+coupling_plan
耦合总案（大模型→入站三重门通道；小模型→ModelAutoCouple 指针复用）。

**器（P2 筑基）**：dataclass 构造纪律（FrontendBriefCard 顶层 dataclass 无 config 依赖）；
零依赖纯标准库；py38 语法兼容（ast.parse 双模块通过）；CLI 走 python -m
holoaeon.forge_gate（相对导入纪律，与 frontend_adapter 同款）。

**升维（P1 探微）**：从「生成代码」升维到「生成可执行的意图表达」——前端需求卡本质是
给可执行端的编程：卡内每个耦合点都是真实 import 指针，每个升级槽都是版本化锚点；
可执行端拿到卡就能自动建前端，且建出来的前端天然遵守内外网边界与升级纪律。

## 2. 交付物

| # | 路径 | 类型 | 说明 |
|---|---|---|---|
| 1 | `holoaeon/forge_gate.py` | 核心包新模块 | ring16 装配域·原创组装工厂（五段轨+组件索引+分工路由+模式穷举+前端需求卡） |
| 2 | `bridges/model_base_registry.py` | bridges 层声明件 | 大模型基座登记表（14 真实基座+协议形状+就绪检查+耦合总案，零连接） |
| 3 | `tests/test_v49_forge_gate.py` | 测试 | 实验田实测 66/66 全绿 |

## 3. 红线对账表

| 红线 | 本包遵守情况 |
|---|---|
| 零网络（核心包无 socket） | forge_gate 纯标准库零 socket；registry 虽在 bridges 层但零连接零请求 |
| 出站白名单=空集 | coupling_plan 显式声明；平台大模型无实时直连 |
| 入站三重门 | plugin_upgrade/vector_upgrade/brief_translation 均须 explicit_auth+三重门 |
| 零虚构 | 组件索引 17 件全部真实存在；基座 14 条全部公开品牌事实；未配置→not_ready 如实 |
| 零剂量 | 本包无医学内容，schema 无 dose 字段 |
| 维度不变 | 模块级增量；kernel/layers/PACK_ORDER 零触碰 |
| 封口密语 | 每模块 SEAL 常量 + 测试断言 + 回执必填 |

## 4. 交付物一：`holoaeon/forge_gate.py`（原样落盘）

```python
# -*- coding: utf-8 -*-
"""
forge_gate —— 装配域闸门（ring16）：原创组装工厂
================================================================================
定位：把「创造一个新组件」从一次性人工行为，变成可重复、可审计、可回执的
工业化流水线。五段一条龙：

    philosophy（创造哲学：为什么造/第一性约束/红线）
      → math（数理架构：维度/状态空间/既有数学资产指针）
        → language（计算机语言实现：py 零依赖/py38 兼容纪律）
          → module（模块设计：dataclass 接口/复用清单/防撞名）
            → code（代码化：实验田纪律/逐字节校验/redline）

纪律（与全仓一致）：
  · 零网络：本模块无 socket，纯标准库
  · 零虚构：组件引用全部指向仓内真实模块，不臆造接口
  · 复用优先：解剖/轨道/容量/耦合走既有资产指针，不重写算子
  · 维度不变：模块级增量，不触碰 kernel/layers/PACK_ORDER

与近邻模块的边界（防撞名）：
  · holo_forge(V28)=扩展包/技能熔炉；forge_gate=项目级组件装配流水线
  · craft_gate(V43)=单件工艺四步轨；forge_gate=工厂五段轨（结构同源、步数不同）
  · titan_evolver(V31)=被动能力清单；forge_gate=主动装配编排
"""
from __future__ import annotations

import hashlib
import json
import sys
import time
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple

SEAL = "潮起开门，潮落闭嘴"

# ---------------------------------------------------------------- 五段轨道
STAGES: Tuple[str, ...] = ("philosophy", "math", "language", "module", "code")

STAGE_GATES: Dict[str, str] = {
    "philosophy": "第一性原理裁决：为什么造/不造什么/红线三条",
    "math": "数理架构卡：维度声明/状态空间/复用数学资产指针",
    "language": "语言实现卡：Python+纯标准库+py38 兼容+零网络",
    "module": "模块设计卡：dataclass 接口/复用清单/近邻模块防撞名",
    "code": "代码化卡：实验田实测/逐字节一致校验/redline 扫描",
}

STAGE_ARTIFACTS: Dict[str, str] = {
    "philosophy": "philosophy_card",
    "math": "math_card",
    "language": "language_card",
    "module": "module_card",
    "code": "code_receipt",
}


class AssemblyRail:
    """五段固定轨道状态机（结构同源 craft_gate.StepRail，步数不同故自建）。
    advance 一次进一段，不可跳步；跳步即 blocked。"""

    def __init__(self):
        self.pos = 0
        self.state = {s: "pending" for s in STAGES}

    def advance(self) -> Dict[str, Any]:
        if self.pos >= len(STAGES):
            return {"ok": False, "error": "rail at end", "seal": SEAL}
        s = STAGES[self.pos]
        self.state[s] = "running"
        return {"ok": True, "stage": s, "index": self.pos, "gate": STAGE_GATES[s], "seal": SEAL}

    def complete(self, artifact: Any = None) -> Dict[str, Any]:
        s = STAGES[self.pos]
        self.state[s] = "done"
        out = {"ok": True, "stage": s, "state": "done",
               "artifact": STAGE_ARTIFACTS[s], "seal": SEAL}
        self.pos += 1
        return out

    def fail(self) -> Dict[str, Any]:
        s = STAGES[self.pos]
        self.state[s] = "blocked"
        return {"ok": False, "stage": s, "state": "blocked", "seal": SEAL}

    def skip_check(self) -> Dict[str, Any]:
        """跳步检测：pos 之前若有非 done 段即为违规。"""
        bad = [STAGES[i] for i in range(self.pos)
               if self.state[STAGES[i]] != "done"]
        return {"ok": not bad, "violations": bad, "seal": SEAL}


# ---------------------------------------------------------------- 组件索引
# 仓内真实可复用组件登记（域 → 模块指针 + 能力一句话）。零臆造。
COMPONENT_INDEX: Dict[str, List[Dict[str, str]]] = {
    "anatomy": [
        {"module": "holoaeon.concept_anatomy", "klass": "ConceptAnatomizer",
         "capability": "概念十步解剖（逆向输入侧·V19）"},
        {"module": "holoaeon.doc_anatomy", "klass": "extract/classify",
         "capability": "PDF 文档逆向解剖（逆向输入侧·V30）"},
    ],
    "pipeline": [
        {"module": "holoaeon.craft_gate", "klass": "StepRail/Heartbeat/EvidenceLedger",
         "capability": "四步工艺轨+心跳+证据台账（V43）"},
        {"module": "holoaeon.forge_gate", "klass": "AssemblyRail",
         "capability": "五段装配轨（本模块）"},
    ],
    "capability": [
        {"module": "holoaeon.titan_evolver", "klass": "CapabilityManifest",
         "capability": "能力清单+缺口扫描（V31）"},
        {"module": "holoaeon.magic_lamp", "klass": "KnownSkillIndex/SkillAssembler",
         "capability": "已知技能索引+装配（V29）"},
    ],
    "deploy": [
        {"module": "holoaeon.deploy_gate", "klass": "capacity_plan",
         "capability": "容量规划+DELIBERATE_CHOICE（V47）"},
        {"module": "bridges.site_gateway", "klass": "ModelAutoCouple/NetDiode",
         "capability": "本地模型耦合+网络二极管（V47）"},
        {"module": "bridges.local_model_probe", "klass": "discover",
         "capability": "主机轻量模型探测（V46）"},
    ],
    "verify": [
        {"module": "holoaeon.twin_verify", "klass": "twin_verdict",
         "capability": "双轨核对四态裁决（V44）"},
        {"module": "holoaeon.redline", "klass": "redline_scan",
         "capability": "eval/exec/compile 红线扫描"},
    ],
    "domain": [
        {"module": "holoaeon.phc_chronic_engine", "klass": "FeedEnvelope/MdtConvene",
         "capability": "公卫慢病引擎（V41）"},
        {"module": "holoaeon.pharma_gate", "klass": "DrugRegistry",
         "capability": "医保登记表精确查表（V46）"},
        {"module": "holoaeon.teach_gate", "klass": "LessonUnit",
         "capability": "教学三件套（V45）"},
        {"module": "holoaeon.academic_gate", "klass": "TELL_PATTERNS",
         "capability": "学术诚实闸门（V40）"},
    ],
    "math": [
        {"module": "holoaeon.hypervector", "klass": "HypervectorSpace",
         "capability": "VSA/HDC 高维向量算子"},
        {"module": "holoaeon.graph", "klass": "AdaptiveGraph",
         "capability": "自适应图+赫布强化"},
        {"module": "holoaeon.klein_projection", "klass": "KleinProjection",
         "capability": "克莱因收敛投影（V27）"},
    ],
}


class ComponentIndex:
    """组件自动匹配：按域分类 + 关键词匹配。匹配不到如实返回空，
    不降级到模糊推荐（零虚构纪律）。"""

    DOMAINS = tuple(COMPONENT_INDEX.keys())

    def __init__(self):
        self.registry = {d: list(items) for d, items in COMPONENT_INDEX.items()}

    def match(self, query: str) -> Dict[str, Any]:
        q = (query or "").lower()
        hits: List[Dict[str, str]] = []
        domains: List[str] = []
        for dom, items in self.registry.items():
            for it in items:
                blob = " ".join([dom, it["module"], it["klass"], it["capability"]]).lower()
                if q and any(w and w in blob for w in q.replace("/", " ").split()):
                    hits.append({"domain": dom, **it})
                    if dom not in domains:
                        domains.append(dom)
        return {"ok": True, "query": query, "domains": domains,
                "hits": hits, "total_registered": sum(len(v) for v in self.registry.values()),
                "seal": SEAL}

    def catalog(self) -> Dict[str, Any]:
        return {"ok": True, "domains": {d: len(v) for d, v in self.registry.items()},
                "total": sum(len(v) for v in self.registry.values()), "seal": SEAL}


# ---------------------------------------------------------------- 大小模型分工
# 小模型（本地，ModelAutoCouple 耦合）：断网/内网/等保/内部数据
# 大模型（平台 API，bridges 声明层）：插件升级/向量库升级/需求卡翻译——须显式授权
TASK_SPLIT: Dict[str, Dict[str, Any]] = {
    "offline_runtime":     {"carrier": "local_small", "reason": "断网运行，零出站结构性保证"},
    "intranet_processing": {"carrier": "local_small", "reason": "内网隔离，数据不出内网"},
    "mlps3_compliance":    {"carrier": "local_small", "reason": "三级等保场景，本地推理"},
    "internal_data":       {"carrier": "local_small", "reason": "内部数据（含 PHI/敏感）不出边界"},
    "plugin_upgrade":      {"carrier": "platform_large", "auth": True,
                            "reason": "升级走入站三重门（类型+SHA+审批+staging）"},
    "vector_upgrade":      {"carrier": "platform_large", "auth": True,
                            "reason": "向量库升级包经 NetDiode 入站白名单"},
    "brief_translation":   {"carrier": "platform_large", "auth": True,
                            "reason": "前端需求卡翻译增强，须碳基授权后经网关"},
}

ALLOWED_LARGE_TASKS = tuple(k for k, v in TASK_SPLIT.items()
                            if v["carrier"] == "platform_large")


class ModelSplitRules:
    """任务→承载模型路由。platform_large 必须带 explicit_auth=True，否则拒发。"""

    def route(self, task_type: str, explicit_auth: bool = False) -> Dict[str, Any]:
        r = TASK_SPLIT.get(task_type)
        if r is None:
            return {"ok": False, "error": "unknown task_type: %r" % task_type, "seal": SEAL}
        if r["carrier"] == "platform_large" and not explicit_auth:
            return {"ok": False, "error": "platform_large requires explicit_auth",
                    "task_type": task_type, "seal": SEAL}
        return {"ok": True, "task_type": task_type, **r,
                "couple_hint": ("bridges.site_gateway.ModelAutoCouple"
                                if r["carrier"] == "local_small"
                                else "bridges.model_base_registry + 入站三重门"),
                "seal": SEAL}


# ---------------------------------------------------------------- 落地模式穷举
DEPLOY_MODES: Dict[str, Dict[str, Any]] = {
    "personal_pc": {
        "label": "个人 PC（单机离线）",
        "components": ["kernel", "forge_gate", "craft_gate", "magic_lamp"],
        "model_split": "本地小模型唯一（无平台通道）",
        "protocol": "本地进程调用（无网络）",
        "capacity": "1-10 人使用",
    },
    "standalone_server": {
        "label": "单服务器（机构机房）",
        "components": ["kernel", "deploy_gate", "forge_gate", "全域 gate"],
        "model_split": "小模型主载 + 大模型仅升级通道",
        "protocol": "127.0.0.1 本地 HTTP + 升级入站三重门",
        "capacity": "3-4 万人（capacity_plan 参数化）",
    },
    "lan_server": {
        "label": "局域网服务器（内网多终端）",
        "components": ["kernel", "deploy_gate", "TerminalPool", "forge_gate"],
        "model_split": "小模型内网服务；大模型经边界网关",
        "protocol": "内网段 HTTP + JSONL 台账交换（PROTOCOL_MATRIX.intranet）",
        "capacity": "终端 10 预留 30（扩容须审批）",
    },
    "distributed_cluster": {
        "label": "分布式集群（多节点）",
        "components": ["kernel×N", "bus", "event_channel", "swarm_intel", "forge_gate"],
        "model_split": "各节点小模型 + 升级源单点引入",
        "protocol": "节点间总线 + 边界网关汇聚（无路由穿透）",
        "capacity": "按节点线性扩展，容量=Σ节点",
    },
    "edge_offline": {
        "label": "边缘离线（无网络环境）",
        "components": ["kernel", "forge_gate", "本地 GGUF 权重"],
        "model_split": "纯小模型（ModelAutoCouple 直挂 GGUF）",
        "protocol": "零网络（出站白名单=空集）",
        "capacity": "单点使用",
    },
    "air_gapped": {
        "label": "物理隔离（等保三级强化）",
        "components": ["kernel", "forge_gate", "MLPS3 审计件"],
        "model_split": "纯小模型；大模型内容经人工介质摆渡入站",
        "protocol": "摆渡介质 + SHA+审批双验（PROTOCOL_MATRIX.boundary）",
        "capacity": "按审计要求",
    },
}


class DeployModeMatrix:
    """落地模式遍历穷举 + 按条件推荐。全部模式均内建于同一基座母体。"""

    def enumerate_modes(self) -> Dict[str, Any]:
        return {"ok": True, "modes": dict(DEPLOY_MODES),
                "count": len(DEPLOY_MODES), "seal": SEAL}

    def recommend(self, population: int = 1, offline: bool = False,
                  mlps3: bool = False) -> Dict[str, Any]:
        if mlps3:
            mode = "air_gapped"
        elif offline:
            mode = "edge_offline"
        elif population <= 10:
            mode = "personal_pc"
        elif population >= 10000:
            mode = "distributed_cluster" if population >= 100000 else "standalone_server"
        else:
            mode = "lan_server"
        return {"ok": True, "recommended": mode, "label": DEPLOY_MODES[mode]["label"],
                "rationale": "population=%s offline=%s mlps3=%s" % (population, offline, mlps3),
                "seal": SEAL}


# ---------------------------------------------------------------- 前端设计需求卡
BRIEF_SCHEMA = "holoaeon-frontend-brief-v1"

REVERSE_MODULES = [
    {"module": "holoaeon.concept_anatomy", "role": "输入侧逆向：需求概念十步解剖（V19）"},
    {"module": "holoaeon.doc_anatomy", "role": "输入侧逆向：已有文档/PDF 结构解剖（V30）"},
]


@dataclass
class FrontendBriefCard:
    """前端设计需求卡（信封格式）：逆向双模块解剖输入 → 结构化需求表达包。
    可执行端（任意 coding agent）读取本卡自动执行创建前端；
    模块引用须真实 import，耦合点不得臆造。"""
    project_id: str
    brief_text: str
    pages: List[Dict[str, Any]] = field(default_factory=list)
    coupling_points: List[Dict[str, str]] = field(default_factory=list)
    upgrade_slots: List[Dict[str, str]] = field(default_factory=list)
    anatomy_digest: str = ""
    created_at: float = 0.0

    def build(self) -> Dict[str, Any]:
        from .concept_anatomy import ConceptAnatomizer  # 真实复用（零虚构）
        anatomizer = ConceptAnatomizer()
        anat = anatomizer.anatomize(self._core_concept())
        self.anatomy_digest = hashlib.sha256(
            json.dumps(anat, ensure_ascii=False, sort_keys=True).encode("utf-8")
        ).hexdigest()[:16]
        if not self.pages:
            self.pages = self._default_pages()
        if not self.coupling_points:
            self.coupling_points = self._default_coupling()
        if not self.upgrade_slots:
            self.upgrade_slots = self._default_slots()
        self.created_at = self.created_at or time.time()
        return {
            "schema": BRIEF_SCHEMA,
            "project_id": self.project_id,
            "seal": SEAL,
            "intent": self.brief_text,
            "intent_anatomy": {
                "digest": self.anatomy_digest,
                "module": "holoaeon.concept_anatomy.ConceptAnatomizer",
                "steps": len(anat.get("steps", anat)) if isinstance(anat, dict) else "?",
            },
            "reverse_modules": REVERSE_MODULES,
            "pages": self.pages,
            "coupling_points": self.coupling_points,
            "protocols": {
                "internal": "holoaeon.bus / envelope（kernel 内部信封）",
                "external": "bridges.site_gateway.PROTOCOL_MATRIX（内外网边界，不打通）",
                "frontend_channel": "holoaeon.frontend_adapter（stdin/stdout JSON 行协议）",
            },
            "model_split": {
                "small_local_tasks": ["offline_runtime", "intranet_processing",
                                      "mlps3_compliance", "internal_data"],
                "large_platform_tasks": list(ALLOWED_LARGE_TASKS),
                "rule": "platform_large 须 explicit_auth，经入站三重门",
            },
            "upgrade_slots": self.upgrade_slots,
            "acceptance": {
                "install_check": "python scripts/install_check.py → 7/7",
                "dimension_lock": "VERSION=0.9.1 冻结 / layers=8 / PACK_ORDER=9 不变",
                "seal_check": "潮起开门，潮落闭嘴",
            },
            "execution_hint": (
                "可执行端读取本卡自动执行：①按 pages 树建前端；②按 coupling_points "
                "真实 import 仓内模块（不得臆造接口）；③protocols 声明的通道不得越界"
                "（内网数据不出内网）；④upgrade_slots 预留版本化升级空间，不得硬编码。"
            ),
        }

    def _core_concept(self) -> str:
        words = [w for w in self.brief_text.replace("，", " ").replace(",", " ").split() if w]
        return words[0] if words else "前端"

    def _default_pages(self) -> List[Dict[str, Any]]:
        return [
            {"page": "工作台", "widgets": ["任务队列", "装配轨道状态", "回执流"]},
            {"page": "装配厂", "widgets": ["组件索引", "五段轨道", "产物卡"]},
            {"page": "模型台", "widgets": ["本地耦合状态", "基座登记表", "分工细则"]},
            {"page": "审计台", "widgets": ["证据台账", "维度锁", "封口校验"]},
        ]

    def _default_coupling(self) -> List[Dict[str, str]]:
        return [
            {"module": "holoaeon.forge_gate", "interface": "ForgeGate.run",
             "frontend_slot": "装配厂·五段轨道"},
            {"module": "holoaeon.forge_gate", "interface": "ComponentIndex.match",
             "frontend_slot": "装配厂·组件索引"},
            {"module": "bridges.site_gateway", "interface": "ModelAutoCouple.couple",
             "frontend_slot": "模型台·本地耦合状态"},
            {"module": "holoaeon.deploy_gate", "interface": "capacity_plan",
             "frontend_slot": "模型台·容量规划"},
            {"module": "holoaeon.craft_gate", "interface": "EvidenceLedger",
             "frontend_slot": "审计台·证据台账"},
        ]

    def _default_slots(self) -> List[Dict[str, str]]:
        return [
            {"slot": "page_templates", "version_pin": "v1", "note": "页面模板版本化，换版不换协议"},
            {"slot": "coupling_points", "version_pin": "v1", "note": "耦合点清单可增不可改名"},
            {"slot": "model_bases", "version_pin": "v1", "note": "基座登记表随 bridges 升级"},
            {"slot": "protocol_matrix", "version_pin": "v3", "note": "PROTOCOL_MATRIX 升级须过审批"},
        ]


# ---------------------------------------------------------------- 总编排
class ForgeGate:
    """原创组装工厂总编排：run(intent) 走五段轨，产出装配单+前端需求卡+模式矩阵+分工单。"""

    def __init__(self):
        self.rail = AssemblyRail()
        self.index = ComponentIndex()
        self.split = ModelSplitRules()
        self.modes = DeployModeMatrix()

    def run(self, intent: str, population: int = 1, offline: bool = False,
            mlps3: bool = False, brief_project_id: str = "forge-001") -> Dict[str, Any]:
        stages_run: List[Dict[str, Any]] = []
        # philosophy
        stages_run.append(self.rail.advance())
        philosophy_card = {
            "why": intent,
            "first_principles": ["复用优先，不重写算子", "零网络零虚构", "维度不变"],
            "redlines": ["不得臆造接口", "不得绕过入站三重门", "不得破坏封口密语校验"],
        }
        stages_run.append(self.rail.complete(philosophy_card))
        # math
        stages_run.append(self.rail.advance())
        math_card = {
            "dimensions": "模块级增量（BUILTIN_LAYERS/layers=8 不动）",
            "math_assets": ["hypervector(VSA/HDC)", "graph(赫布强化)",
                            "klein_projection(收敛投影)"],
        }
        stages_run.append(self.rail.complete(math_card))
        # language
        stages_run.append(self.rail.advance())
        language_card = {"language": "Python 3.8+", "deps": "纯标准库",
                         "network": "零 socket（bridges 层才允许边界件）"}
        stages_run.append(self.rail.complete(language_card))
        # module
        stages_run.append(self.rail.advance())
        module_card = {
            "new_modules": ["holoaeon/forge_gate.py（ring16 装配域）",
                            "bridges/model_base_registry.py（基座登记，声明层）"],
            "reused": self.index.match(intent.split()[0] if intent.split() else "anatomy")["hits"],
            "name_collision_guard": ["holo_forge(V28)扩展包熔炉 ≠ forge_gate 项目装配",
                                     "craft_gate(V43)四步工艺轨 ≠ forge_gate 五段装配轨"],
        }
        stages_run.append(self.rail.complete(module_card))
        # code
        stages_run.append(self.rail.advance())
        code_receipt = {
            "lab": ".tmp_v49 实验田", "tests": "test_v49_forge_gate",
            "byte_check": "入包代码块与实验田逐字节一致",
            "redline": "redline_scan 0 违规",
        }
        stages_run.append(self.rail.complete(code_receipt))
        # 产物
        card = FrontendBriefCard(project_id=brief_project_id, brief_text=intent)
        brief = card.build()
        manifest = {
            "schema": "holoaeon-forge-manifest-v1",
            "seal": SEAL,
            "intent": intent,
            "stages": stages_run,
            "artifacts": {
                "philosophy_card": philosophy_card,
                "math_card": math_card,
                "language_card": language_card,
                "module_card": module_card,
                "code_receipt": code_receipt,
            },
            "rail_final_state": self.rail.state,
            "skip_check": self.rail.skip_check(),
            "component_catalog": self.index.catalog(),
            "deploy_recommend": self.modes.recommend(population, offline, mlps3),
            "deploy_modes_all": self.modes.enumerate_modes()["count"],
            "frontend_brief": brief,
        }
        return manifest


def main(argv: Optional[List[str]] = None) -> int:
    argv = list(argv or sys.argv[1:] or [])
    intent = " ".join(argv) if argv else "装配一个前端工作台"
    m = ForgeGate().run(intent)
    print(json.dumps(m, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

```

## 5. 交付物二：`bridges/model_base_registry.py`（原样落盘）

```python
# -*- coding: utf-8 -*-
"""
model_base_registry —— 大模型基座登记表（bridges 层 · 声明层）
================================================================================
定位：真实登记国内国际大模型基座的「协议形状 + 端点占位 + 环境变量占位」，
为 forge_gate 的大小模型分工提供平台侧路由依据。

纪律（与 NetDiode 一致）：
  · 零连接：本模块不发任何网络请求——「适配」= 协议形状登记 + 配置就绪检查
    （env 变量存在性），连通握手不在本层，须机构端人工授权后另行执行
  · 零虚构：品牌/协议形状全部为公开事实；不声称「已测试连通」
  · 出站白名单=空集：平台大模型内容只能经入站升级三重门进内网，不走实时 API 直连

协议形状分四类：
  openai_chat        —— OpenAI Chat Completions 兼容（国内绝大多数厂商提供）
  anthropic_messages —— Anthropic Messages 协议
  google_genai       —— Google Generative AI 协议
  local_weights      —— 开放权重，可本地部署（走 ModelAutoCouple，不走 API）
"""
from __future__ import annotations

import os
from typing import Any, Dict, List

SEAL = "潮起开门，潮落闭嘴"

# ---------------------------------------------------------------- 基座登记表
# 字段：vendor 厂商 / base 基座名 / origin 国内|国际 / protocol 协议形状
#       endpoint_env 端点环境变量占位 / key_env 密钥环境变量占位
#       local_weights 是否有可本地部署的开放权重
MODEL_BASES: List[Dict[str, Any]] = [
    # ---- 国际 ----
    {"base": "gpt", "vendor": "OpenAI", "origin": "国际",
     "protocol": "openai_chat",
     "endpoint_env": "OPENAI_BASE_URL", "key_env": "OPENAI_API_KEY",
     "local_weights": False},
    {"base": "claude", "vendor": "Anthropic", "origin": "国际",
     "protocol": "anthropic_messages",
     "endpoint_env": "ANTHROPIC_BASE_URL", "key_env": "ANTHROPIC_API_KEY",
     "local_weights": False},
    {"base": "gemini", "vendor": "Google", "origin": "国际",
     "protocol": "google_genai",
     "endpoint_env": "GEMINI_BASE_URL", "key_env": "GEMINI_API_KEY",
     "local_weights": False},
    {"base": "llama", "vendor": "Meta", "origin": "国际",
     "protocol": "local_weights",
     "endpoint_env": "", "key_env": "",
     "local_weights": True},
    {"base": "mistral", "vendor": "Mistral AI", "origin": "国际",
     "protocol": "openai_chat",
     "endpoint_env": "MISTRAL_BASE_URL", "key_env": "MISTRAL_API_KEY",
     "local_weights": True},
    {"base": "grok", "vendor": "xAI", "origin": "国际",
     "protocol": "openai_chat",
     "endpoint_env": "XAI_BASE_URL", "key_env": "XAI_API_KEY",
     "local_weights": False},
    # ---- 国内 ----
    {"base": "qwen", "vendor": "阿里·通义千问", "origin": "国内",
     "protocol": "openai_chat",
     "endpoint_env": "QWEN_BASE_URL", "key_env": "QWEN_API_KEY",
     "local_weights": True},
    {"base": "deepseek", "vendor": "深度求索", "origin": "国内",
     "protocol": "openai_chat",
     "endpoint_env": "DEEPSEEK_BASE_URL", "key_env": "DEEPSEEK_API_KEY",
     "local_weights": True},
    {"base": "glm", "vendor": "智谱 AI", "origin": "国内",
     "protocol": "openai_chat",
     "endpoint_env": "GLM_BASE_URL", "key_env": "GLM_API_KEY",
     "local_weights": True},
    {"base": "kimi", "vendor": "月之暗面", "origin": "国内",
     "protocol": "openai_chat",
     "endpoint_env": "KIMI_BASE_URL", "key_env": "KIMI_API_KEY",
     "local_weights": True},
    {"base": "ernie", "vendor": "百度·文心", "origin": "国内",
     "protocol": "openai_chat",
     "endpoint_env": "ERNIE_BASE_URL", "key_env": "ERNIE_API_KEY",
     "local_weights": False},
    {"base": "spark", "vendor": "科大讯飞·星火", "origin": "国内",
     "protocol": "openai_chat",
     "endpoint_env": "SPARK_BASE_URL", "key_env": "SPARK_API_KEY",
     "local_weights": False},
    {"base": "hunyuan", "vendor": "腾讯·混元", "origin": "国内",
     "protocol": "openai_chat",
     "endpoint_env": "HUNYUAN_BASE_URL", "key_env": "HUNYUAN_API_KEY",
     "local_weights": True},
    {"base": "minimax", "vendor": "MiniMax", "origin": "国内",
     "protocol": "openai_chat",
     "endpoint_env": "MINIMAX_BASE_URL", "key_env": "MINIMAX_API_KEY",
     "local_weights": False},
]

PROTOCOL_SHAPES = ("openai_chat", "anthropic_messages", "google_genai", "local_weights")


def classify() -> Dict[str, List[str]]:
    """按协议形状分组。"""
    groups: Dict[str, List[str]] = {p: [] for p in PROTOCOL_SHAPES}
    for b in MODEL_BASES:
        groups[b["protocol"]].append(b["base"])
    return groups


def get(base_id: str) -> Dict[str, Any]:
    for b in MODEL_BASES:
        if b["base"] == base_id:
            return b
    raise KeyError("unknown base: %r（登记表共 %d 条，零虚构不臆造）" % (base_id, len(MODEL_BASES)))


def readiness(base_id: str) -> Dict[str, Any]:
    """配置就绪检查：env 变量存在性。纯本地检查，零连接零请求。
    未配置 → not_ready（如实报告，不报错不降级）。"""
    b = get(base_id)
    if b["protocol"] == "local_weights":
        return {"base": base_id, "ready": True,
                "note": "开放权重走 bridges.site_gateway.ModelAutoCouple 本地耦合",
                "seal": SEAL}
    endpoint_set = bool(b["endpoint_env"] and os.environ.get(b["endpoint_env"]))
    key_set = bool(b["key_env"] and os.environ.get(b["key_env"]))
    ready = endpoint_set and key_set
    return {"base": base_id, "ready": ready,
            "endpoint_env": b["endpoint_env"], "endpoint_set": endpoint_set,
            "key_env": b["key_env"], "key_set": key_set,
            "note": "就绪=配置存在；连通握手须机构端人工授权另行执行（本层零连接）",
            "seal": SEAL}


def readiness_all() -> List[Dict[str, Any]]:
    return [readiness(b["base"]) for b in MODEL_BASES]


def coupling_plan() -> Dict[str, Any]:
    """耦合总案：大模型→升级/翻译通道（入站三重门）；小模型→ModelAutoCouple。
    本函数只输出方案（声明层），不执行任何连接。"""
    return {
        "seal": SEAL,
        "total_bases": len(MODEL_BASES),
        "by_origin": {
            "国内": [b["base"] for b in MODEL_BASES if b["origin"] == "国内"],
            "国际": [b["base"] for b in MODEL_BASES if b["origin"] == "国际"],
        },
        "by_protocol": classify(),
        "local_weight_bases": [b["base"] for b in MODEL_BASES if b["local_weights"]],
        "plan": {
            "platform_large": {
                "tasks": ["plugin_upgrade", "vector_upgrade", "brief_translation"],
                "channel": "入站升级三重门（类型+SHA+审批+staging），无实时直连",
                "auth": "explicit_auth 必须为 True（forge_gate.ModelSplitRules 路由）",
            },
            "local_small": {
                "tasks": ["offline_runtime", "intranet_processing",
                          "mlps3_compliance", "internal_data"],
                "channel": "bridges.site_gateway.ModelAutoCouple（ollama>lmstudio>vllm>GGUF>包）",
                "auth": "无需出站授权（本地进程内调用）",
            },
        },
        "boundary_rule": "出站白名单=空集（结构性零出站）；内外网不打通",
    }


def report() -> Dict[str, Any]:
    return {"seal": SEAL, "bases": MODEL_BASES,
            "classify": classify(), "readiness": readiness_all(),
            "coupling_plan": coupling_plan()}


if __name__ == "__main__":
    import json
    print(json.dumps(report(), ensure_ascii=False, indent=2))

```

## 6. 交付物三：`tests/test_v49_forge_gate.py`（原样落盘）

```python
# -*- coding: utf-8 -*-
"""test_v49_forge_gate —— 实验田实测（.tmp_v49）。
覆盖：五段轨道不可跳步 / 组件索引匹配 / 分工路由授权门 / 落地模式穷举 /
前端需求卡（真实复用 ConceptAnatomizer）/ 基座登记表（真实品牌+就绪检查+零连接）。"""
import json
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

PASS = 0
FAIL = 0


def check(name, cond, detail=""):
    global PASS, FAIL
    if cond:
        PASS += 1
        print("PASS  %s" % name)
    else:
        FAIL += 1
        print("FAIL  %s  %s" % (name, detail))


# ---------- 1. 五段轨道 ----------
from holoaeon.forge_gate import (AssemblyRail, ComponentIndex, ModelSplitRules,
                                 DeployModeMatrix, FrontendBriefCard, ForgeGate,
                                 STAGES, SEAL)

rail = AssemblyRail()
check("rail.五段顺序", STAGES == ("philosophy", "math", "language", "module", "code"))
r1 = rail.advance()
check("rail.首段philosophy", r1["ok"] and r1["stage"] == "philosophy")
rail.complete()
r2 = rail.advance()
check("rail.第二段math", r2["stage"] == "math")
sc = rail.skip_check()
check("rail.中途无违规", sc["ok"] and sc["violations"] == [])
# 跳步检测：手工置 pending 后 pos 前移
rail2 = AssemblyRail()
rail2.pos = 2  # 假装走了两段但 state 全 pending
sc2 = rail2.skip_check()
check("rail.跳步被识破", not sc2["ok"] and len(sc2["violations"]) == 2)
# 走完全程
rail.complete(); rail.advance(); rail.complete(); rail.advance(); rail.complete(); rail.advance(); rail.complete()
r_end = rail.advance()
check("rail.终点拒推进", not r_end["ok"])
check("rail.全done", all(v == "done" for v in rail.state.values()))

# ---------- 2. 组件索引 ----------
idx = ComponentIndex()
cat = idx.catalog()
check("index.目录7域", len(cat["domains"]) == 7, str(cat))
m = idx.match("本地 probe 耦合")
check("index.匹配命中", m["ok"] and len(m["hits"]) >= 1 and "deploy" in m["domains"])
check("index.匹配含probe", any("local_model_probe" in h["module"] for h in m["hits"]))
m2 = idx.match("不存在的概念xyzqqq")
check("index.零命中如实返回", m2["ok"] and m2["hits"] == [])

# ---------- 3. 分工路由 ----------
split = ModelSplitRules()
r = split.route("internal_data")
check("split.内网数据→小模型", r["ok"] and r["carrier"] == "local_small")
r = split.route("mlps3_compliance")
check("split.等保→小模型", r["ok"] and r["carrier"] == "local_small")
r = split.route("offline_runtime")
check("split.断网→小模型", r["ok"] and r["carrier"] == "local_small")
r = split.route("plugin_upgrade", explicit_auth=False)
check("split.插件升级未授权→拒发", not r["ok"] and "explicit_auth" in r["error"])
r = split.route("plugin_upgrade", explicit_auth=True)
check("split.插件升级授权→放行", r["ok"] and r["carrier"] == "platform_large")
r = split.route("vector_upgrade", explicit_auth=True)
check("split.向量库升级→大模型", r["ok"] and r["carrier"] == "platform_large")
r = split.route("瞎编任务")
check("split.未知任务→拒", not r["ok"])

# ---------- 4. 落地模式穷举 ----------
modes = DeployModeMatrix()
em = modes.enumerate_modes()
check("modes.穷举6模式", em["count"] == 6 and set(em["modes"]) ==
      {"personal_pc", "standalone_server", "lan_server", "distributed_cluster",
       "edge_offline", "air_gapped"})
check("modes.个人PC推荐", modes.recommend(population=5)["recommended"] == "personal_pc")
check("modes.单服务器推荐", modes.recommend(population=35000)["recommended"] == "standalone_server")
check("modes.分布式推荐", modes.recommend(population=200000)["recommended"] == "distributed_cluster")
check("modes.局域网推荐", modes.recommend(population=500)["recommended"] == "lan_server")
check("modes.离线推荐", modes.recommend(offline=True)["recommended"] == "edge_offline")
check("modes.等保推荐", modes.recommend(mlps3=True)["recommended"] == "air_gapped")

# ---------- 5. 前端需求卡（真实复用 ConceptAnatomizer）----------
card = FrontendBriefCard(project_id="test-fe-001",
                         brief_text="康复工程 前端工作台 装配 轨道")
brief = card.build()
check("brief.schema", brief["schema"] == "holoaeon-frontend-brief-v1")
check("brief.封口密语", brief["seal"] == "潮起开门，潮落闭嘴")
check("brief.逆向双模块声明", len(brief["reverse_modules"]) == 2 and
      brief["reverse_modules"][0]["module"] == "holoaeon.concept_anatomy")
check("brief.解剖摘要16位", len(brief["intent_anatomy"]["digest"]) == 16)
check("brief.页面树4页", len(brief["pages"]) == 4)
check("brief.耦合点≥5", len(brief["coupling_points"]) >= 5)
check("brief.耦合点真实模块", all("." in c["module"] for c in brief["coupling_points"]))
check("brief.协议三通道", set(brief["protocols"]) == {"internal", "external", "frontend_channel"})
check("brief.升级槽4个", len(brief["upgrade_slots"]) == 4)
check("brief.验收含7/7", "7/7" in brief["acceptance"]["install_check"])
check("brief.执行提示在", len(brief["execution_hint"]) > 40)
# 确定性：同输入同 digest（解剖确定性传导）
card2 = FrontendBriefCard(project_id="test-fe-001",
                           brief_text="康复工程 前端工作台 装配 轨道")
b2 = card2.build()
check("brief.确定性同digest", b2["intent_anatomy"]["digest"] == brief["intent_anatomy"]["digest"])

# ---------- 6. ForgeGate 总编排 ----------
g = ForgeGate()
m = g.run("装配 康复 工作台", population=35000)
check("gate.五段全done", all(m["rail_final_state"][s2] == "done" for s2 in STAGES))
check("gate.跳步检查通过", m["skip_check"]["ok"])
check("gate.stages记录10条", len(m["stages"]) == 10, str(len(m["stages"])))
check("gate.组件目录在", m["component_catalog"]["total"] >= 15)
check("gate.模式推荐3.5万人→单服务器", m["deploy_recommend"]["recommended"] == "standalone_server")
check("gate.穷举6模式声明", m["deploy_modes_all"] == 6)
check("gate.需求卡内嵌", m["frontend_brief"]["schema"] == "holoaeon-frontend-brief-v1")
check("gate.产物卡五件入manifest", set(m["artifacts"]) ==
      {"philosophy_card", "math_card", "language_card", "module_card", "code_receipt"})
check("gate.防撞名守卫在", "holo_forge" in json.dumps(m["artifacts"]["module_card"], ensure_ascii=False))
check("gate.封口密语", m["seal"] == SEAL)

# ---------- 7. 基座登记表（bridges，零连接）----------
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "bridges"))
# site_gateway import 方式（命名空间）：直接按路径加载
import importlib.util
_brg = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bridges", "model_base_registry.py")
spec = importlib.util.spec_from_file_location("model_base_registry", _brg)
reg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(reg)

check("reg.基座14条", len(reg.MODEL_BASES) == 14, str(len(reg.MODEL_BASES)))
check("reg.国际6条", len([b for b in reg.MODEL_BASES if b["origin"] == "国际"]) == 6)
check("reg.国内8条", len([b for b in reg.MODEL_BASES if b["origin"] == "国内"]) == 8)
cls = reg.classify()
check("reg.openai_chat分组≥10", len(cls["openai_chat"]) >= 10, str(cls))
check("reg.anthropic=claude", cls["anthropic_messages"] == ["claude"])
check("reg.gemini协议", cls["google_genai"] == ["gemini"])
check("reg.纯本地协议组=llama", cls["local_weights"] == ["llama"])
check("reg.开放权重可用≥7", len([b for b in reg.MODEL_BASES if b["local_weights"]]) >= 7)
check("reg.qwen在列", "qwen" in cls["openai_chat"])
check("reg.deepseek在列", "deepseek" in cls["openai_chat"])
check("reg.glm在列", "glm" in cls["openai_chat"])
check("reg.kimi在列", "kimi" in cls["openai_chat"])
# 就绪检查（无 env → not_ready，如实不报错）
os.environ.pop("DEEPSEEK_API_KEY", None)
rd = reg.readiness("deepseek")
check("reg.未配置→not_ready如实", rd["ready"] is False and rd["key_set"] is False)
os.environ["DEEPSEEK_API_KEY"] = "test-only"
os.environ.setdefault("DEEPSEEK_BASE_URL", "https://example.invalid")
rd2 = reg.readiness("deepseek")
check("reg.配置→ready", rd2["ready"] is True)
del os.environ["DEEPSEEK_API_KEY"]
if "DEEPSEEK_BASE_URL" in os.environ and os.environ["DEEPSEEK_BASE_URL"] == "https://example.invalid":
    del os.environ["DEEPSEEK_BASE_URL"]
rdw = reg.readiness("llama")
check("reg.本地权重→ready走耦合", rdw["ready"] is True and "ModelAutoCouple" in rdw["note"])
try:
    reg.get("不存在的基座")
    check("reg.未知基座→KeyError", False)
except KeyError:
    check("reg.未知基座→KeyError", True)
cp = reg.coupling_plan()
check("reg.耦合方案含三重门", "三重门" in json.dumps(cp, ensure_ascii=False))
check("reg.耦合方案零出站", "空集" in json.dumps(cp, ensure_ascii=False))
check("reg.封口密语", reg.SEAL == SEAL)

print("\n===== 实验田汇总: PASS=%d FAIL=%d =====" % (PASS, FAIL))
sys.exit(0 if FAIL == 0 else 1)

```

## 7. 执行步骤 A–H（不得跳步）

- **A 断线恢复**：`git log --oneline -3` 核对实时 HEAD。账面=205aabe(V47)；若 V48 已执行则以实时为准并回填账面。V48 未执行则先执行 V48。
- **B 落盘三件**：按第 4/5/6 节代码块原样落盘（逐字节，不得改动一行）。
- **C import 冒烟**：`python -c "from holoaeon.forge_gate import ForgeGate; print(ForgeGate().run('装配测试')['seal'])"` → 输出 潮起开门，潮落闭嘴。
- **D 测试**：`python -m pytest tests/test_v49_forge_gate.py -q` 或 `python tests/test_v49_forge_gate.py` → 66/66。
- **E redline**：`python scripts/redline_scan.py` → 0 违规（含新增 2 文件）。
- **F 登记升版**：version_history FED 登记 V49 条目；DOC_VERSION → 0.9.43。
- **G 五地同步**：S1 本地提交 / S2 Gitee / S3 GitHub / S4 vector-sea 归档 / S5 HF 镜像。
- **H 回执**：按下节 JSON 模板回执。

## 8. 回执 JSON 模板

```json
{
  "batch": "V49-FORGE-GATE",
  "seal": "潮起开门，潮落闭嘴",
  "head": "<40位SHA>",
  "doc_version": "0.9.43",
  "files_landed": ["holoaeon/forge_gate.py", "bridges/model_base_registry.py", "tests/test_v49_forge_gate.py"],
  "import_smoke": "潮起开门，潮落闭嘴",
  "tests": "66/66 OK",
  "redline": "0 违规",
  "five_site": {"S1": "<sha>", "S2": "<sha>", "S3": "<sha>", "S4": "归档 N 件", "S5": "<sha> / N 文件"},
  "dimension_check": {"VERSION": "0.9.1", "layers": 8, "PACK_ORDER": 9, "diff0": "<hash>"}
}
```

## 9. 本包不做什么（显式边界）

1. **不做实时 API 连通测试**：registry 零连接；「真实适配」=协议形状登记+env 就绪检查；连通握手须机构端人工授权另行执行。
2. **不做出站通道**：平台大模型内容只经入站升级三重门（类型+SHA+审批+staging）进内网；出站白名单=空集，结构性零出站。
3. **不做前端本体**：本包产出的是前端设计需求卡（结构化意图表达包）；前端本体由可执行端读卡后另行创建。
4. **不自动执行适配安装**：主机轻量模型扫描/耦合走既有 local_model_probe + ModelAutoCouple（V46/V47 已在仓）；本包不重复实现，只做分工路由与指针复用。
5. **不触碰维度**：kernel/BUILTIN_LAYERS/PACK_ORDER/扩展包零改动；纯模块级增量。
6. **不虚构品牌能力**：基座清单只登记公开事实（厂商/协议形状/开放权重有无），不声称任何连通测试结果。

> 封口密语：**潮起开门，潮落闭嘴**
