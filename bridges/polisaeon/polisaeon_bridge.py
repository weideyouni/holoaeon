# -*- coding: utf-8 -*-
r"""YUAN-POLISAEON-BRIDGE/1.0 —— holoaeon 基座对 polisaeon（智慧城邦矩阵 PA）的深度耦合桥。

定位
----
holoaeon 是账号唯一基座；polisaeon 是纪元族同族分支（πόλις 城邦 + aeon 纪元，
与 holoaeon / longaeon / mirraeon 同族）。本桥把 polisaeon 的**五条契约面**
（身份登记 / 口径数字 / 原生闸实测 / 原生单测 / 耦合契约）接到基座可调用面，
并给出**只读**的确定性验收回执：

    doctor   仓身份与头对齐（HEAD vs registry 最新 head_YYYYMMDD）
    metrics  口径数字（84 席 / 111 实体 / 15 厅 / 6 链 / 3 批 / 5 簇 / 12 P0 / 1331 格）从源码回读
    gates    原生闸实测（polis_core / flower_seed / polis_meridian / city_tensor /
             scene_graph / voxel_cube / bayes_modules / bayes_kernel）
    tests    原生单测实测（unittest discover，子进程）
    contract 耦合契约（读写权限、权威序、边界）

纪律（与基座一致）
----
* 纯标准库；气隙可运行；不联网。
* **对 polisaeon 只读**：本桥不写、不提交、不推送对端仓；不落任何对端文件。
* 数字一律回读，不凭叙述；FAIL 即 FAIL，不降级。
* 密令：潮起开门，潮落闭嘴。署名：桃花庵出品。

用法（cwd 任意；PowerShell 7 / python 3.13）
----
    python F:\doubaowork\holoaeon\bridges\polisaeon\polisaeon_bridge.py doctor
    python F:\doubaowork\holoaeon\bridges\polisaeon\polisaeon_bridge.py gates --json
    python F:\doubaowork\holoaeon\bridges\polisaeon\polisaeon_bridge.py all --write
"""
import argparse
import importlib
import json
import os
import subprocess
import sys
from datetime import datetime

SCHEMA = "YUAN-POLISAEON-BRIDGE/1.0"
SEAL = "潮起开门，潮落闭嘴"
SIGNATURE = "桃花庵出品"

POLIS_ROOT = os.path.abspath(os.environ.get("POLISAEON_ROOT", r"F:\doubaowork\polisaeon"))
BASE_ROOT = os.path.abspath(os.environ.get("HOLOAEON_ROOT", r"F:\doubaowork\holoaeon"))
REGISTRY = os.path.abspath(os.environ.get(
    "HOLOAEON_REGISTRY", r"F:\doubaowork\holoaeon_memory\project_registry.json"))
RECEIPT_DIR = os.path.join(BASE_ROOT, "reports")
CONTRACT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "COUPLING_CONTRACT.json")


def _git_exe():
    env = os.environ.get("GIT_EXE")
    if env and os.path.isfile(env):
        return env
    import shutil
    found = shutil.which("git")
    if found:
        return found
    for cand in (r"C:\Program Files\Git\cmd\git.exe", r"C:\Program Files\Git\bin\git.exe"):
        if os.path.isfile(cand):
            return cand
    return "git"


def _run(cmd, cwd=None, timeout=300):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True,
                          encoding="utf-8", timeout=timeout)


def git_head(root):
    out = _run([_git_exe(), "rev-parse", "HEAD"], cwd=root, timeout=30)
    return (out.stdout or "").strip() if out.returncode == 0 else None


def git_dirty(root):
    out = _run([_git_exe(), "status", "--porcelain"], cwd=root, timeout=60)
    if out.returncode != 0:
        return None
    return [ln for ln in (out.stdout or "").splitlines() if ln.strip()]


def _latest_reg_head(repo_id):
    """registry 最新 head_YYYYMMDD 单一口径（与 loader 同规则）。"""
    with open(REGISTRY, encoding="utf-8") as f:
        reg = json.load(f)
    proj = next((p for p in reg.get("projects", []) if p.get("id") == repo_id), None)
    if not proj:
        return None, None
    keys = sorted([k for k in proj.keys() if k.startswith("head_") and len(k) == len("head_20260101")])
    key = keys[-1] if keys else None
    return (proj.get(key) if key else None), key


