# -*- coding: utf-8 -*-
"""DT-06 回执口径守卫（只读判定 + 修缮助手，纯标准库）

病型 DT-06 = 「回执口径分裂 / 吞注释」：
  1) 必填四键缺项（判据锚 forgaeon fg_core.RECEIPT_REQUIRED，此处 REQUIRED 为镜像声明，
     权威源仍是 fg_core；调用方可显式传入 required 覆盖）。
  2) 版本字段被注释污染（`spec.doc_version` 抓到的是"带尾注释长串"而非纯值），
     与 `$.readme_claims_check.measured.doc_version` 的纯值形成两套口径。

本模块只判定、只做"归一为纯值 + 原值留痕"，不回写任何历史测量数值。
"""
from __future__ import annotations

import json
import os
import re

# 镜像 fg_core.RECEIPT_REQUIRED（权威源在 forgaeon/forgaeon/fg_core.py L417）
REQUIRED = ("batch", "verdict", "note", "verification")

PURE_VERSION_RE = re.compile(r"^\d+\.\d+\.\d+$")
ANY_VERSION_RE = re.compile(r"\d+\.\d+\.\d+")


def pure_version(value) -> bool:
    """纯值判定：必须是 str 且形如 0.9.103（无注释、无空白尾巴）。"""
    return isinstance(value, str) and bool(PURE_VERSION_RE.match(value))


def extract_version(raw) -> str:
    """从"带注释长串"里抽出首个纯版本号；抽不到返回空串。"""
    if not isinstance(raw, str):
        return ""
    m = ANY_VERSION_RE.search(raw)
    return m.group(0) if m else ""


def _obj(obj, path):
    """安全下钻 dict；任一层不是 dict 就返回 (None, False)。"""
    cur = obj
    for part in path:
        if not isinstance(cur, dict) or part not in cur:
            return None, False
        cur = cur[part]
    return cur, True


def probe(rc, required=REQUIRED, deep=True) -> dict:
    """对单份回执做 DT-06 判定。

    返回 {clean, missing, polluted, evidence, verdict}
      missing   必填四键里缺的键名列表
      polluted  版本字段被注释污染的路径列表（deep=False 时只看顶层 doc_version）
      evidence  一句人可读的判定依据
    """
    if not isinstance(rc, dict):
        return {
            "clean": False,
            "missing": list(required),
            "polluted": [],
            "evidence": "不是 JSON 对象",
            "verdict": "RED",
        }

    missing = [k for k in required if k not in rc]
    polluted = []

    raw, has = _obj(rc, ("doc_version",))
    if has and not pure_version(raw):
        polluted.append("$.doc_version")

    if deep:
        raw, has = _obj(rc, ("spec", "doc_version"))
        if has and not pure_version(raw):
            polluted.append("$.spec.doc_version")

    if missing and polluted:
        evidence = "缺字段：%s；版本污染：%s" % (missing, polluted)
    elif missing:
        evidence = "缺字段：%s" % (missing,)
    elif polluted:
        evidence = "版本污染：%s" % (polluted,)
    else:
        evidence = "必填字段全在；版本纯值"

    clean = not missing and not polluted
    return {
        "clean": clean,
        "missing": missing,
        "polluted": polluted,
        "evidence": evidence,
        "verdict": "GREEN" if clean else "RED",
    }


def scan(receipt_dir, required=REQUIRED, pattern=r"^v\d+_receipt\.json$", deep=True) -> dict:
    """扫描目录下匹配的回执（默认只取 vNN_receipt.json，避开闸输出等非回执 json）。"""
    rows = []
    if not os.path.isdir(receipt_dir):
        return {"dir": receipt_dir, "rows": rows, "red": 0, "total": 0}
    rx = re.compile(pattern)
    for name in sorted(os.listdir(receipt_dir)):
        if not rx.match(name):
            continue
        path = os.path.join(receipt_dir, name)
        with open(path, "r", encoding="utf-8") as fh:
            rc = json.load(fh)
        res = probe(rc, required=required, deep=deep)
        spec_dv, _ = _obj(rc, ("spec", "doc_version"))
        rows.append(
            {
                "file": name,
                "clean": res["clean"],
                "verdict": res["verdict"],
                "missing": res["missing"],
                "polluted": res["polluted"],
                "evidence": res["evidence"],
                "batch": rc.get("batch"),
                "doc_version": rc.get("doc_version"),
                "spec_doc_version_raw": spec_dv if isinstance(spec_dv, str) else None,
            }
        )
    red = [r for r in rows if not r["clean"]]
    return {"dir": receipt_dir, "rows": rows, "red": len(red), "total": len(rows)}


