# -*- coding: utf-8 -*-
"""把插件自检里 7 条「字面常量自比较」按实测行号登记进恒真白名单。

不改扫描器、不改判据，只加账（与 batch V84 既有 8 条同一口径）。
改完刷新 self_digest，并把 as_of / batch 往前推。
"""
import io
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from holoaeon import tautology_scan as ts  # noqa: E402

ALLOW = os.path.join(ROOT, "data", "tautology_allowlist.json")
PACK = "holoaeon/packs/fangji_speedlook_pack.py"
FAMILY = ["fangji_speedlook_pack", "plugin_selftest"]


def e(eid, category, line, expr, anchors, liveness):
    return {
        "anchors": anchors,
        "category": category,
        "expr": expr,
        "family": list(FAMILY),
        "file": PACK,
        "id": eid,
        "line": int(line),
        "liveness": liveness,
    }


NEW = [
    e("T09", "invariant_selfcheck", 932,
      'N_ROWS * N_COLS == 1771561',
      ['N_ROWS * N_COLS == 1771561'],
      "锁数不变量：N_ROWS/N_COLS 一旦改动即变 False（1331×1331=1771561 契约）"),
    e("T10", "invariant_selfcheck", 948,
      '13 + 11 == N_PROTOCOL',
      ['13 + 11 == N_PROTOCOL'],
      "锁数不变量：内 13 + 外 11 与 N_PROTOCOL 绑定，改任一即变 False"),
    e("T11", "presence_check", 1001,
      'MATRIX_ID == "SG-MASTER-FANGJI-1331x1331-SUPER-MAS-V3.0"',
      ['MATRIX_ID == "SG-MASTER-FANGJI-1331x1331-SUPER-MAS-V3.0"'],
      "声明在位：上游矩阵 ID 逐字锁，改名即变 False，用于插件与上游身份对账"),
    e("T12", "presence_check", 1004,
      'RUNTIME_ID == "SG-MASTER-FANGJI-RUNTIME-HOLOGRAPHIC-V3.0"',
      ['RUNTIME_ID == "SG-MASTER-FANGJI-RUNTIME-HOLOGRAPHIC-V3.0"'],
      "声明在位：上游运行时 ID 逐字锁，改名即变 False"),
    e("T13", "presence_check", 1007,
      'PROTOCOL == "FANGJI-TCM v3.0"',
      ['PROTOCOL == "FANGJI-TCM v3.0"'],
      "声明在位：协议名逐字锁，改名即变 False"),
    e("T14", "presence_check", 1010,
      'SEAL == "潮起开门，潮落闭嘴"',
      ['SEAL == "潮起开门，潮落闭嘴"'],
      "声明在位：封存密令逐字锁，改字即变 False"),
    e("T15", "presence_check", 1013,
      'PLUGIN_ID == "SG-PLUGIN-FANGJI-SPEEDLOOK-1331x1331-V1.0"',
      ['PLUGIN_ID == "SG-PLUGIN-FANGJI-SPEEDLOOK-1331x1331-V1.0"'],
      "声明在位：插件 ID 独立可辨识，改名即变 False"),
]


def main():
    with io.open(ALLOW, encoding="utf-8") as fh:
        doc = json.load(fh)
    doc["as_of"] = "2026-11-29"
    doc["batch"] = "V84+V104"
    doc["batch_note"] = (
        "V104 追加 T09-T15：fangji_speedlook_pack 插件自检中的锁数不变量与"
        "身份声明在位比较，共 7 条；判据与 V84 八条同口径（B 口径，字面常量参与比较）"
    )
    entries = [x for x in (doc.get("entries") or []) if x.get("id") not in
               {n["id"] for n in NEW}]
    entries.extend(NEW)
    entries.sort(key=lambda x: str(x.get("id")))
    doc["entries"] = entries
    doc.pop("self_digest", None)
    doc["self_digest"] = ts.canonical_digest(doc)
    blob = json.dumps(doc, ensure_ascii=False, indent=1, sort_keys=True)
    with io.open(ALLOW, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(blob + "\n")
    print("entries=%d self_digest=%s as_of=%s batch=%s"
          % (len(doc["entries"]), doc["self_digest"], doc["as_of"], doc["batch"]))
    print("ids=%s" % [x["id"] for x in doc["entries"]])
    # 与扫描器口径自校验
    reload = ts.load_allowlist(ROOT)
    print("reload_self_digest_ok=%s recomputed=%s"
          % (reload.get("self_digest") == ts.canonical_digest(reload),
             ts.canonical_digest(reload)))


if __name__ == "__main__":
    main()