def _import_polis():
    if POLIS_ROOT not in sys.path:
        sys.path.insert(0, POLIS_ROOT)
    if BASE_ROOT not in sys.path:
        sys.path.insert(0, BASE_ROOT)
    return {
        "core": importlib.import_module("polisaeon.polis_core"),
        "meridian": importlib.import_module("polisaeon.polis_meridian"),
        "flower": importlib.import_module("polisaeon.flower_seed"),
        "ct": importlib.import_module("polisaeon.city_tensor"),
        "sg": importlib.import_module("polisaeon.scene_graph"),
        "vc": importlib.import_module("polisaeon.voxel_cube"),
        "bm": importlib.import_module("polisaeon.bayes_modules"),
        "bk": importlib.import_module("polisaeon.bayes_kernel"),
    }


class _repo_cwd(object):
    """对端闸读 data/ 相对路径，必须在对端仓根执行；退出即复原，不留痕。"""

    def __enter__(self):
        self._old = os.getcwd()
        os.chdir(POLIS_ROOT)
        return POLIS_ROOT

    def __exit__(self, *exc):
        os.chdir(self._old)
        return False


def doctor():
    entry = os.path.join(POLIS_ROOT, "data", "PROJECT_ENTRY_POLISAEON.json")
    fallback = os.path.join(POLIS_ROOT, "README.md")
    pkg = os.path.join(POLIS_ROOT, "polisaeon", "__init__.py")
    head = git_head(POLIS_ROOT) if os.path.isdir(POLIS_ROOT) else None
    expected, key = _latest_reg_head("polisaeon")
    dirty = git_dirty(POLIS_ROOT) if head else None
    info = {}
    entry_path = entry if os.path.isfile(entry) else fallback
    if os.path.isfile(entry_path) and entry_path.endswith(".json"):
        with open(entry_path, encoding="utf-8") as f:
            raw = json.load(f)
        info = {"project": raw.get("project"), "project_cn": raw.get("project_cn"),
                "version": raw.get("version"), "batch": raw.get("batch"),
                "series": raw.get("series"), "open_source": raw.get("open_source"),
                "relation": raw.get("relation", {}).get("base")}
    ok = bool(os.path.isdir(POLIS_ROOT) and os.path.isfile(pkg) and os.path.isfile(entry_path)
              and head and head == expected)
    return {
        "schema": SCHEMA, "check": "doctor", "ok": ok,
        "root": POLIS_ROOT, "repo_exists": os.path.isdir(POLIS_ROOT),
        "package_exists": os.path.isfile(pkg),
        "entry_exists": os.path.isfile(entry_path), "entry_path": entry_path,
        "head": head, "head_expected": expected, "head_key": key, "head_match": head == expected,
        "working_tree_clean": (dirty == []) if dirty is not None else None,
        "entry_readback": info,
    }


def metrics():
    m = _import_polis()
    core = m["core"]
    ents = core.build_entities()
    halls = core.build_halls()
    seats = core.build_seats()
    frags = m["meridian"].export_fragments()
    return {
        "schema": SCHEMA, "check": "metrics", "ok": True,
        "repo_name": core.REPO_NAME, "repo_cn": core.REPO_CN, "version": core.VERSION,
        "axes": [{"code": a["code"], "name": a["name"], "seats": a["seats"],
                   "prefix": a["prefix"]} for a in core.AXES],
        "total_seats": core.TOTAL_SEATS,
        "chains": len(core.CHAINS), "batches": len(core.BATCHES),
        "clusters": len(core.CLUSTERS), "p0_count": core.P0_COUNT,
        "polis_grid": core.POLIS_GRID,
        "entities": len(ents), "halls": len(halls), "seats": len(seats),
        "fragments": len(frags),
    }


def _verdict(v):
    return v.get("verdict") if isinstance(v, dict) else v


def gates():
    m = _import_polis()
    with _repo_cwd():
        corev = m["core"].check_polis()
        flowerv = m["flower"].check_flower()
        allv = m["meridian"].check_all()
        ctv = m["ct"].check_city_tensor()
        sgv = m["sg"].check_scene_graph()
        vcv = m["vc"].check_voxel_cube()
        bmv = m["bm"].check_bayes_modules()
        bkv = m["bk"].check_bayes_kernel()
    native = {
        "polis_core": corev, "flower_seed": flowerv, "city_tensor": ctv,
        "scene_graph": sgv, "voxel_cube": vcv,
        "bayes_modules": bmv, "bayes_kernel": bkv,
    }
    gate_rows = {k: {"total": v.get("total"), "passed": v.get("passed"),
                     "failed": v.get("failed"), "verdict": _verdict(v)}
                 for k, v in native.items()}
    meridian_parts = allv.get("parts", {})
    gate_rows["meridian_all"] = {"total": allv.get("total"), "passed": allv.get("passed"),
                                  "failed": allv.get("failed"), "verdict": _verdict(allv)}
    ok = all(r.get("verdict") == "PASS" for r in gate_rows.values())
    return {
        "schema": SCHEMA, "check": "gates", "ok": ok,
        "gate_rows": gate_rows,
        "meridian_all": {"batch": allv.get("batch"), "total": allv.get("total"),
                         "passed": allv.get("passed"), "failed": allv.get("failed"),
                         "verdict": _verdict(allv), "parts": meridian_parts},
    }


