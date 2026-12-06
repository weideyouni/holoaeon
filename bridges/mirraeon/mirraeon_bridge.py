# -*- coding: utf-8 -*-
r"""YUAN-MIRRAEON-BRIDGE/1.0 —— holoaeon 基座对 mirraeon（镜面·全职业数字分身矩阵）的深度耦合桥。

定位
----
holoaeon 是账号唯一基座；mirraeon 是纪元族第四员（士农工商 1639 职业分身矩阵）。
本桥把 mirraeon 的**四条契约**（认知蒸馏四层 / 双脑解耦 / 职业席位四状态 / 数字口径廿一行）
接到基座可调用面，并给出**只读**的确定性验收回执：

    doctor   仓身份与头对齐（HEAD vs registry 最新 head_YYYYMMDD）
    metrics  口径数字（1639/8/4/4/2/19/1331）从源码回读
    gates    原生闸实测（mirror_ledger.check_batch + mirror_meridian.check_all）
    tests    原生单测实测（unittest discover，子进程）
    route    双脑边界闸三分流（pass/reject/dowgrade/human）——供基座调用
    contract 耦合契约（读写权限、权威序、边界）

纪律（与基座一致）
----
* 纯标准库；气隙可运行；不联网。
* **对 mirraeon 只读**：本桥不写、不提交、不推送对端仓；不落任何对端文件。
* 数字一律回读，不凭叙述；FAIL 即 FAIL，不降级。
* 密令：潮起开门，潮落闭嘴。署名：桃花庵出品。

用法（cwd 任意；PowerShell 7 / python 3.13）
----
    python F:\doubaowork\holoaeon\bridges\mirraeon\mirraeon_bridge.py doctor
    python F:\doubaowork\holoaeon\bridges\mirraeon\mirraeon_bridge.py gates --json
    python F:\doubaowork\holoaeon\bridges\mirraeon\mirraeon_bridge.py all --write
"""
import argparse
import importlib
import json
import os
import subprocess
import sys
from datetime import datetime

SCHEMA = "YUAN-MIRRAEON-BRIDGE/1.0"
SEAL = "潮起开门，潮落闭嘴"
SIGNATURE = "桃花庵出品"

MIRRAEON_ROOT = os.path.abspath(os.environ.get("MIRRAEON_ROOT", r"F:\doubaowork\mirraeon"))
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
    """"registry 最新 head_YYYYMMDD" 单一口径（与 loader 同规则）。"""
    reg = json.load(open(REGISTRY, encoding="utf-8"))
    proj = next((p for p in reg.get("projects", []) if p.get("id") == repo_id), None)
    if not proj:
        return None, None
    keys = sorted([k for k in proj.keys() if k.startswith("head_") and len(k) == len("head_20260101")])
    key = keys[-1] if keys else None
    return (proj.get(key) if key else None), key


def _import_mirraeon():
    if MIRRAEON_ROOT not in sys.path:
        sys.path.insert(0, MIRRAEON_ROOT)
    return (importlib.import_module("mirraeon.mirror_core"),
            importlib.import_module("mirraeon.mirror_meridian"),
            importlib.import_module("mirraeon.mirror_ledger"),
            importlib.import_module("mirraeon.brain_gate"))


class _repo_cwd(object):
    """对端闸读 data/ 相对路径，必须在对端仓根执行；退出即复原，不留痕。"""

    def __enter__(self):
        self._old = os.getcwd()
        os.chdir(MIRRAEON_ROOT)
        return MIRRAEON_ROOT

    def __exit__(self, *exc):
        os.chdir(self._old)
        return False


def doctor():
    entry = os.path.join(MIRRAEON_ROOT, "PROJECT_ENTRY.json")
    pkg = os.path.join(MIRRAEON_ROOT, "mirraeon", "__init__.py")
    head = git_head(MIRRAEON_ROOT) if os.path.isdir(MIRRAEON_ROOT) else None
    expected, key = _latest_reg_head("mirraeon")
    dirty = git_dirty(MIRRAEON_ROOT) if head else None
    info = {}
    if os.path.isfile(entry):
        raw = json.load(open(entry, encoding="utf-8"))
        info = {"project": raw.get("project"), "version": raw.get("version"),
                "batch": raw.get("batch"), "root_head": raw.get("head"),
                "head_lag": raw.get("head_lag"),
                "repo_head": raw.get("repo", {}).get("head"),
                "open_source": raw.get("open_source")
                or raw.get("repo", {}).get("open_source")}
    ok = bool(os.path.isdir(MIRRAEON_ROOT) and os.path.isfile(pkg) and os.path.isfile(entry)
              and head and head == expected)
    return {
        "schema": SCHEMA, "check": "doctor", "ok": ok,
        "root": MIRRAEON_ROOT, "repo_exists": os.path.isdir(MIRRAEON_ROOT),
        "package_exists": os.path.isfile(pkg), "entry_exists": os.path.isfile(entry),
        "head": head, "head_expected": expected, "head_key": key, "head_match": head == expected,
        "working_tree_clean": (dirty == []) if dirty is not None else None,
        "entry_readback": info,
    }


def metrics():
    core, _, _, _ = _import_mirraeon()
    ents = core.build_entities()
    return {
        "schema": SCHEMA, "check": "metrics", "ok": True,
        "repo_name": core.REPO_NAME, "repo_cn": core.REPO_CN, "version": core.VERSION,
        "profession_total": core.PROFESSION_TOTAL,
        "eight_categories": len(core.EIGHT_CATEGORIES),
        "four_realms": len(core.FOUR_REALMS),
        "cog_layers": len(core.COG_LAYERS),
        "dual_brain": len(core.DUAL_BRAIN),
        "mirror_entities": len(ents),
        "mirror_grid": core.MIRROR_GRID,
        "grid_map_nonempty": len(core.grid_map(ents)),
        "profession_status": core.PROFESSION_STATUS,
        "guard_layers": core.GUARD_LAYERS,
    }


