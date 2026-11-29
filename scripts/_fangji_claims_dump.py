import json
reg=json.load(open("data/claims_registry.json",encoding="utf-8"))
print("== doc_claims ==")
for it in reg.get("doc_claims") or []:
    print("-", it.get("id"), "| kind=", it.get("kind"), "| readback=", it.get("readback"), "| expected_from=", it.get("expected_from"), "| as_of_batch=", it.get("as_of_batch"), "| sha16=", it.get("sha16"))
print("== ledger_sources ==")
print(json.dumps(reg.get("ledger_sources"), ensure_ascii=False, indent=1))
print("== ledger_conflicts ids ==")
for e in reg.get("ledger_conflicts") or []:
    print("-", e.get("id"), "| kind=", e.get("kind"), "| keys=", e.get("keys"), "| where=", str(e.get("where"))[:80])
print("== comments/totals ==")
print(json.dumps(reg.get("totals"), ensure_ascii=False))
