# -*- coding: utf-8 -*-
"""engine_family.py —— 三引擎家族互引表（段2 · 家族融合巩固 F1）。

定位
----
把基座内三个旁挂引擎——ring12 ``ssyd_chronic_engine``、ring13
``lingua_fed_engine``、ring23 下游 ``mnemo_salvage``——登记成一张**可复算的
家族互引表**。所有身份字段（engine_id / version / evidence_class / ring /
domain / upstream）一律**现场回读**各自模块常量，本表不写死第二份；
互引边只登记家族关系指针，不复制任何引擎实现。

四条纪律（写进代码）：
1. 回读式零写死：条目身份来自模块常量；改模块常量而表不跟，verify 必红。
2. 同族同封：三引擎 ``evidence_class`` 必须同为 ``simulated``（claim=0），
   ``seal`` 必须同一；仿真 ≠ 证明，不虚称已临床证明。
3. 零实现复制：本表不 import 引擎运行体之外的私有状态，也不被引擎反向依赖。
4. 绝对路径不出门：表内只写模块名/域/指针，出现 ``F:\\`` 即判泄漏。

G-DNA-01 口径：本批家族融合新增回连边 Δedges>0、母体副本 Δcopies=0、
每条新边带一条回连指针 link_back≥1 → 判 **growth**（生长），不是 split（分裂）。
"""
from __future__ import annotations

import hashlib
import importlib
import io
import json
import os
from typing import Any, Dict, List, Optional

FAMILY_SCHEMA = "ENGINE-FAMILY-v1"
FAMILY_VERSION = "1.0.0"
SEAL = "潮起开门，潮落闭嘴"
PROOF_FAMILY = "HOLOAEON"

#: 家族成员登记：key 稳定标识；module 为可 import 路径；label 为家族称谓。
_MEMBERS = (
    {"key": "ssyd", "module": "holoaeon.ssyd_chronic_engine",
     "label": "世殊医道·中西医融合慢病管理域（ring12）"},
    {"key": "lingua", "module": "holoaeon.lingua_fed_engine",
     "label": "语学联邦域·日语学习联邦 JP-FED（ring13）"},
    {"key": "mnemo", "module": "holoaeon.mnemo_salvage",
     "label": "史前记忆营养池·会话记忆深耕挖掘（ring23 下游）"},
)

#: 各引擎硬边界（声明位，回读引擎模块文档/常量；不复制其规则文本）。
_ZERO_DISCIPLINE = {
    "ssyd": ("zero_dose", "zero_diagnosis", "zero_pixel", "zero_network"),
    "lingua": ("zero_network",),
    "mnemo": ("zero_network", "zero_score",),
}

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_MANIFEST_PATH = os.path.join(_ROOT, "data", "mnemo_pool_manifest.json")


def _load_module(module: str):
    return importlib.import_module(module)


def _readback(member: Dict[str, str]) -> Dict[str, Any]:
    """从模块常量现场回读身份；缺项如实留空，不猜值。"""
    mod = _load_module(member["module"])
    position = getattr(mod, "CHAIN_POSITION", {}) or {}
    return {
        "key": member["key"],
        "module": member["module"],
        "label": member["label"],
        "engine_id": getattr(mod, "ENGINE_ID", ""),
        "version": getattr(mod, "VERSION", ""),
        "evidence_class": getattr(mod, "EVIDENCE_CLASS", ""),
        "seal": getattr(mod, "SEAL", ""),
        "ring": position.get("ring"),
        "domain": position.get("domain") or position.get("name") or "",
        "upstream": list(position.get("upstream") or ()),
        "zero_discipline": list(_ZERO_DISCIPLINE.get(member["key"], ())),
    }


def _mutual_edges(entries: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """三引擎两两家族互引边（无向、保序、去重）。"""
    keys = [e["key"] for e in entries]
    edges: List[Dict[str, Any]] = []
    for i in range(len(keys)):
        for j in range(i + 1, len(keys)):
            edges.append({
                "from": keys[i],
                "to": keys[j],
                "relation": "family_consolidation",
                "protocol_family": PROOF_FAMILY,
                "link_back": 1,
            })
    return edges


def build_family() -> Dict[str, Any]:
    """构建确定性家族表；两次调用 DIFF=0。"""
    engines = [_readback(m) for m in _MEMBERS]
    edges = _mutual_edges(engines)
    family = {
        "schema": FAMILY_SCHEMA,
        "version": FAMILY_VERSION,
        "seal": SEAL,
        "engines": engines,
        "edges": edges,
        "counts": {"engines": len(engines), "edges": len(edges),
                   "rings": sorted(e["ring"] for e in engines)},
    }
    family["digest"] = _digest(family)
    return family


def _digest(family: Dict[str, Any]) -> str:
    payload = {
        "engines": [(e["key"], e["engine_id"], e["version"], e["ring"],
                     e["evidence_class"]) for e in family["engines"]],
        "edges": [(e["from"], e["to"]) for e in family["edges"]],
    }
    raw = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16]


