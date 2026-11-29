# -*- coding: utf-8 -*-
"""只读诊断：dump claims_registry 的 doc_claims / internal_baselines 紧凑视图。"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
REG = os.path.join(ROOT, "data", "claims_registry.json")

with open(REG, encoding="utf-8") as f:
    reg = json.load(f)

print("TOP KEYS:", list(reg.keys()))
print("self_digest:", reg.get("self_digest"))
print("totals:", reg.get("totals"))
print()

print("== internal_baselines ==")
for b in reg.get("internal_baselines", []):
    print(" id=%s path=%s sha16=%s measured_at=%s core_py=%s at_measure=%s stale=%s age=%s tier=%s" % (
        b.get("id"), b.get("path") or b.get("file"), b.get("sha16"), b.get("measured_at"),
        b.get("core_py_count"), b.get("core_py_count_at_measure"),
        b.get("stale_if_core_py_count_changes"), b.get("max_age_days"), b.get("risk_tier")))
print()

print("== doc_claims (%d) ==" % len(reg.get("doc_claims", [])))
for c in reg.get("doc_claims", []):
    print(" ---")
    print(json.dumps(c, ensure_ascii=False, indent=1)[:1400])
print()

print("== regulation_pins ids ==")
for p in reg.get("regulation_pins", []):
    print(" id=%s sha16=%s verified_at=%s status=%s version=%s" % (
        p.get("id"), p.get("source_sha16"), p.get("verified_at"), p.get("status"), p.get("version")))
print()

print("== ledger_sources ==")
print(json.dumps(reg.get("ledger_sources"), ensure_ascii=False, indent=1)[:2000])
print()
print("== coverage ==")
print(json.dumps(reg.get("coverage"), ensure_ascii=False, indent=1)[:3000])
