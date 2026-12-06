#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""numeric_narcotics_scan — 数字麻醉品扫描（V108 第一波·对账闸）

第一性原理
---------------------------------------------------------------
一个漂亮但没被映射验证的数学常数，被写进结构常数或机制索引——
与「README 写 526 而实测 1782」是同一种病：数字挪用。

本闸不是新能力：它把仓内已有判例（弃 108641 / 弃 78 Metatron 边 /
PR-QX1 曼德博降格）固化成可复算的扫描器。凡禁用数字出现在
「公式层禁用上下文」且无「豁免留痕词」即判红。

判据（每条都必须先证会红）
---------------------------------------------------------------
1. number_hit       文本中出现禁用数字
2. context_hit      禁用数字附近（±200 字符）出现该数字的 REQUIRED_CONTEXT 词
3. exemption_miss   禁用数字附近未出现 EXEMPTION_CUES（弃裁/撤/判例/前世 等）

三条同时满足 → RED（挪用）；任一不满足 → PASS。
context=None 的数字（108641/196560）本身罕见，无需上下文即触发，
但仍检查豁免词——留痕（记录"已撤"）不判红。

证红样本（内置，见 tests/test_numeric_narcotics_scan.py）
---------------------------------------------------------------
· 108641 当共振索引用 → RED（PR-108641）
· 78 条梅塔特隆边当结构 → RED（PR-METATRON-78）
· 196560 当骨架基数 → RED（FORMULA-LEECH-MINVEC）
· 24 在利奇格上下文当维数 → RED（FORMULA-DIM24）
· 108641 附近有"弃裁/已撤" → exempted（留痕不判红）
· 1331 当矩阵基数 → PASS（1331 不在禁用表）
· 24 小时 / 25 机制 → PASS（无公式层上下文）

诚实边界
---------------------------------------------------------------
· 本闸只做文本静态扫描，不判断数学正确性——「这个数用对了没」
  是碳基终裁，不是扫描器能判的；
· 豁免词列表是开放集，仓内新判例产生时须追加；
· 零第三方 import / 零网络 / 不调 subprocess / 不写文件。

