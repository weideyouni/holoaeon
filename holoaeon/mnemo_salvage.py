# -*- coding: utf-8 -*-
"""AEON-MNEMO 对话记忆营养挖掘模块（确定性骨架，非生成体）。

规格对齐：《HoloAeon 城邦史前记忆营养池规格书_AEON-MNEMO》。
把本机豆包账号侧留存的会话轨迹 / 历史任务台账 / 已蒸馏经验笔记，经
**采集 → 清洗去重 → 话题分段 → 价值评估 → 抽取 → 蒸馏成卡 → 入池索引**
七阶段（本骨架落地确定性可复算部分；近重 SimHash 与语义突变点留接口位），
沉淀为可检索、可复用、可注入五人组工作流的养分卡片。

四接口（规格 §3.6）
==================
· ``collect(export_bundle)`` -> raw_manifest   只吃官方导出/手动复制的本地源
· ``distill(raw_manifest)``  -> cards          三类卡 + 命中标志 + 溯源
· ``query(keywords|coord)``  -> hits           委托向量海/语义坐标的本地确定性索引
· ``inject(query_ctx)``       -> nutrient_pack 注入五人组工作流（不自动生效）

纪律（与基座铁律一致，写在代码里不靠人记）
============================================
· 纯标准库 / 零网络 / 零第三方 / 零 subprocess / 零起线程；同输入同输出，
  指纹由内容 sha1 派生，绝不编造。
· 凭证零入仓：令牌类串先掩码再入池；绝对路径入池前剥成 ``<path>``；池内不写盘符路径。
· 脱敏前置：人名/机构/联系方式/身份信息不在本骨架做 NER（第三方不可用），
  红线项（令牌、路径、账号ID、手机号）确定性剥离；其余泛化列入待办。
· 诚实边界：evidence_class=simulated ≠ 证明；任一价值指标未知即整体记 None，
  禁估算；卡状态标签与溯源指针必填，无溯源不得入池。
· 零评分：``value.hit_flags`` 仅为 0/1 确定性命中布尔位，非加权评分，禁聚合
  公式；任何连续分值不入库。``origin.source_kind=local_trajectory`` 如实标注
  本机工作区会话轨迹来源，不虚标官方分享导出。
· 模块级挂载：不动 PACK_ORDER / layers / DIMENSION_FREEZE；ring23 打捞与经络
  检索的下游领域纵队，不新增环、不改环面调度顺序。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
from collections import Counter
from typing import Any, Dict, List, Optional, Tuple

ENGINE_ID = "SG-AEON-MNEMO-V1.0"
BATCH = "V112-MNEMO-SALVAGE"
VERSION = "1.0.0"
EVIDENCE_CLASS = "simulated"
SEAL = "潮起开门，潮落闭嘴"
SCHEMA = "MNEMO-POOL-CARD/1.0"
PLATFORM = "doubao"
# A1 溯源如实标注：原料为本机工作区会话轨迹，非官方分享导出
SOURCE_KIND = "local_trajectory"
# A3 批次勘误：原始 BATCH 字段不改（append-only），实际提交序登记于此
BATCH_ACTUAL = "V116"
# 字段版本升级登记（1.1：origin.source_kind / origin.export_path 如实重标；
# value.proxies 更名 value.hit_flags，0/1 确定性命中布尔语义，禁加权聚合公式）
FIELD_REVISION = "1.1"

CHAIN_POSITION: Dict[str, Any] = {
    "ring": 23,
    "layer": "mnemo_salvage",
    "domain": "史前记忆营养池（会话记忆深耕挖掘）",
    "upstream": ["salvage_gate(ring23 打捞局)", "meridian_link(经络检索)",
                 "vector_sea_pack(知识向量海)"],
    "lineage_note": "ring23 打捞与经络检索下游领域纵队；不新增环、不改环面调度顺序",
}

# ---------------------------------------------------------------------------
# 受控词表（赫布场 CONCEPT_MAP，learning=False 基线；确定性命中）
# ---------------------------------------------------------------------------
DOMAIN_LEXICON: Tuple[Tuple[str, Tuple[str, ...]], ...] = (
    ("中医经方", ("伤寒论", "金匮", "经方", "方证", "辨证", "六经", "方剂",
                  "本草", "中药", "毒剧", "减毒", "汤方", "医案")),
    ("经络腧穴", ("经络", "腧穴", "穴位", "针刺", "针灸", "meridian", "acupoint")),
    ("康复医学", ("康复", "理疗", "乳腺", "卒中", "功能评定", "肌力", "步态",
                  "外科", "患者", "临床")),
    ("AI多智能体", ("智能体", "多智能体", "agent", "矩阵", "集群", "军团", "席位",
                    "调度", "路由", "总线", "信封", "门禁", "闸门", "编排", "多端", "协奏")),
    ("记忆治理", ("记忆", "台账", "注册簿", "锚点", "回执", "清单", "指纹", "哈希",
                  "回填", "沉淀", "语料", "向量", "检索", "内省", "营养", "归档", "断点", "规程")),
    ("创作通史", ("通史", "写作", "剧本", "小说", "章节", "词表", "叙事", "笔法",
                  "逐字稿", "导学", "综述")),
    ("安全纪律", ("零剂量", "零评分", "红线", "脱敏", "隐私", "合规", "只读", "冻结",
                  "诚实边界", "不冒认", "零推送", "令牌")),
)

# 提示词资产类型标志（按命中分类，保序去重）
_TYPE_MARKERS: Tuple[Tuple[str, Tuple[str, ...]], ...] = (
    ("memory_directive", ("记住", "偏好", "纪律", "红线", "规约", "规则", "要求")),
    ("rule_constraint", ("需求", "设计", "规格", "约束", "闸", "架构", "方案", "裁决")),
    ("format_spec", ("格式", "章节", "模板", "清单", "输出", "词表", "台账")),
    ("role_setting", ("角色", "分身", "人设", "称谓", "身份")),
)

_STOPWORDS = {
    "的", "了", "和", "是", "在", "我", "你", "他", "她", "它", "我们", "你们", "他们",
    "就", "都", "而", "及", "与", "或", "且", "但", "若", "则", "把", "被", "让", "向",
    "上", "下", "中", "里", "后", "前", "时", "年", "月", "日", "个", "件", "条", "项",
    "这", "那", "一", "二", "三", "十", "百", "里", "能", "可", "要", "会", "去", "来",
    "the", "and", "for", "are", "was", "with", "you", "your", "that", "this", "from",
    "have", "has", "not", "but", "all", "can", "will", "use", "using", "file", "code",
    "path", "redacted",
}

_LATIN_RE = re.compile(r"[a-z][a-z0-9_]{2,}")
_CJK_RE = re.compile(r"[一-鿿]")
_SECRET_PATTERNS = (
    re.compile(r"gh[pousr]_[A-Za-z0-9]{16,}"),
    re.compile(r"hf_[A-Za-z0-9]{20,}"),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"token=[A-Za-z0-9]{16,}"),
    re.compile(r"(?i)api[_-]?key\s*[:=]\s*['\"]?[A-Za-z0-9._-]{20,}"),
    re.compile(r"bearer\s+[A-Za-z0-9._\-]{12,}", re.I),
)
# 反斜杠盘符路径；排除紧跟 n/r/t/引号/0 等 JSON 转义控制符的伪命中
_PATH_DRIVE_BACK_RE = re.compile(r"[A-Za-z]:\\(?![nrt\"'0])[^\s\"'）)】]*")
_PATH_DRIVE_FWD_RE = re.compile(r"(?<![A-Za-z])[A-Za-z]:/[^\s\"'）)】]*")
_PATH_POSIX_RE = re.compile(r"/[fF]/[^\s\"'）)】]*")
# 手机号形态：仅剥离「上下文关键词」或「分隔符分段」形式；裸 11 位数字多为
# 哈希片段（sha256/sha16 溯源指纹），不切割以免腐蚀溯源守恒。
_PHONE_CTX_RE = re.compile(r"(?:手机|电话|联系方式)[::]?\s*1[3-9]\d{9}(?!\d)")
_PHONE_SEP_RE = re.compile(r"(?<!\d)1[3-9]\d{1}[-\s]\d{4}[-\s]\d{4}(?!\d)")

MAX_THREAD_CHARS = 40000
MAX_KEYWORDS_PER_THREAD = 12
MAX_PROMPT_SEEDS = 4
MAX_SEED_CHARS = 240
SEED_MIN_CHARS = 12
SEED_MAX_CHARS = 1200
_SEED_MARKERS = (
    "需求", "设计", "模块", "规格", "投喂", "工程", "实现", "整理", "挖掘", "整合",
    "研究", "创意", "契约", "闸", "架构", "方案", "清单", "规程", "裁决", "补强",
    "台账", "沉淀", "回执", "锚点", "语料", "向量", "记忆", "内省", "营养", "归档",
    "断点", "核验", "回填", "目录", "经验",
)

# 七阶段流水线位（本骨架落地确定性部分；近重/语义突变点留扩展位）
PIPELINE_STAGES = (
    "collect", "clean_dedup", "segment", "evaluate", "extract", "distill", "pool_index",
)


def _sha16(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def redact_secrets(text: str) -> str:
    """令牌/手机号/API 密钥先掩码；返回脱敏文本（不改长度语义，只替换值）。"""
    out = text or ""
    for pat in _SECRET_PATTERNS:
        out = pat.sub("[REDACTED]", out)
    out = _PHONE_CTX_RE.sub("[REDACTED]", out)
    out = _PHONE_SEP_RE.sub("[REDACTED]", out)
    return out


def scrub_paths(text: str) -> str:
    """剥除本地绝对路径（双分隔符）与 /f/ 路径，统一替成 ``<path>``；URL 不误伤。"""
    out = _PATH_DRIVE_BACK_RE.sub("<path>", text or "")
    out = _PATH_DRIVE_FWD_RE.sub("<path>", out)
    out = _PATH_POSIX_RE.sub("<path>", out)
    return out


def _clean(text: str) -> str:
    return scrub_paths(redact_secrets(text)).strip()


def _content_text(content: Any) -> str:
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts: List[str] = []
        for part in content:
            if isinstance(part, str):
                parts.append(part)
            elif isinstance(part, dict):
                parts.append(str(part.get("text") or part.get("content") or ""))
        return "\n".join(p for p in parts if p)
    return str(content)


def tokenize_terms(text: str) -> List[str]:
    """确定性候选词：拉丁词 + 中文二字组；去停用词与单字（无第三方分词）。"""
    low = text.lower()
    terms: List[str] = []
    for w in _LATIN_RE.findall(low):
        if w not in _STOPWORDS:
            terms.append(w)
    cjk = "".join(_CJK_RE.findall(low))
    for i in range(len(cjk) - 1):
        bigram = cjk[i:i + 2]
        if bigram not in _STOPWORDS:
            terms.append(bigram)
    return terms


def classify_domains(text: str) -> List[str]:
    """固定词典命中工程/医学领域标签，保序去重；未命中归 general。"""
    low = text.lower()
    hit: List[str] = []
    for domain, words in DOMAIN_LEXICON:
        if any(w.lower() in low for w in words):
            hit.append(domain)
    return hit or ["general"]


def _seed_type(text: str) -> str:
    for ctype, markers in _TYPE_MARKERS:
        if any(m in text for m in markers):
            return ctype
    return "prompt_asset"


def _is_prompt_seed(text: str, role: str) -> bool:
    if not (SEED_MIN_CHARS <= len(text) <= SEED_MAX_CHARS):
        return False
    if role in ("user", "system", "developer"):
        return True
    return any(marker in text for marker in _SEED_MARKERS)


def _extract_keywords(text: str, top: int = MAX_KEYWORDS_PER_THREAD) -> List[Dict[str, Any]]:
    counts = Counter(tokenize_terms(text))
    ranked = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
    return [{"term": term, "score": freq} for term, freq in ranked[:top]]


def _parse_trajectory(lines: List[str]) -> Tuple[List[Dict[str, Any]], int]:
    turns: List[Dict[str, Any]] = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        try:
            rec = json.loads(line)
        except json.JSONDecodeError:
            continue
        role = str(rec.get("role") or "unknown")
        text = _clean(_content_text(rec.get("content")))
        if not text:
            continue
        turns.append({"role": role, "text": text,
                      "n_tool_calls": len(rec.get("tool_calls") or [])})
    return turns, len(turns)


def _parse_history_task(task: Dict[str, Any], output_text: str) -> Dict[str, Any]:
    text = _clean(str(task.get("command") or ""))
    if output_text:
        text = text + "\n" + _clean(output_text)
    return {"role": "task", "text": text,
            "n_tool_calls": 0, "exit_code": task.get("exitCode")}


def discover_sources(root: str) -> List[Dict[str, str]]:
    """只读发现三类本地会话源；返回内部记录（含 abs 路径，不出池）。"""
    found: List[Dict[str, str]] = []
    if not os.path.isdir(root):
        return found
    for dirpath, _dirs, files in os.walk(root):
        for name in files:
            full = os.path.join(dirpath, name)
            rel = os.path.relpath(full, root)
            low = rel.replace("\\", "/")
            if name == "trajectory.jsonl" and ".sessions/" in low:
                found.append({"abs": full, "rel": rel, "kind": "trajectory"})
            elif name == "index.json" and "conversation/" in low:
                found.append({"abs": full, "rel": rel, "kind": "history_task"})
            elif name.endswith(".md") and low.startswith("experience/"):
                found.append({"abs": full, "rel": rel, "kind": "experience"})
    found.sort(key=lambda r: r["rel"])
    return found


def _read_lines(path: str) -> List[str]:
    try:
        with open(path, encoding="utf-8") as fh:
            return fh.readlines()
    except (OSError, UnicodeDecodeError):
        return []


def _read_text(path: str) -> str:
    try:
        with open(path, encoding="utf-8") as fh:
            return fh.read(MAX_THREAD_CHARS)
    except (OSError, UnicodeDecodeError):
        return ""


def _raw_hash(path: str) -> str:
    h = hashlib.sha256()
    try:
        with open(path, "rb") as fh:
            for chunk in iter(lambda: fh.read(65536), b""):
                h.update(chunk)
    except OSError:
        return ""
    return "sha256:" + h.hexdigest()


# ---------------------------------------------------------------------------
# 四接口
# ---------------------------------------------------------------------------
def collect(export_bundle: Dict[str, Any]) -> Dict[str, Any]:
    """采集：只读发现本地源，登记 raw_hash / 类别 / 溯源指针（不写盘）。

    参数 ``export_bundle``：``{"root": <工作区根目录>}``；只采信官方导出或手动复制。
    返回 raw_manifest：源计数 + 每源登记条目。
    """
    root = str(export_bundle.get("root") or "")
    sources = discover_sources(root)
    entries: List[Dict[str, Any]] = []
    counts: Counter = Counter()
    for src in sources:
        rel = src["rel"]
        source_id = _sha16(rel)
        entry = {
            "source_id": source_id,
            "kind": src["kind"],
            "basename": os.path.basename(rel),
            "raw_hash": _raw_hash(src["abs"]),
            "provenance": {"quote_ref": f"raw/{os.path.basename(rel)}"},
        }
        entries.append(entry)
        counts[src["kind"]] += 1
    return {
        "schema": SCHEMA,
        "engine_id": ENGINE_ID,
        "version": VERSION,
        "evidence_class": EVIDENCE_CLASS,
        "platform": PLATFORM,
        "source_kind": SOURCE_KIND,
        "export_path": "local_workspace",
        "sources": {
            "trajectory": counts.get("trajectory", 0),
            "history_task": counts.get("history_task", 0),
            "experience": counts.get("experience", 0),
            "total": len(entries),
        },
        "entries": entries,
    }


def _build_card(seq: int, entry: Dict[str, Any], turns: List[Dict[str, Any]]) -> Dict[str, Any]:
    full_text = "\n".join(t["text"] for t in turns)
    if len(full_text) > MAX_THREAD_CHARS:
        full_text = full_text[:MAX_THREAD_CHARS]
    keywords = _extract_keywords(full_text)
    domains = classify_domains(full_text)

    seeds: List[Dict[str, Any]] = []
    for turn in turns:
        if _is_prompt_seed(turn["text"], turn["role"]):
            quote = turn["text"][:MAX_SEED_CHARS]
            seeds.append({"type": _seed_type(turn["text"]), "quote": quote,
                           "reusable_template": None})
        if len(seeds) >= MAX_PROMPT_SEEDS:
            break

    # 价值指标：可确定性派生的子分；novelty/insight/reusability/redundancy
    # 无对照语料不可算 → 记 None；任一未知则整体 value=None（禁估算）。
    kw_n = len(keywords)
    # A2 零评分纪律：hit_flags 全为 0/1 确定性命中布尔位（未知记 None），
    # 不产出连续加权分、禁任何聚合公式；novelty/insight/reusability/redundancy
    # 无对照语料不可算 → 记 None，任一未知整体 value.score=None（禁估算）。
    hit_flags = {
        "keyword_hit": 1 if keywords else 0,
        "prompt_asset": 1 if seeds else 0,
        "novelty": None, "insight": None, "reusability": None, "redundancy": None,
    }
    value: Optional[Dict[str, Any]] = {"hit_flags": hit_flags, "score": None}

    source_id = entry["source_id"]
    card_id = f"mnemo_{source_id}_{seq:04d}"
    sem_coord = _sem_coord(card_id, domains, kw_n, len(seeds))

    return {
        "id": card_id,
        "origin": {
            "platform": PLATFORM,
            "source_kind": SOURCE_KIND,
            "export_path": "local_workspace",
            "exported_at": None,
            "raw_hash": entry["raw_hash"],
        },
        "thread": {"title": entry["basename"], "turn_count": len(turns),
                   "span": [0, len(turns)]},
        "segment": {"topic": domains[0], "turn_range": [0, len(turns)]},
        "keywords": [k["term"] for k in keywords],
        "prompt_assets": seeds,
        "engineering_domains": domains,
        "sem_coord": sem_coord,
        "value": value,
        "provenance": {
            "quote_ref": entry["provenance"]["quote_ref"],
            "search_record": _search_record(source_id, domains, keywords, seeds),
        },
        "reviewed_by": None,
        "status": "在建",
    }


def _search_record(source_id: str, domains: List[str], keywords: List[Dict[str, Any]],
                   seeds: List[Dict[str, Any]]) -> Dict[str, Any]:
    """八字段强制 schema（规格 §3.2 / 基座 V59）；缺溯源不得入池。"""
    return {
        "仓": "mnemo_pool",
        "维度": "D3",
        "查询": " ".join(k["term"] for k in keywords[:6]),
        "命中": domains,
        "取": [s["quote"][:40] for s in seeds[:2]],
        "舍": [],
        "同化形态": "营养卡片",
        "验证": f"source={source_id}",
    }


def _sem_coord(card_id: str, domains: List[str], kw_n: int, seed_n: int) -> Dict[str, Any]:
    repo_tensor = {
        "S": _sha16(card_id + "|".join(domains) + str(kw_n)),
        "M": _sha16(card_id + "|mnemo-token-vector"),
        "P": {"hub": (len(domains) + seed_n) % 18, "phase": "salvage"},
        "A": [1 if d in domains else 0 for d in _all_domains()],
    }
    return {
        "repo_tensor": repo_tensor,
        "coord": {"x": len(domains), "y": min(9, kw_n), "z": min(4, seed_n)},
    }


def _all_domains() -> List[str]:
    return [d for d, _w in DOMAIN_LEXICON]


def distill(raw_manifest: Dict[str, Any]) -> Dict[str, Any]:
    """蒸馏：按 raw_manifest 生成三类卡（提示词资产卡/工程决策卡/洞见卡）。

    本骨架按可抽取信号归卡；决策因果与原创洞见需人工/后续批次补录，
    未补录前卡状态记「在建」，不冒认高价值结论。
    """
    entries = raw_manifest.get("entries", [])
    cards: List[Dict[str, Any]] = []
    for entry in entries:
        turns: List[Dict[str, Any]] = []
        if entry["kind"] == "trajectory":
            turns, _n = _parse_trajectory(_read_lines(_entry_abs(raw_manifest, entry)))
        elif entry["kind"] == "history_task":
            idx_path = _entry_abs(raw_manifest, entry)
            try:
                index = json.loads(_read_text(idx_path))
            except json.JSONDecodeError:
                index = {}
            for task in index.get("tasks") or []:
                out_file = task.get("outputFilePath")
                out_text = ""
                if out_file:
                    out_path = os.path.join(os.path.dirname(idx_path), out_file)
                    out_text = _read_text(out_path)
                turns.append(_parse_history_task(task, out_text))
        else:
            text = _read_text(_entry_abs(raw_manifest, entry))
            if text:
                turns.append({"role": "note", "text": text, "n_tool_calls": 0})
        if not turns:
            continue
        cards.append(_build_card(len(cards) + 1, entry, turns))

    keyword_index: Dict[str, Dict[str, Any]] = {}
    for card in cards:
        for term in card["keywords"]:
            keyword_index.setdefault(term, {"count": 0, "domains": []})
            keyword_index[term]["count"] += 1
            for dom in card["engineering_domains"]:
                if dom not in keyword_index[term]["domains"]:
                    keyword_index[term]["domains"].append(dom)

    domain_index: Dict[str, Dict[str, Any]] = {}
    for card in cards:
        for dom in card["engineering_domains"]:
            dentry = domain_index.setdefault(dom, {"threads": 0, "top_terms": []})
            dentry["threads"] += 1
    for dom, dentry in domain_index.items():
        freq: Counter = Counter()
        for card in cards:
            if dom in card["engineering_domains"]:
                freq.update(card["keywords"])
        dentry["top_terms"] = [t for t, _f in sorted(
            freq.items(), key=lambda kv: (-kv[1], kv[0]))[:10]]

    pool = {
        "schema": SCHEMA,
        "engine_id": ENGINE_ID,
        "batch": BATCH,
        "batch_actual": BATCH_ACTUAL,
        "field_revision": FIELD_REVISION,
        "version": VERSION,
        "evidence_class": EVIDENCE_CLASS,
        "seal": SEAL,
        "chain_position": CHAIN_POSITION,
        "sources": raw_manifest.get("sources", {}),
        "cards": cards,
        "keyword_index": dict(sorted(keyword_index.items())),
        "domain_index": dict(sorted(domain_index.items())),
    }
    pool["pool_digest"] = _sha16(_canonical(pool))
    return pool


def _entry_abs(raw_manifest: Dict[str, Any], entry: Dict[str, Any]) -> str:
    """由 raw_manifest 内部记录回读绝对路径（不出池，仅采集/蒸馏期使用）。"""
    for src in raw_manifest.get("_sources", []):
        if src["source_id"] == entry["source_id"]:
            return src["abs"]
    return ""


def _canonical(pool: Dict[str, Any]) -> str:
    body = {k: v for k, v in pool.items() if k != "pool_digest"}
    return json.dumps(body, ensure_ascii=False, sort_keys=True)


def query(pool: Dict[str, Any], keywords: Optional[List[str]] = None,
          coord: Optional[Dict[str, int]] = None, top: int = 20) -> List[Dict[str, Any]]:
    """本地确定性检索：关键词交集命中 + 语义坐标邻近；委托向量海在完整链路实现。"""
    keys = [k.lower() for k in (keywords or [])]
    hits: List[Dict[str, Any]] = []
    for card in pool.get("cards", []):
        terms = [t.lower() for t in card["keywords"]]
        score = 0
        if keys:
            score = sum(1 for k in keys if any(k in t for t in terms))
        if coord is not None:
            c = card["sem_coord"]["coord"]
            score += sum(1 for axis, want in coord.items() if c.get(axis) == want)
        if score > 0 or not keys and coord is None:
            hits.append({"card_id": card["id"], "score": score,
                         "domains": card["engineering_domains"],
                         "keywords": card["keywords"][:8],
                         "seed_count": len(card["prompt_assets"])})
    hits.sort(key=lambda h: (-h["score"], h["card_id"]))
    return hits[:top]


def inject(query_ctx: Dict[str, Any]) -> Dict[str, Any]:
    """注入五人组工作流：按上下文取养分包；本体不 listen/不常驻/不起线程/不自动生效。"""
    pool = query_ctx.get("pool") or {}
    hits = query(pool, keywords=query_ctx.get("keywords"),
                 coord=query_ctx.get("coord"), top=query_ctx.get("top", 20))
    return {
        "schema": SCHEMA,
        "engine_id": ENGINE_ID,
        "applied": False,
        "note": "养分包仅作内省投喂；终审落碳基终裁，注入结果不自动生效",
        "glossary": [d for d, _w in DOMAIN_LEXICON],
        "hits": hits,
        "source_coverage": pool.get("sources", {}),
    }


def self_check(pool: Dict[str, Any]) -> Dict[str, Any]:
    """营养池自校验：必填字段 / 路径不泄漏 / 脱敏到位 / digest 幂等 / 溯源守恒。"""
    reasons: List[str] = []
    required = ("schema", "engine_id", "version", "sources", "cards",
                "keyword_index", "domain_index", "pool_digest")
    missing = [k for k in required if k not in pool]
    if missing:
        reasons.append("missing_fields:" + ",".join(missing))

    serialized = json.dumps(pool, ensure_ascii=False)
    if (_PATH_DRIVE_BACK_RE.search(serialized) or _PATH_DRIVE_FWD_RE.search(serialized)
            or _PATH_POSIX_RE.search(serialized)):
        reasons.append("absolute_path_leak")
    for pat in _SECRET_PATTERNS:
        if pat.search(serialized):
            reasons.append("secret_not_redacted")
            break
    if _PHONE_CTX_RE.search(serialized) or _PHONE_SEP_RE.search(serialized):
        reasons.append("phone_not_redacted")

    digest_stable = pool.get("pool_digest") == _sha16(_canonical(pool))
    if not digest_stable:
        reasons.append("digest_not_idempotent")

    # 溯源守恒：每卡必带 raw 指针与 search_record 八字段
    for card in pool.get("cards", []):
        prov = card.get("provenance", {})
        if not prov.get("quote_ref"):
            reasons.append("missing_provenance")
            break
        record = prov.get("search_record", {})
        if not all(f in record for f in
                   ("仓", "维度", "查询", "命中", "取", "舍", "同化形态", "验证")):
            reasons.append("search_record_incomplete")
            break

    return {
        "verdict": "PASS" if not reasons else "FAIL",
        "reasons": reasons,
        "cards": len(pool.get("cards", [])),
        "domains": len(pool.get("domain_index", {})),
        "keywords": len(pool.get("keyword_index", {})),
        "digest_stable": digest_stable,
    }


def glossary() -> Dict[str, Any]:
    """受控词表（赫布场 CONCEPT_MAP 基线，learning=False，确定性命中）。"""
    items = [{"domain": domain, "words": list(words), "learning": False}
             for domain, words in DOMAIN_LEXICON]
    body = {"items": items}
    return {
        "schema": SCHEMA,
        "engine_id": ENGINE_ID,
        "version": VERSION,
        "evidence_class": EVIDENCE_CLASS,
        "learning": False,
        "count": len(items),
        "items": items,
        "corpus_sha": _sha16(json.dumps(body, ensure_ascii=False, sort_keys=True)),
    }


def build(root: str, out_path: Optional[str] = None) -> Dict[str, Any]:
    """采集 → 蒸馏 → 自检 → 落盘（唯一写入口）；返回池与自检结果。"""
    manifest = collect({"root": root})
    # 内部绝对路径只在采集/蒸馏期保留，不入池
    manifest["_sources"] = [
        {"source_id": _sha16(s["rel"]), "abs": s["abs"]}
        for s in _raw_source_records(root)
    ]
    pool = distill(manifest)
    manifest.pop("_sources", None)
    pool["raw_manifest"] = {"sources": manifest["sources"]}
    pool["pool_digest"] = _sha16(_canonical(pool))
    check = self_check(pool)
    if out_path:
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(pool, fh, ensure_ascii=False, indent=1)
            fh.write("\n")
    return {"pool": pool, "check": check}


def _raw_source_records(root: str) -> List[Dict[str, str]]:
    return discover_sources(root)


def _default_out() -> str:
    return os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                        "data", "mnemo_pool_manifest.json")


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="AEON-MNEMO 对话记忆营养挖掘模块")
    parser.add_argument("--root", help="豆包工作区根目录")
    parser.add_argument("--out", default=_default_out(), help="营养池清单 JSON 落盘路径")
    parser.add_argument("--scan", action="store_true", help="只打印源计数，不写盘")
    args = parser.parse_args(argv)

    root = args.root or os.environ.get("DOUBAO_WORKSPACE") or \
        os.path.join(os.path.expanduser("~"), "AppData", "Local", "DoubaoWork",
                     "User Data", "Default", ".doubaowork", "agent_mode", "workspace")

    if args.scan:
        sources = discover_sources(root)
        counts = Counter(s["kind"] for s in sources)
        print(json.dumps({"root": root, "sources": dict(counts),
                          "total": len(sources)}, ensure_ascii=False, indent=1))
        return 0

    result = build(root, args.out)
    print(json.dumps({"check": result["check"], "out": args.out},
                     ensure_ascii=False, indent=1))
    return 0 if result["check"]["verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
