# -*- coding: utf-8 -*-
"""V104 收口前只读取证：py 计数 / sums 计数 / README 关键行 / registry 关键值。"""
import json
import os
import re
import subprocess
import sys

ROOT = r"F:\doubaowork\holoaeon"
sys.path.insert(0, ROOT)

from holoaeon import claims_gate as cg  # noqa: E402

c = cg._ctx(ROOT)
print("py_recursive =", cg._count_py(ROOT, True))
print("py_top       =", cg._count_py(ROOT, False))
print("sums_entries =", cg._sums_entries(ROOT))
print("spec_doc_version =", cg._spec_doc_version(ROOT))
print("readme.zh.tests_badge =", cg.readback({"readback": "readme.zh.tests_badge"}, c))
print("readme.en.tests_badge =", cg.readback({"readback": "readme.en.tests_badge"}, c))
print("readme.zh.acceptance_main =", cg.readback({"readback": "readme.zh.acceptance_main"}, c))
print("readme.en.acceptance_main =", cg.readback({"readback": "readme.en.acceptance_main"}, c))
print("readme.zh.gate_unittest =", cg.readback({"readback": "readme.zh.gate_unittest"}, c))
print("readme.zh.gate_redline =", cg.readback({"readback": "readme.zh.gate_redline"}, c))
print("readme.zh.checklist_entries =", cg.readback({"readback": "readme.zh.checklist_entries"}, c))

reg = json.load(open(os.path.join(ROOT, "data", "claims_registry.json"), encoding="utf-8"))
print("\n== ledger_sources ==")
for k, v in (reg.get("ledger_sources") or {}).items():
    print(k, "|", v.get("observed"), "|", v.get("observed_note") or v.get("caliber_note") or "")
print("\nself_digest in file =", reg.get("self_digest"))
print("recomputed self_digest =", cg.self_digest({k: v for k, v in reg.items() if k != "self_digest"}))
print("totals =", reg.get("totals"))

print("\n== README lines with 2415 / 423 / redline ==")
for name in ("README.zh-CN.md", "README.md"):
    p = os.path.join(ROOT, name)
    txt = open(p, encoding="utf-8").read().splitlines()
    print("---", name, "lines:", len(txt))
    for i, ln in enumerate(txt):
        if ("2415" in ln or "423" in ln or "redline" in ln or "manifest 363" in ln
                or "363 entries" in ln or "2447" in ln or "2177" in ln):
            print(i + 1, "|", ln.strip()[:400])
