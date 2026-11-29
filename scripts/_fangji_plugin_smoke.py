# -*- coding: utf-8 -*-
"""fangji_speedlook 插件在 holoaeon 内深度耦合冒烟（只读内核、不写白账）。

步骤：
 1) import holoaeon.packs → 验证 EXTRA_PACK_REGISTRY / EXTRA_PACK_ORDER 含新键；
 2) get_extra_pack("fangji_speedlook") → 验 host_mode 切到 holoaeon；
 3) Kernel() + pack.install(kernel) → 验 12 技能真登记、0 角色不建 agent；
 4) 通过 kernel 技能表实调 3 个技能（speedlook / cell / port）；
 5) 全 EXTRA_PACK_ORDER 遍历 install（frontend_adapter 同口径）不炸。
输出 JSON 回执到 reports/fangji_plugin_smoke.json。
"""
from __future__ import annotations

import io
import json
import os
import sys
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

OUT = os.path.join(ROOT, "reports", "fangji_plugin_smoke.json")
checks = []


def add(cid, name, ok, detail=None):
    checks.append({"id": cid, "name": name, "ok": bool(ok), "detail": detail or {}})


def main():
    result = {"schema": "FANGJI-PLUGIN-SMOKE/1.0", "checks": checks}
    try:
        from holoaeon.packs import (
            EXTRA_PACK_ORDER,
            EXTRA_PACK_REGISTRY,
            all_extra_packs,
            get_extra_pack,
        )

        add("K1", "EXTRA_PACK_ORDER 含 fangji_speedlook 且末位",
            "fangji_speedlook" in EXTRA_PACK_ORDER
            and EXTRA_PACK_ORDER[-1] == "fangji_speedlook",
            {"len": len(EXTRA_PACK_ORDER), "last": EXTRA_PACK_ORDER[-1]})

        add("K2", "EXTRA_PACK_REGISTRY 键数 == EXTRA_PACK_ORDER 长度",
            len(EXTRA_PACK_REGISTRY) == len(EXTRA_PACK_ORDER),
            {"registry": len(EXTRA_PACK_REGISTRY), "order": len(EXTRA_PACK_ORDER)})

        pack = get_extra_pack("fangji_speedlook")
        mod = sys.modules.get(pack.__class__.__module__)
        host = getattr(mod, "HOST_MODE", "?")
        add("K3", "装包后双模导入判为 holoaeon 宿主", host == "holoaeon", {"host_mode": host})

        desc = pack.describe()
        add("K4", "describe() 四键齐备且技能 12",
            set(desc) >= {"key", "name", "description", "skills", "roles", "workflows"}
            and len(desc["skills"]) == 12 and desc["roles"] == [] and desc["workflows"] == [],
            {"key": desc["key"], "skills": len(desc["skills"]),
             "roles": len(desc["roles"]), "workflows": len(desc["workflows"])})

        from holoaeon.kernel import Kernel
        k = Kernel()
        pre_agents, pre_skills = len(k.agents), len(k.skills.all() if hasattr(k.skills, "all") else [])
        rep = pack.install(k)
        post_agents, post_skills = len(k.agents), len(k.skills.all() if hasattr(k.skills, "all") else [])
        add("K5", "install 回执三键且 skills=12 / agents=0",
            len(rep.get("skills") or []) == 12 and len(rep.get("agents") or []) == 0
            and set(rep) >= {"pack", "skills", "agents", "workflows"},
            {"report": {kk: (len(rep[kk]) if isinstance(rep[kk], list) else rep[kk])
                        for kk in ("pack", "skills", "agents", "workflows") if kk in rep}})
        add("K6", "内核技能表真增 12、agent 数不变",
            post_skills - pre_skills == 12 and post_agents == pre_agents,
            {"skills": [pre_skills, post_skills], "agents": [pre_agents, post_agents]})

        # 4) 经内核技能表实调
        calls = {}
        for sk in ("fangji_speedlook", "fangji_cell", "fangji_port"):
            fn = k.skills.get(sk) if hasattr(k.skills, "get") else None
            if fn is None:
                calls[sk] = {"found": False}
                continue
            try:
                if sk == "fangji_speedlook":
                    out = fn.run("发热恶寒 无汗 身痛")
                elif sk == "fangji_cell":
                    out = fn.run(1, 1)
                else:
                    out = fn.run("inproc", "fangji_digest", {})
                calls[sk] = {"found": True, "ok": bool(out.get("ok")),
                             "schema": out.get("schema")}
            except Exception as exc:  # noqa: BLE001
                calls[sk] = {"found": True, "ok": False, "err": f"{type(exc).__name__}: {exc}"}
        add("K7", "内核内实调 3 技能全通", all(v.get("ok") for v in calls.values()),
            {"calls": calls})

        # 5) 全扩展包遍历 install（frontend_adapter 同口径）
        bad = []
        k2 = Kernel()
        for key in EXTRA_PACK_ORDER:
            try:
                get_extra_pack(key).install(k2)
            except Exception as exc:  # noqa: BLE001
                bad.append({"key": key, "err": f"{type(exc).__name__}: {exc}"})
        add("K8", "全 EXTRA_PACK_ORDER 逐个 install 不炸", not bad,
            {"count": len(EXTRA_PACK_ORDER), "failed": bad})

        add("K9", "all_extra_packs() 可实例化全部",
            len(all_extra_packs()) == len(EXTRA_PACK_ORDER),
            {"count": len(all_extra_packs())})

        result["verdict"] = "PASS" if all(c["ok"] for c in checks) else "FAIL"
        result["failed"] = [c["id"] for c in checks if not c["ok"]]
    except Exception:  # noqa: BLE001
        result["verdict"] = "ERROR"
        result["failed"] = [c["id"] for c in checks if not c["ok"]]
        result["traceback"] = traceback.format_exc()

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with io.open(OUT, "w", encoding="utf-8") as fh:
        fh.write(json.dumps(result, ensure_ascii=False, indent=2))
    print("verdict=%s passed=%d/%d failed=%s" % (
        result.get("verdict"), sum(1 for c in checks if c["ok"]), len(checks),
        result.get("failed")))
    return 0 if result.get("verdict") == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