def _leak(obj: Any) -> bool:
    text = json.dumps(obj, ensure_ascii=False)
    return ("F:\\" in text) or ("/f/" in text.lower())


def verify(family: Dict[str, Any]) -> List[str]:
    """可失败判据；返回失败项清单（空 = 绿）。"""
    problems: List[str] = []
    engines = family.get("engines") or []
    edges = family.get("edges") or []

    if len(engines) != len(_MEMBERS):
        problems.append("engine_count != %d" % len(_MEMBERS))

    ids = [e.get("engine_id") for e in engines]
    rings = [e.get("ring") for e in engines]
    if len(set(ids)) != len(ids) or not all(ids):
        problems.append("engine_id 重复或缺项")
    if len(set(rings)) != len(rings) or any(r is None for r in rings):
        problems.append("ring 重复或缺项")

    for e in engines:
        if e.get("evidence_class") != "simulated":
            problems.append("claim=0 失守：%s evidence_class=%r"
                            % (e["key"], e.get("evidence_class")))
        if e.get("seal") != SEAL:
            problems.append("seal 不同源：%s" % e["key"])
        # 回读式校验：表内身份必须等于模块现场常量
        try:
            mod = _load_module(e["module"])
            if getattr(mod, "ENGINE_ID", "") != e["engine_id"]:
                problems.append("engine_id 回读漂移：%s" % e["key"])
            if getattr(mod, "VERSION", "") != e["version"]:
                problems.append("version 回读漂移：%s" % e["key"])
            pos = getattr(mod, "CHAIN_POSITION", {}) or {}
            if pos.get("ring") != e["ring"]:
                problems.append("ring 回读漂移：%s" % e["key"])
        except ImportError as exc:
            problems.append("模块不可导入：%s (%s)" % (e["module"], exc))

    if len(edges) != len(engines) * (len(engines) - 1) // 2:
        problems.append("家族互引边数不符")
    for e in edges:
        if e.get("protocol_family") not in ("HOLOAEON", "SSYD"):
            problems.append("protocol_family 不在基因族：%r" % e.get("protocol_family"))
        if not e.get("link_back"):
            problems.append("新边缺回连指针：%s→%s" % (e.get("from"), e.get("to")))

    if _leak(family):
        problems.append("absolute_path_leak")
    if family.get("digest") != _digest(family):
        problems.append("self_digest")
    return problems


def growth_record(delta_edges: int = 3, delta_copies: int = 0,
                  link_back: int = 1) -> Dict[str, Any]:
    """G-DNA-01 复算：生长 ≜ Δedges>0 ∧ Δcopies=0 ∧ link_back≥1 ∧ 同族同封。"""
    from . import genome_dna as _gd  # 相对导入：函数内零循环依赖

    return _gd.growth_check(
        delta_edges, delta_copies, link_back, PROOF_FAMILY, SEAL)


def select_nutrients(manifest: Optional[Dict[str, Any]] = None,
                     count: int = 3) -> List[Dict[str, Any]]:
    """从 MNEMO 池确定性抽取 count 张营养卡，作为史前记忆养分注入台账。

    只登记指针（card_id / source_id / raw_hash / 域 / 关键词 / 溯源记录），
    不复制卡内原文；选序按 card_id 字典序，可复算。
    """
    if manifest is None:
        with io.open(_MANIFEST_PATH, encoding="utf-8") as fh:
            manifest = json.load(fh)
    cards = manifest.get("cards") or []
    seeded = [c for c in cards if c.get("keywords")]
    seeded.sort(key=lambda c: c["id"])
    picked = seeded[:count]
    out: List[Dict[str, Any]] = []
    for c in picked:
        prov = c.get("provenance") or {}
        record = prov.get("search_record") or {}
        out.append({
            "card_id": c["id"],
            "source_id": (c.get("origin") or {}).get("source_id") or
            c["id"].split("_")[1] if "_" in c["id"] else "",
            "raw_hash": (c.get("origin") or {}).get("raw_hash"),
            "domains": c.get("engineering_domains") or [],
            "keywords": c.get("keywords") or [],
            "provenance": {
                "pool": record.get("仓", "mnemo_pool"),
                "dimension": record.get("维度", ""),
                "query": record.get("查询", ""),
                "hits": record.get("命中", []),
                "assimilation": record.get("同化形态", "营养卡片"),
                "verification": record.get("验证", ""),
            },
            "status": c.get("status", "在建"),
            "assimilation_target": "prehistory_nutrient_pool",
        })
    return out


def self_check() -> Dict[str, Any]:
    """确定性 JSON：两次调用 DIFF=0。"""
    family = build_family()
    problems = verify(family)
    growth = growth_record()
    nutrients = select_nutrients()
    return {
        "schema": FAMILY_SCHEMA,
        "version": FAMILY_VERSION,
        "seal": SEAL,
        "family": family,
        "growth": growth,
        "nutrient_count": len(nutrients),
        "nutrients": nutrients,
        "verify": {"pass": not problems, "problems": problems},
        "spec_touched": False,
        "neural": False,
        "claim": 0,
    }


def _main() -> int:
    print(json.dumps(self_check(), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(_main())
