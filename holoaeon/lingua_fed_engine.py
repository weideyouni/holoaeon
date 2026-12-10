# -*- coding: utf-8 -*-
"""JP-FED 日语学习联邦节点引擎（ring 13 · 语学联邦域）—— 确定性骨架，非生成体。

本模块是 HoloAeon 基座在语学域的确定性脚手架：
    · 7 常驻节点注册簿（N1-timeline ~ N7-viz，六字段登记）
    · 五步固定链路状态机（bg_brief → persona_immersion → frame_formula →
      extension_path → memory_archive，只进不退，跳序/回退必红）
    · 覆盖矩阵确定性路由（12 大类，关键词表驱动，未知维度必红）
    · N6 记忆归档写入门控（仅显式确认才写入，最终确认权在用户）
    · 敬语级别枚举守卫、知识指针纪律（无指声称已核实必红，value=null 合法）
    · 覆盖维度日志行、确定性 self_check（两跑 DIFF=0）

诚实纪律（与基座铁律一致）：
    · neural=false / claim=0：本引擎不做任何自然语言生成、不渲染卡片图片、
      不联网核实书目/人物/历史；沉浸口吻、第一人称讲解、卡片文案、可视化渲染
      全部归主机侧 LLM / bridges side-car，核心包零生成。
    · 知识首本不落：书目/人物/时代分期等知识槽位 value=null、verified=false，
      仅持槽位 schema 与指针纪律；后继批由主机 LLM 联网核实后指针化。
    · 与医疗域零交叉；与 bridges 零 import；与 data/jp_fed_prompt_spec.md 零 import
      （资产是数据不是代码）。纯标准库 / 零网络 / 零第三方 / 零 subprocess。

溯源：投喂包 AGENT_FEED_V111_JP_FED_LINGUA_NODE_20261210.md（五人组 P1-P4 +
P5 语学域官策划端裁决，扬弃：取 7 / 弃 3 / 改写 4）。
"""
from __future__ import annotations

import argparse
import hashlib
import json
from typing import Any, Dict, List, Optional, Sequence, Tuple

ENGINE_ID = "SG-LINGUA-JP-FED-ENGINE-V1.0"
BATCH = "V111-JP-FED-LINGUA"
VERSION = "1.0.0"
EVIDENCE_CLASS = "simulated"
FINAL_AUTHORITY = "碳基（用户）终裁；本引擎只守门不代决"
SEAL = "潮起开门，潮落闭嘴"

CHAIN_POSITION: Dict[str, Any] = {
    "ring": 13,
    "domain": "语学联邦域 · 日语学习联邦 JP-FED",
    "upstream": ("ssyd_chronic_engine", "phc_chronic_engine", "kernel", "bus"),
    "cross_domain_note": "lingua 域与医疗域零交叉；与 bridges 零 import；与提示词资产零 import",
}

# ---------------------------------------------------------------------------
# 五步固定链路（只进不退）
# ---------------------------------------------------------------------------
STAGES: Tuple[str, ...] = (
    "bg_brief",              # ① 背景简介
    "persona_immersion",     # ② 人物视点沉浸
    "frame_formula",         # ③ 取景构图公式
    "extension_path",        # ④ 延伸路径
    "memory_archive",        # ⑤ 回忆归档
)
_STAGE_INDEX: Dict[str, int] = {s: i for i, s in enumerate(STAGES)}

# N4 路径分层（depth 枚举守卫）
DEPTH_LEVELS: Tuple[str, ...] = ("L0", "L1", "L2", "L3")

# 敬语级别枚举（N3 机位参数守卫）
KEIGO_LEVELS: Tuple[str, ...] = ("tameguchi", "teineigo", "sonkeigo", "kenjougo")

# N5 卡片风格枚举（结构化风格标识；图片渲染归主机层）
CARD_STYLES: Tuple[str, ...] = (
    "侘寂水墨", "浮世绘", "明治活版", "现代极简和风", "书道墨迹",
)