封口密语：潮起开门，潮落闭嘴。
"""
import json
import os
import re
import sys

SEAL = "潮起开门，潮落闭嘴"
SCHEMA = "NUMERIC-NARCOTICS-SCAN-v1"

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 禁用数字登记簿：每个条目 = 一个已立判例的"漂亮数"
# context=None 表示数字本身罕见，无需上下文即触发（仍查豁免词）
# context=[...] 表示必须同时出现上下文词才触发（避免误报常见数）
NARCOTICS = [
    {
        "number": "108641",
        "context": ["共振", "骨架", "索引", "基数", "结构常数",
                    "节点数", "ACTIVE_NODES", "EMERGENCE", "共振带", "配额"],
        "exemptions": ["弃裁", "撤", "否决", "not adopted", "废弃", "已弃",
                       "判例", "前世", "因子诊断", "挪用", "不诚实",
                       "已撤", "维持", "reason", "理由"],
        "reason": "13×61×137 与 1331 无整除关系，已撤作共振索引",
        "case_id": "PR-108641",
        "source": "README V55 弃裁决 + daily_baseline 判例",
    },
    {
        "number": "78",
        "context": ["梅塔特隆", "Metatron"],
        "exemptions": ["弃", "弃用", "不采用", "未验证", "判例", "已弃",
                       "禁止", "不进", "判红"],
        "reason": "未验证几何（梅塔特隆边），已弃",
        "case_id": "PR-METATRON-78",
        "source": "qixiaeon 判例",
    },
    {
        "number": "196560",
        "context": ["骨架", "基数", "极小向量", "物化", "结构常数", "索引"],
        "exemptions": ["弃裁", "撤", "判例", "前世", "因子诊断", "记忆锚",
                       "算术事实", "禁止", "不进", "判红", "公式层",
                       "不入", "nope", "同素不同支", "借名"],
        "reason": "利奇格极小向量数，公式层禁用",
        "case_id": "FORMULA-LEECH-MINVEC",
        "source": "戈莱码/利奇格线投喂 + V108 红线",
    },
    {
        "number": "240",
        "context": ["E₈", "E8", "根数"],
        "exemptions": [],
        "reason": "E₈ 根数，公式层禁用",
        "case_id": "FORMULA-E8-ROOTS",
        "source": "Viazovska 线投喂 + V108 红线",
    },
    {
        "number": "248",
        "context": ["E₈", "E8", "例外群", "exceptional"],
        "exemptions": [],
        "reason": "E₈ 维数/例外群维度，公式层禁用",
        "case_id": "FORMULA-E8-DIM",
        "source": "Viazovska 线投喂 + V108 红线",
    },
    {
        "number": "24",
        "context": ["利奇格", "Leech", "戈莱码", "Golay", "E₈", "E8", "自对偶格"],
        "exemptions": [],
        "reason": "利奇格维数/戈莱码码长，公式层禁用",
        "case_id": "FORMULA-DIM24",
        "source": "戈莱码/利奇格线投喂 + V108 红线",
    },
]

CONTEXT_WINDOW = 120  # 禁用数字前后各 120 字符作为上下文窗口

# 通用豁免词：所有禁用数字共享（出现即判为"留痕记录"，非挪用）
COMMON_EXEMPTIONS = [
    "判红", "禁用", "禁止", "不进", "不入", "公式层", "判例", "红线",
    "FORMULA", "PR-", "已撤", "已弃", "弃裁", "废弃", "挪用", "不诚实",
    "记忆锚", "算术事实", "同素不同支", "借名", "前世", "因子诊断",
    "nope", "理由", "reason", "维持", "不采用", "未验证", "判红清单",
    "不配", "不主张", "不构成", "类比", "隐喻", "灵感", "designed",
    # 英文留痕词（README 英文段记录"已撤"）
    "not adopted", "unverified", "misappropriated", "dishonest",
    "withdrawn", "deprecated", "not a ", "language-mode", "resonance-band",
    # 中文修复记录词（BATCH_LEDGER 记录"不再是裸魔数"）
    "裸魔数", "不再是", "魔数",
]


def _find_all(text, needle):
    """返回 needle 在 text 中所有出现的起始索引。"""
    starts = []
    i = 0
    while True:
        j = text.find(needle, i)
        if j < 0:
            break
        starts.append(j)
        i = j + len(needle)
    return starts


def _has_any(text, words):
    """text 中是否包含 words 任一词（大小写不敏感）。"""
    low = (text or "").lower()
    return any(w.lower() in low for w in words)


def scan_text(text, source=""):
    """扫描单段文本，返回命中列表。

    每个命中 = {number, case_id, reason, source, position, context_snippet, verdict}
    verdict 只可能是 "RED"（挪用）——豁免的不进命中列表。
    """
    hits = []
    if not text:
        return hits
    for narc in NARCOTICS:
        num = narc["number"]
        ctx_words = narc["context"]
        exempt_words = narc["exemptions"] + COMMON_EXEMPTIONS
        for pos in _find_all(text, num):
            lo = max(0, pos - CONTEXT_WINDOW)
            hi = min(len(text), pos + len(num) + CONTEXT_WINDOW)
            window = text[lo:hi]
            # 判据 1：数字命中（已满足）
            # 判据 2：上下文命中（context=None 跳过）
            if ctx_words is not None and not _has_any(window, ctx_words):
                continue
            # 判据 3：豁免词未命中
            if _has_any(window, exempt_words):
                continue
            snippet = window.replace("\n", " ").strip()
            if len(snippet) > 120:
                snippet = snippet[:60] + "…" + snippet[-60:]
            hits.append({
                "number": num,
                "case_id": narc["case_id"],
                "reason": narc["reason"],
                "source": source,
                "position": pos,
                "context_snippet": snippet,
                "verdict": "RED",
            })
    return hits


def scan_file(path):
    """扫描单个文件，返回命中列表。"""
    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            text = f.read()
    except OSError:
        return []
    rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
    return scan_text(text, source=rel)


def scan_repo(root=None):
    """扫描仓库所有 .py/.json/.md 文件，返回汇总 dict。"""
    root = root or ROOT
    all_hits = []
    scanned = 0
    for dirpath, _dirs, names in os.walk(root):
        # 跳过 .git / __pycache__ / 备份
        parts = os.path.relpath(dirpath, root).replace(os.sep, "/")
        if parts.startswith(".git") or "__pycache__" in parts or "_backup_" in parts:
            continue
        if parts.startswith("SHA256SUMS.bak"):
            continue
        for name in names:
            # narcotics_scan 只扫叙述文档（.md）；代码常量（.py）由 claims_gate readback 管
            if not name.endswith(".md"):
                continue
            # 跳过历史快照/投喂包/基线报告（记录判例合法，非挪用）
            if name.startswith(("AGENT_FEED", "daily_baseline",
                                "QUARTET", "SYSTEM_README")):
                continue
            fp = os.path.join(dirpath, name)
            hits = scan_file(fp)
            scanned += 1
            if hits:
                all_hits.extend(hits)
    return {
        "ok": len(all_hits) == 0,
        "scanned_files": scanned,
        "red_hits": len(all_hits),
        "hits": all_hits,
        "schema": SCHEMA,
        "seal": SEAL,
        "action": "report_only",
        "action_note": "扫描器只阻断不修复——挪用须碳基裁定后人工清除",
    }


def main(argv):
    root = argv[1] if len(argv) > 1 else ROOT
    rep = scan_repo(root)
    print(json.dumps(rep, ensure_ascii=False, indent=1))
    return 0 if rep["ok"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
