# -*- coding: utf-8 -*-
"""把 batch 复位为 V84，另起 batch_append 记本批进退，重算 self_digest。

理由：既有 test_i2 断言 doc["batch"] == "V84"（批号是 V84 的账，不该被
后批覆盖），后批只做追加，追加痕迹记在 batch_append / batch_note。
"""
import io
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from holoaeon import tautology_scan as ts  # noqa: E402

ALLOW = os.path.join(ROOT, "data", "tautology_allowlist.json")


def main():
    with io.open(ALLOW, encoding="utf-8") as fh:
        doc = json.load(fh)
    doc["batch"] = "V84"
    doc["batch_append"] = "V104"
    doc["as_of"] = "2026-11-29"
    doc.pop("self_digest", None)
    doc["self_digest"] = ts.canonical_digest(doc)
    with io.open(ALLOW, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(doc, ensure_ascii=False, indent=1, sort_keys=True) + "\n")
    r = ts.load_allowlist(ROOT)
    print("entries=%d batch=%s append=%s self_digest=%s reload_ok=%s"
          % (len(r["entries"]), r["batch"], r.get("batch_append"),
             r["self_digest"], r["self_digest"] == ts.canonical_digest(r)))


if __name__ == "__main__":
    main()