def _derive_verdict(rc) -> str:
    """从 verification 体推出 verdict，推不出就如实记 UNKNOWN（不编 PASS）。

    判定顺序：verification 顶层 ok/mismatches → 嵌套 check_sums.ok / mismatches →
    unittest_failures / unittest_errors 计数。任一红即 FAIL；全部在场的绿证据齐才 PASS。
    没有可判证据时记 UNKNOWN，绝不臆造。
    """
    ver, has = _obj(rc, ("verification",))
    if not (has and isinstance(ver, dict)):
        return "UNKNOWN"

    if ver.get("ok") is True:
        return "PASS"
    if ver.get("ok") is False:
        return "FAIL"

    red = False
    green_evidence = 0

    mism = ver.get("mismatches")
    if isinstance(mism, (list, int)):
        if isinstance(mism, list):
            red = red or bool(mism)
            green_evidence += 0 if mism else 1
        else:
            red = red or mism != 0
            green_evidence += 0 if mism else 1
    elif isinstance(ver.get("ok"), bool):
        green_evidence += 1

    cs, cs_has = _obj(ver, ("check_sums",))
    if cs_has and isinstance(cs, dict):
        if cs.get("ok") is False:
            red = True
        elif cs.get("ok") is True:
            green_evidence += 1
        cs_mism = cs.get("mismatches")
        if isinstance(cs_mism, list) and cs_mism:
            red = True
        elif isinstance(cs_mism, int) and cs_mism != 0:
            red = True

    for key in ("unittest_failures", "unittest_errors"):
        val = ver.get(key)
        if isinstance(val, int):
            if val != 0:
                red = True
            else:
                green_evidence += 1

    if red:
        return "FAIL"
    if green_evidence >= 2:
        return "PASS"
    return "UNKNOWN"


def normalize(rc, required=REQUIRED) -> tuple:
    """归一：版本字段抽纯值 + 原值留痕 + 补 verdict/note。返回 (新对象, 变更说明列表)。

    只补"口径键"，不回写任何历史测量数值（check_sums / mismatch / 计数等原样保留）。
    """
    changes = []

    for path, label in ((("doc_version",), "$.doc_version"), (("spec", "doc_version"), "$.spec.doc_version")):
        raw, has = _obj(rc, path)
        if not has or pure_version(raw):
            continue
        fixed = extract_version(raw)
        if not fixed:
            changes.append("%s 抽不出纯版本，跳过" % label)
            continue
        holder = rc
        for part in path[:-1]:
            holder = holder[part]
        raw_key = "doc_version_raw"
        if raw_key not in holder:
            holder[raw_key] = raw
        holder["doc_version"] = fixed
        changes.append("%s 归一：%r… -> %s（原值留 %s）" % (label, raw[:40], fixed, raw_key))

    if "verdict" not in rc:
        rc["verdict"] = _derive_verdict(rc)
        changes.append("补 verdict=%s（由 verification 体派生）" % rc["verdict"])
    elif rc.get("verdict") == "UNKNOWN":
        derived = _derive_verdict(rc)
        if derived != "UNKNOWN":
            rc["verdict"] = derived
            changes.append("verdict UNKNOWN -> %s（材料和齐后重新派生，未编造）" % derived)

    if "note" not in rc:
        batch = rc.get("batch") or "?"
        rc["note"] = (
            "%s 为过去批次留档回执：%s 于 V103 DT-06 口径补登 verdict/note 两 schema 键，"
            "spec.doc_version 归一为纯值（原值留 spec.doc_version_raw）；"
            "历史测量数值未回写、未重算。" % (batch, "本笔")
        )
        changes.append("补 note（留档批 + 归一口径说明）")

    return rc, changes


def write_atomic(path, rc) -> None:
    """原子落盘：先写 .tmp 再 replace，保持 UTF-8 与 2 空格缩进。"""
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(rc, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    os.replace(tmp, path)
