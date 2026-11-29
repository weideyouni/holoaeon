import json
reg=json.load(open("data/claims_registry.json",encoding="utf-8"))
for pin in reg.get("regulation_pins") or []:
    print("###", pin.get("id"), "| version=", pin.get("version"), "| runtime_value=", pin.get("runtime_value"), "| role=", pin.get("runtime_role"))
    print("   runtime_pointer=", pin.get("runtime_pointer"))
    print("   source_pointer=", pin.get("source_pointer"), "sha16=", pin.get("source_sha16"))
    print("   claim_sites=", pin.get("claim_sites"))
    print("   chain=", [(c.get("version"),c.get("role")) for c in (pin.get("version_chain") or [])])