# ---------------------------------------------------------------------------
# 7 节点注册簿（六字段：node_id / name / stage_position / input_schema /
# output_schema / guards）
# ---------------------------------------------------------------------------
NODES: Tuple[Dict[str, Any], ...] = (
    {
        "node_id": "N1-timeline", "name": "语脉演变", "stage_position": 1,
        "input_schema": {"topic": "str", "depth": "L0-L3"},
        "output_schema": {"timeline": "list[structured]"},
        "guards": ["知识槽位 value=null/verified=false", "未核实成因标注未核实"],
    },
    {
        "node_id": "N2-persona", "name": "人物视点", "stage_position": 2,
        "input_schema": {"persona_ref": "str|null"},
        "output_schema": {"viewpoint": "structured_schema"},
        "guards": ["人物池未核实不填充", "第一人称口吻归主机 LLM 层"],
    },
    {
        "node_id": "N3-frame", "name": "取景构图", "stage_position": 3,
        "input_schema": {"keigo_level": "enum", "min_words": "int"},
        "output_schema": {"formula": "structured_schema", "draft_slots": "list"},
        "guards": ["keigo_level 必须在 KEIGO_LEVELS 枚举内", "接续公式+最少词数+替换槽位+NG示例+1句成品 schema"],
    },
    {
        "node_id": "N4-reader", "name": "延伸路径", "stage_position": 4,
        "input_schema": {"depth": "L0-L3"},
        "output_schema": {"path": "list[structured]"},
        "guards": ["depth 必须在 DEPTH_LEVELS 枚举内", "书目媒介池 value=null/verified=false"],
    },
    {
        "node_id": "N5-card", "name": "金句卡片", "stage_position": 5,
        "input_schema": {"style": "enum", "quote_ref": "str|null"},
        "output_schema": {"card": "four_zone_json_schema"},
        "guards": ["style 必须在 CARD_STYLES 枚举内", "卡片四区=JSON schema 输出；图片/长按保存渲染归主机层"],
    },
    {
        "node_id": "N6-memory", "name": "我的回忆", "stage_position": 5,
        "input_schema": {"entry": "archive_entry", "explicit_confirm": "bool"},
        "output_schema": {"archived": "bool", "record": "structured"},
        "guards": ["explicit_confirm 必须为 True 才写入", "五项记录字段 schema 校验", "禁止自动记录"],
    },
    {
        "node_id": "N7-viz", "name": "脉络可视化", "stage_position": 5,
        "input_schema": {"viz_kind": "enum[timeline|relation|ladder]"},
        "output_schema": {"viz_data": "structured_data"},
        "guards": ["只输出结构化数据；竖版/双端适配/图形渲染归主机渲染层"],
    },
)

# ---------------------------------------------------------------------------
# 覆盖矩阵 12 大类（确定性关键词表驱动；子项清单以投喂件现场可见原文为准，
# 未展开的子项不虚构）
# ---------------------------------------------------------------------------
COVERAGE_MATRIX: Dict[str, Dict[str, Any]] = {
    "文字书写": {"keywords": ("文字书写",)},
    "语音音韵": {"keywords": ("语音音韵",)},
    "词汇": {"keywords": ("词汇",)},
    "语法": {"keywords": ("语法",)},
    "句段文章": {"keywords": ("句段文章",)},
    "文体语域": {"keywords": ("文体语域",)},
    "四大技能": {"keywords": ("四大技能",)},
    "译介": {"keywords": ("译介",)},
    "文化背景": {"keywords": ("文化背景",)},
    "考试认证": {"keywords": ("考试认证",)},
    "应用学术": {"keywords": ("应用学术",)},
    "巩固机制": {"keywords": ("巩固机制",)},
}

# N6 归档记录五项字段（schema 校验）
ARCHIVE_FIELDS: Tuple[str, ...] = ("topic", "date", "note_slot", "person_story", "feeling_line")


class StageOrderViolation(ValueError):
    """链路跳序或回退违反只进不退纪律。"""


class ExplicitConfirmationRequired(ValueError):
    """N6 归档未获用户显式确认，禁止写入。"""