def tests():
    out = _run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-q"],
               cwd=POLIS_ROOT, timeout=600)
    tail = (out.stderr or out.stdout or "").strip().splitlines()
    ran = ok = None
    for ln in tail:
        if ln.startswith("Ran ") and " test" in ln:
            ran = ln
        if ln.strip() == "OK":
            ok = True
    return {"schema": SCHEMA, "check": "tests", "ok": (out.returncode == 0 and bool(ok)),
            "rc": out.returncode, "ran": ran, "ok_line": bool(ok), "tail": tail[-2:]}


def contract():
    raw = None
    if os.path.isfile(CONTRACT):
        with open(CONTRACT, encoding="utf-8") as f:
            raw = json.load(f)
    return {"schema": SCHEMA, "check": "contract", "ok": bool(raw), "contract": raw}


def aggregate(write=False):
    d = doctor()
    m = metrics()
    g = gates()
    t = tests()
    verdict = "PASS" if all(x.get("ok") for x in (d, m, g, t)) else "FAIL"
    receipt = {
        "schema": "YUAN-POLISAEON-COUPLING-RECEIPT/1.0",
        "as_of": datetime.now().strftime("%Y-%m-%dT%H:%M:%S"),
        "base": "holoaeon", "sibling": "polisaeon",
        "verdict": verdict,
        "doctor": d, "metrics": m, "gates": g, "tests": t,
        "boundary": "read-only toward polisaeon（不写/不提交/不推送对端仓）",
        "seal": SEAL, "signature": SIGNATURE,
    }
    path = None
    if write:
        os.makedirs(RECEIPT_DIR, exist_ok=True)
        path = os.path.join(RECEIPT_DIR, "polisaeon_coupling_%s.json" % datetime.now().strftime("%Y%m%d"))
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            json.dump(receipt, f, ensure_ascii=False, indent=2)
            f.write("\n")
        receipt["receipt_path"] = path
    return receipt, path


def main(argv=None):
    ap = argparse.ArgumentParser(description="holoaeon × polisaeon 深度耦合桥")
    ap.add_argument("cmd", choices=["doctor", "metrics", "gates", "tests", "contract", "all"])
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--write", action="store_true", help="仅 all：写 reports/polisaeon_coupling_YYYYMMDD.json")
    ns = ap.parse_args(argv)

    if ns.cmd == "doctor":
        r = doctor()
    elif ns.cmd == "metrics":
        r = metrics()
    elif ns.cmd == "gates":
        r = gates()
    elif ns.cmd == "tests":
        r = tests()
    elif ns.cmd == "contract":
        r = contract()
    else:
        r, path = aggregate(write=ns.write)
        if not ns.json:
            print("[POLISAEON] %s  base=holoaeon sibling=polisaeon" % r["verdict"])
            print("[doctor] head=%s expected=%s match=%s" % (
                (r["doctor"]["head"] or "None")[:8], (r["doctor"]["head_expected"] or "None")[:8],
                r["doctor"]["head_match"]))
            print("[metrics] seats=%s entities=%s halls=%s chains=%s clusters=%s grid=%s" % (
                r["metrics"]["total_seats"], r["metrics"]["entities"],
                r["metrics"]["halls"], r["metrics"]["chains"],
                r["metrics"]["clusters"], r["metrics"]["polis_grid"]))
            print("[gates] meridian=%s/%s %s" % (
                r["gates"]["meridian_all"]["passed"], r["gates"]["meridian_all"]["total"],
                r["gates"]["meridian_all"]["verdict"]))
            print("[tests] %s %s" % (r["tests"].get("ran"), "OK" if r["tests"]["ok_line"] else "FAIL"))
            if path:
                print("[receipt] %s bytes=%d" % (path, os.path.getsize(path)))
        else:
            print(json.dumps(r, ensure_ascii=False, indent=2))
        return 0 if r["verdict"] == "PASS" else 2

    if ns.json:
        print(json.dumps(r, ensure_ascii=False, indent=2))
    else:
        print(json.dumps(r, ensure_ascii=False, indent=1))
    return 0 if r.get("ok") else 2


if __name__ == "__main__":
    sys.exit(main())
