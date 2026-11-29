import json,hashlib,re
reg=json.load(open("data/claims_registry.json",encoding="utf-8"))
print("keys=",list(reg.keys()))
print("self_digest=",reg.get("self_digest"))
for v in reg.get("internal_baselines",[]):
    print("BL",v.get("id"),"core_py_count=",v.get("core_py_count"),"at_measure=",v.get("core_py_count_at_measure"),"sha16=",v.get("sha16"))
pins=reg.get("regulation_pins",[])
print("pin type=",type(pins))
phc=[p for p in pins if p.get("id")=="PHC-2025"]
print("PHC=",phc[0].get("source_sha16"),phc[0].get("verified_at")) if phc else print("no PHC")
print("totals=",reg.get("totals"))
def h(p): 
    x=hashlib.sha256(open(p,"rb").read()).hexdigest(); return x[:16],x
print("READMEzh16=",h("README.zh-CN.md")[0])
print("reg16=",h("data/claims_registry.json")[0])
print("spec_sha=",h("holoaeon/spec.py")[1])
print("DOC_VERSION=",re.search(r'DOC_VERSION\s*=\s*"([^"]{1,80})"',open("holoaeon/spec.py",encoding="utf-8").read()).group(1))
