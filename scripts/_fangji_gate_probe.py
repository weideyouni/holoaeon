# -*- coding: utf-8 -*-
"""诊断用：跑 claims_gate.verify 并逐面打印 mismatch 明细（只读，不写盘）。"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from holoaeon import claims_gate as cg

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
reg = json.load(open(os.path.join(ROOT, "data", "claims_registry.json"), encoding="utf-8"))
res = cg.verify(reg, cg._ctx(ROOT))
print("verdict:", res.get("verdict"), "mismatch:", res.get("mismatch"))
print("digest:", res.get("digest"))
for name, face in (res.get("faces") or {}).items():
    ok = face.get("ok")
    det = face.get("detail") or face.get("mismatches") or []
    print("\n== %s ok=%s" % (name, ok))
    if isinstance(det, list):
        for d in det:
            print("   -", json.dumps(d, ensure_ascii=False)[:400])
    else:
        print("   ", json.dumps(det, ensure_ascii=False)[:400])
print("\ntotals:", json.dumps(res.get("totals"), ensure_ascii=False))