def gates():
    core, meridian, ledger, brain = _import_mirraeon()
    with _repo_cwd():
        batch = ledger.check_batch()
        allv = meridian.check_all()
        corev = core.check_mirror()
        brainv = brain.check_brain_gate() if hasattr(brain, "check_brain_gate") else None
    parts = batch.get("parts", {})
    return {
        "schema": SCHEMA, "check": "gates",
        "ok": (batch.get("verdict") == "PASS") and (allv.get("verdict") == "PASS"),
        "batch": {"batch": batch.get("batch"), "total": batch.get("total"),
                  "passed": batch.get("passed"), "failed": batch.get("failed"),
                  "verdict": batch.get("verdict")},
        "parts": {k: {"total": v.get("total"), "passed": v.get("passed"),
                      "verdict": v.get("verdict")} for k, v in parts.items()},
        "meridian_all": {"batch": allv.get("batch"), "total": allv.get("total"),
                         "passed": allv.get("passed"), "failed": allv.get("failed"),
                         "verdict": allv.get("verdict"),
                         "parts": allv.get("parts")},
        "brain_gate_native": (brainv.get("verdict") if isinstance(brainv, dict) else brainv),
        "core_native": corev.get("verdict"),
    }


def tests():
    out = _run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-q"],
               cwd=MIRRAEON_ROOT, timeout=600)
    tail = (out.stderr or out.stdout or "").strip().splitlines()
    ran = ok = None
    for ln in tail:
        if ln.startswith("Ran ") and " test" in ln:
            ran = ln
        if ln.strip() == "OK":
            ok = True
    return {"schema": SCHEMA, "check": "tests", "ok": (out.returncode == 0 and bool(ok)),
            "rc": out.returncode, "ran": ran, "ok_line": bool(ok), "tail": tail[-2:]}


def route(action, boundary_verdict):
    """双脑解耦：Agent 动作必须过边界层复核才入账。供基座调用，只读内存态。"""
    _, _, _, brain = _import_mirraeon()
    verdict = brain.route(dict(action or {}), boundary_verdict)
    return {"schema": SCHEMA, "check": "route", "ok": True, "verdict": verdict,
            "legal": sorted(brain.LEGAL_VERDICTS),
            "note": "审计行为内存态（对端设计如此：brain_gate.audit_log 仅本进程）"}


def contract():
    raw = json.load(open(CONTRACT, encoding="utf-8")) if os.path.isfile(CONTRACT) else None
    return {"schema": SCHEMA, "check": "contract", "ok": bool(raw), "contract": raw}


def aggregate(write=False):
    d = doctor()
    m = metrics()
    g = gates()
    t = tests()
    verdict = "PASS" if all(x.get("ok") for x in (d, m, g, t)) else "FAIL"
    receipt = {
        "schema": "YUAN-MIRRAEON-COUPLING-RECEIPT/1.0",
        "as_of": datetime.now().strftime("%Y-%m-%dT%H:%M:%S"),
        "base": "holoaeon", "sibling": "mirraeon",
        "verdict": verdict,
        "doctor": d, "metrics": m, "gates": g, "tests": t,
        "boundary": "read-only toward mirraeon（不写/不提交/不推送对端仓）",
        "seal": SEAL, "signature": SIGNATURE,
    }
    path = None
    if write:
        os.makedirs(RECEIPT_DIR, exist_ok=True)
        path = os.path.join(RECEIPT_DIR, "mirraeon_coupling_%s.json" % datetime.now().strftime("%Y%m%d"))
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            json.dump(receipt, f, ensure_ascii=False, indent=2)
            f.write("\n")
        receipt["receipt_path"] = path
    return receipt, path


def main(argv=None):
    ap = argparse.ArgumentParser(description="holoaeon × mirraeon 深度耦合桥")
    ap.add_argument("cmd", choices=["doctor", "metrics", "gates", "tests", "route",
                                    "contract", "all"])
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--write", action="store_true", help="仅 all：写 reports/mirraeon_coupling_YYYYMMDD.json")
    ap.add_argument("--action", default="{}", help="route：动作 JSON")
    ap.add_argument("--verdict", default="pass", help="route：边界层结论 pass/reject/downgrade/human")
    ns = ap.parse_args(argv)

    if ns.cmd == "doctor":
        r = doctor()
    elif ns.cmd == "metrics":
        r = metrics()
    elif ns.cmd == "gates":
        r = gates()
    elif ns.cmd == "tests":
        r = tests()
    elif ns.cmd == "route":
        r = route(json.loads(ns.action), ns.verdict)
    elif ns.cmd == "contract":
        r = contract()
    else:
        r, path = aggregate(write=ns.write)
        if not ns.json:
            print("[MIRRAEON] %s  base=holoaeon sibling=mirraeon" % r["verdict"])
            print("[doctor] head=%s expected=%s match=%s" % (
                (r["doctor"]["head"] or "None")[:8], (r["doctor"]["head_expected"] or "None")[:8],
                r["doctor"]["head_match"]))
            print("[metrics] professions=%s categories=%s realms=%s entities=%s grid=%s" % (
                r["metrics"]["profession_total"], r["metrics"]["eight_categories"],
                r["metrics"]["four_realms"], r["metrics"]["mirror_entities"],
                r["metrics"]["mirror_grid"]))
            print("[gates] batch=%s/%s %s | meridian=%s" % (
                r["gates"]["batch"]["passed"], r["gates"]["batch"]["total"],
                r["gates"]["batch"]["verdict"], r["gates"]["meridian_all"]["verdict"]))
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
