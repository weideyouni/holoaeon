# -*- coding: utf-8 -*-
"""只读：dump tautology_scan 的 7 条 unregistered 明细 + 现有 allowlist 结构。"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from holoaeon import tautology_scan as ts

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rep = ts.scan(ROOT)
print("ok:", rep.get("ok"), "hits_total:", rep.get("hits_total"),
      "allowlisted:", len(rep.get("allowlisted") or []),
      "unregistered:", len(rep.get("unregistered") or []),
      "drift:", len(rep.get("drift") or []), "digest:", rep.get("digest"))
print("\n--- UNREGISTERED RAW ---")
print(json.dumps(rep.get("unregistered"), ensure_ascii=False, indent=1))
print("\n--- ALLOWLIST FILE RAW ---")
al = json.load(open(os.path.join(ROOT, "data", "tautology_allowlist.json"), encoding="utf-8"))
print(json.dumps(al, ensure_ascii=False, indent=1))