# ---------------------------------------------------------------------------
# 确定性工具
# ---------------------------------------------------------------------------
def _canon(o: Any) -> str:
    return json.dumps(o, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def _sha(t: str) -> str:
    return hashlib.sha256(t.encode("utf-8")).hexdigest()


def _profile_text(input_profile: Any) -> str:
    if isinstance(input_profile, str):
        return input_profile
    if isinstance(input_profile, dict):
        return str(input_profile.get("text") or "")
    raise ValueError("unknown profile type: %r" % type(input_profile).__name__)


class LinguaFedChain:
    """五步固定链路状态机：只进不退，跳序/回退必红。"""

    def __init__(self) -> None:
        self.current: Optional[str] = None
        self.archived: bool = False

    def advance(self, target_stage: str) -> str:
        if target_stage not in _STAGE_INDEX:
            raise ValueError("unknown stage: %r" % target_stage)
        target = _STAGE_INDEX[target_stage]
        if self.current is None:
            if target != 0:
                raise StageOrderViolation(
                    "链路未启动，首步只能是 %s；目标 %r 跳序" % (STAGES[0], target_stage))
            self.current = target_stage
            return self.current
        current = _STAGE_INDEX[self.current]
        if target <= current:
            raise StageOrderViolation(
                "链路只进不退：当前 %s（#%d），目标 %r（#%d）为回退/同位"
                % (self.current, current + 1, target_stage, target + 1))
        if target != current + 1:
            raise StageOrderViolation(
                "跳序必红：当前 %s（#%d），目标 %r（#%d）跳过中间步骤"
                % (self.current, current + 1, target_stage, target + 1))
        self.current = target_stage
        if target_stage == "memory_archive":
            self.archived = True
        return self.current

    def reset(self) -> str:
        """仅归档（memory_archive）之后允许复位；否则红。"""
        if not self.archived:
            raise StageOrderViolation("未归档前禁止 reset；归档后才可新开链路")
        self.current = None
        self.archived = False
        return "reset"


def route(input_profile: Any) -> Dict[str, List[str]]:
    """覆盖矩阵确定性路由。返回 {dimensions, unknown}；空命中必红 UNKNOWN_DIMENSION。"""
    text = _profile_text(input_profile)
    dimensions: List[str] = []
    for dim, meta in COVERAGE_MATRIX.items():
        if any(kw and kw in text for kw in meta["keywords"]):
            dimensions.append(dim)
    if not dimensions:
        raise ValueError("UNKNOWN_DIMENSION: 输入不命中 12 大类任何一类: %r" % text[:32])
    return {"dimensions": dimensions, "unknown": []}


def check_keigo(level: str) -> str:
    """敬语级别枚举守卫；枚举外必红。"""
    if level not in KEIGO_LEVELS:
        raise ValueError("敬语级别枚举外值: %r；合法值 %s" % (level, list(KEIGO_LEVELS)))
    return level


def check_depth(depth: str) -> str:
    """N4 路径分层枚举守卫。"""
    if depth not in DEPTH_LEVELS:
        raise ValueError("路径分层枚举外值: %r；合法值 %s" % (depth, list(DEPTH_LEVELS)))
    return depth


def check_card_style(style: str) -> str:
    """N5 卡片风格枚举守卫。"""
    if style not in CARD_STYLES:
        raise ValueError("卡片风格枚举外值: %r；合法值 %s" % (style, list(CARD_STYLES)))
    return style


def archive(entry: Dict[str, Any], explicit_confirm: bool) -> Dict[str, Any]:
    """N6 写入门控：仅显式确认才写入；五项记录字段 schema 校验。"""
    if explicit_confirm is not True:
        raise ExplicitConfirmationRequired(
            "N6 归档需用户显式确认（explicit_confirm=True）；禁止自动记录")
    if not isinstance(entry, dict):
        raise ValueError("archive entry 必须是 dict")
    missing = [f for f in ARCHIVE_FIELDS if f not in entry]
    if missing:
        raise ValueError("归档记录缺字段: %s" % missing)
    return {"archived": True, "record": {f: entry[f] for f in ARCHIVE_FIELDS}}


def pointer_check(entry: Dict[str, Any]) -> Dict[str, Any]:
    """知识指针纪律：无 source_pointer 且 verified=true 必红；value=null 合法未核实形态。"""
    if not isinstance(entry, dict):
        raise ValueError("pointer entry 必须是 dict")
    verified = bool(entry.get("verified", False))
    has_pointer = bool(entry.get("source_pointer"))
    if verified and not has_pointer:
        raise ValueError(
            "指针纪律红：verified=true 但缺 source_pointer（防伪造核实）: %r" % entry.get("slot"))
    value = entry.get("value", None)
    if not verified and value is None:
        return {"ok": True, "reason": "未核实形态合法：value=null / verified=false"}
    return {"ok": True, "reason": "指针条目通过纪律校验"}


def coverage_line(result: Dict[str, List[str]]) -> str:
    """生成「本次覆盖维度」规范行（供主机 LLM 拼装与矩阵日志归档）。"""
    dims = result.get("dimensions", [])
    return "本次覆盖维度：%s" % ("、".join(dims) if dims else "（无）")


# ---------------------------------------------------------------------------
# 黄金路由样例（与 data/lingua_fed_registry.json 对齐；确定性内置一份）
# ---------------------------------------------------------------------------
GOLDEN_ROUTE_CASES: Tuple[Dict[str, Any], ...] = (
    {"case": "G1", "profile": "词汇", "expect": ["词汇"]},
    {"case": "G2", "profile": "语法", "expect": ["语法"]},
    {"case": "G3", "profile": "文字书写", "expect": ["文字书写"]},
    {"case": "G4", "profile": "语音音韵", "expect": ["语音音韵"]},
    {"case": "G5", "profile": "词汇 语法", "expect": ["词汇", "语法"]},
    {"case": "G6", "profile": "文化背景 考试认证", "expect": ["文化背景", "考试认证"]},
)


def _golden_routes_ok() -> bool:
    for c in GOLDEN_ROUTE_CASES:
        got = route(c["profile"])["dimensions"]
        if got != c["expect"]:
            return False
    return True


def determinism_digest() -> str:
    payload = {
        "engine_id": ENGINE_ID, "stages": STAGES, "nodes": [n["node_id"] for n in NODES],
        "dimensions": list(COVERAGE_MATRIX.keys()), "keigo": list(KEIGO_LEVELS),
        "card_styles": list(CARD_STYLES), "golden": [c["expect"] for c in GOLDEN_ROUTE_CASES],
    }
    return _sha(_canon(payload))[:16]


def self_check() -> Dict[str, Any]:
    checks: List[Dict[str, Any]] = []

    def add(cid: str, name: str, ok: bool, detail: Any = None) -> None:
        checks.append({"id": cid, "name": name, "ok": bool(ok), "detail": detail})

    add("L1", "7 节点注册簿", len(NODES) == 7, {"nodes": [n["node_id"] for n in NODES]})
    add("L2", "五步链路", len(STAGES) == 5, {"stages": list(STAGES)})
    add("L3", "12 大类覆盖矩阵", len(COVERAGE_MATRIX) == 12,
        {"dimensions": list(COVERAGE_MATRIX.keys())})
    add("L4", "节点六字段齐全",
        all(set(n.keys()) == {"node_id", "name", "stage_position", "input_schema",
                              "output_schema", "guards"} for n in NODES),
        {"fields": ["node_id", "name", "stage_position", "input_schema", "output_schema", "guards"]})
    add("L5", "链路正序推进",
        _chain_ok("bg_brief", "persona_immersion", "frame_formula", "extension_path", "memory_archive"),
        {"chain": list(STAGES)})
    add("L6", "黄金路由 6 例全对", _golden_routes_ok(), {"cases": len(GOLDEN_ROUTE_CASES)})
    add("L7", "敬语四枚举", len(KEIGO_LEVELS) == 4, {"levels": list(KEIGO_LEVELS)})
    add("L8", "卡片五风格", len(CARD_STYLES) == 5, {"styles": list(CARD_STYLES)})
    add("L9", "指针纪律：未核实 null 合法",
        pointer_check({"slot": "N1", "value": None, "verified": False})["ok"] is True,
        {"value": None})
    add("L10", "确定性 digest 两跑一致", determinism_digest() == determinism_digest(),
        {"digest": determinism_digest()})
    failed = [c["id"] for c in checks if not c["ok"]]
    return {
        "verdict": "PASS" if not failed else "FAIL",
        "failed": failed, "passed": len(checks) - len(failed),
        "total": len(checks), "checks": checks, "digest": determinism_digest(),
    }


def _chain_ok(*stages: str) -> bool:
    chain = LinguaFedChain()
    for s in stages:
        chain.advance(s)
    return chain.archived


def _main(argv: Optional[Sequence[str]] = None) -> int:
    ap = argparse.ArgumentParser(prog="lingua_fed_engine",
                                 description="JP-FED 语学联邦节点引擎（确定性骨架，零依赖）")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--route", default="", help="按文本确定性路由到覆盖维度")
    a = ap.parse_args(list(argv) if argv is not None else None)
    if a.selftest:
        out = self_check()
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 0 if out["verdict"] == "PASS" else 1
    if a.route:
        print(json.dumps(route(a.route), ensure_ascii=False, indent=2))
        return 0
    ap.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(_main())
