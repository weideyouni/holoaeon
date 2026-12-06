# -*- coding: utf-8 -*-
"""legion_status.py · 66/133 军团只读状态读数（HoloAeon 旁挂，零改对端）

定位：为 holoaeon_boot 之外提供"军团层"现状读数——66 科学轴、83 工程轴、
140 主账（133 person + 7 team）、133 席位桥、四闸（dispatch/bridge/seat/
ledger）、以及"步位可达 vs 不可达"的诚实缺口。

口径铁律：
- 只读：不 import 任何写函数、不落盘对端、不 dispatch/advance。
- 可达性 = 直接调 legion_dispatch.reachability()（单一真源，零漂移）；
  十位步位路由按 `_match_track` 分段匹配：单值等值命中、复合 track
  （"S4;E1;E-cross"）按段命中、"E*" 只命中纯工程轴（不含复合轴）、
  "*" 全员通配。任一命中即算可达 → 并集 133/133。
- team 为索引节点：140 主账 7 team 不进席位桥（MR-V6 纪律）。
- 现状：十位路由在册、133/133 步位可达（S1..S8 66 + 纯 E 67 + 横切 133），
  复合轴 9 席由 S4/S5 段承接（不再沉睡）、无重复无遗漏。
  演示口径仍为每步前三席（上限 3×10=30）。
  对外仍只可表述"路由在册、可达 133/133"，禁止复述"统领 133 军团运行"。

CLI:
  python legion_status.py            # 人读摘要
  python legion_status.py json       # 全量 JSON
  python legion_status.py check      # 不变量自检（rc0=PASS / rc1=FAIL）
  python legion_status.py write      # 写回执到 holoaeon/reports/legion_status_YYYYMMDD.json
"""

import csv
import datetime
import json
import os
import sys

SCHEMA = "YUAN-MIRRAEON-LEGION-STATUS/1.0"
SEAL = "潮起开门，潮落闭嘴"
REPO = r"F:\doubaowork\mirraeon"
BASE = r"F:\doubaowork"
REPORT_DIR = os.path.join(BASE, "holoaeon", "reports")
DATA = os.path.join(REPO, "data")

MASTER = "legion_master.csv"
SCI66 = "legion.csv"
ENG83 = "legion_engineering.csv"


def _rows(fn):
    with open(os.path.join(DATA, fn), newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def _dist(rows, key):
    out = {}
    for r in rows:
        out[r.get(key, "")] = out.get(r.get(key, ""), 0) + 1
    return dict(sorted(out.items(), key=lambda kv: (-kv[1], kv[0])))


def _head_track(track):
    return (track or "").split(";")[0].strip()


def _load_mirraeon():
    if REPO not in sys.path:
        sys.path.insert(0, REPO)
    cwd = os.getcwd()
    os.chdir(REPO)
    try:
        from mirraeon import (legion_dispatch, legion_slot_bridge,
                              seat_match, ledger_legion)
        return legion_dispatch, legion_slot_bridge, seat_match, ledger_legion
    finally:
        os.chdir(cwd)


def _gates(mods):
    legion_dispatch, legion_slot_bridge, seat_match, ledger_legion = mods
    cwd = os.getcwd()
    os.chdir(REPO)
    try:
        d = legion_dispatch.check_dispatch()
        b = legion_slot_bridge.check_bridge()
        s = seat_match.check_seat_match()
        led = legion_dispatch.dispatch_ledger()
        pilots = legion_slot_bridge.pilot_summary()
    finally:
        os.chdir(cwd)
    return {
        "dispatch": {k: d.get(k) for k in ("schema", "batch", "total",
                                           "passed", "failed", "verdict",
                                           "ledger_count")},
        "bridge": {k: b.get(k) for k in ("schema", "batch", "total",
                                         "passed", "failed", "verdict",
                                         "bridge_count")},
        "seat_match": {k: s.get(k) for k in ("schema", "batch", "total",
                                             "passed", "failed", "verdict")},
        "ledger": {"count": len(led),
                   "states": _dist(led, "state"),
                   "tids": [t["tid"] for t in led],
                   "audited_evidence": [t.get("evidence") for t in led
                                        if t.get("state") == "audited"]},
        "pilots": pilots,
    }


def _reach(ld):
    """可达性（直调对端 legion_dispatch.reachability()，零漂移）。"""
    cwd = os.getcwd()
    os.chdir(REPO)
    try:
        return ld.reachability()
    finally:
        os.chdir(cwd)


def status():
    master = _rows(MASTER)
    sci = _rows(SCI66)
    eng = _rows(ENG83)
    persons = [r for r in master if r["entity_type"] == "person"]
    teams = [r for r in master if r["entity_type"] == "team"]
    mods = _load_mirraeon()
    ld = mods[0]
    step_routing = [{"step": r["step"], "seat": r["seat"],
                     "legion_track": r["legion_track"]}
                    for r in ld.STEP_ROUTING]
    # 可达性单一真源：直调 legion_dispatch.reachability()（_match_track 分段匹配）
    rch = _reach(ld)
    # 复合轴（"S4;E1;E-cross" 等三段式）现由 S4/S5 段承接，单列明示不再计沉睡
    compound = [r for r in persons if ";" in r["track"]]
    cross = [r["name"] for r in master if r.get("cross_note") ==
             "schema_conflict"]

    result = {
        "schema": SCHEMA, "batch": "MR-LOCAL/2026-11-30", "seal": SEAL,
        "repo": REPO,
        "as_of": datetime.datetime.now().isoformat(timespec="seconds"),
        "sci66": {"rows": len(sci), "persons": len(sci),
                  "axis": _dist(sci, "axis"), "domain": _dist(sci, "domain"),
                  "team": _dist(sci, "team"), "track": _dist(sci, "track"),
                  "confidence": _dist(sci, "confidence"),
                  "status": _dist(sci, "status")},
        "eng83": {"rows": len(eng),
                  "persons": sum(1 for r in eng
                                 if r["entity_type"] == "person"),
                  "teams": sum(1 for r in eng if r["entity_type"] == "team"),
                  "track": _dist(eng, "track"),
                  "confidence": _dist(eng, "confidence"),
                  "cross_note": _dist(eng, "cross_note"),
                  "status": _dist(eng, "status")},
        "master140": {"rows": len(master), "persons": len(persons),
                      "teams": len(teams),
                      "axis": _dist(master, "axis"),
                      "domain": _dist(master, "domain"),
                      "team": _dist(master, "team"),
                      "confidence": _dist(master, "confidence"),
                      "cross_note": _dist(master, "cross_note"),
                      "status": _dist(master, "status"),
                      "team_names": [r["name"] for r in teams],
                      "schema_conflict_names": cross},
        "gates": _gates(mods),
        "reachability": {
            "steps": len(step_routing),
            "step_routing": step_routing,
            "match_mode": "segmented（直调 legion_dispatch.reachability()，零漂移）",
            "routable_persons": rch["reachable"],
            "unreachable_persons": rch["unreachable"],
            "total_persons": rch["persons"],
            "coverage_pct": rch["coverage_pct"],
            "ratio": "{}/{}".format(rch["reachable"], rch["persons"]),
            "by_step": rch["by_step"],
            "compound_persons": len(compound),
            "compound_names": [r["name"] + " :: " + r["track"]
                               for r in compound],
            "demo_cap_per_track": 3,
            "demo_cap_total": 3 * len(step_routing),
            "verdict": rch["verdict"],
            "honest_note": "十步路由在册、可达 133/133 ≠ 统领 133 军团运行"
                           "（演示口径每步前三席，上限 {} 席）".format(
                               3 * len(step_routing)),
        },
        "mobilization_level": "",  # 由 _level() 回填
    }
    result["mobilization_level"] = _level(result)
    return result


def _level(r):
    """动员层级：L0 停机 / L1 基座 / L2 登记全员 / L3 派活全员。"""
    g = r["gates"]
    if g["dispatch"]["verdict"] != "PASS" or g["bridge"]["verdict"] != "PASS":
        return "L1"
    if r["reachability"]["routable_persons"] >= r["reachability"]["total_persons"]:
        return "L3"
    return "L2"


def check():
    r = status()
    checks = []

    def add(name, ok, note=""):
        checks.append({"check": name, "ok": bool(ok), "note": note})

    add("sci66_is_66", r["sci66"]["rows"] == 66,
        "科学轴 66 行（{}）".format(r["sci66"]["domain"]))
    add("eng83_is_83", r["eng83"]["rows"] == 83,
        "工程轴 83 行 = {} person + {} team".format(
            r["eng83"]["persons"], r["eng83"]["teams"]))
    add("master_140_133p_7t", r["master140"]["rows"] == 140 and
        r["master140"]["persons"] == 133 and r["master140"]["teams"] == 7,
        "主账 140 = 133 person + 7 team（66+83-9 跨轴重复）")
    add("bridge_133", r["gates"]["bridge"]["bridge_count"] == 133,
        "席位桥 133（team 不进桥）")
    add("dispatch_gate_pass", r["gates"]["dispatch"]["verdict"] == "PASS",
        "dispatch {} 闸 {}/{}".format(
            r["gates"]["dispatch"]["batch"],
            r["gates"]["dispatch"]["passed"], r["gates"]["dispatch"]["total"]))
    add("bridge_gate_pass", r["gates"]["bridge"]["verdict"] == "PASS",
        "bridge {} 闸 {}/{}".format(
            r["gates"]["bridge"]["batch"],
            r["gates"]["bridge"]["passed"], r["gates"]["bridge"]["total"]))
    add("seat_gate_pass", r["gates"]["seat_match"]["verdict"] == "PASS",
        "seat_match {} 闸 {}/{}".format(
            r["gates"]["seat_match"]["batch"],
            r["gates"]["seat_match"]["passed"],
            r["gates"]["seat_match"]["total"]))
    add("ledger_8", r["gates"]["ledger"]["count"] == 8, "派活账 8 条种子/跨仓")
    add("pilots_4_validated",
        len([p for p in [r["gates"]["pilots"]["first"]]
             + r["gates"]["pilots"]["expanded"]
             if p.get("status") == "validated"]) == 4,
        "试点 4 人 validated、不落锁")
    add("step_routing_ten", r["reachability"]["steps"] == 10,
        "十位步位路由在册（道/法/术/器/升维 + 验证/复盘/收敛 + 工程入口/横切）")
    add("reachability_133", r["reachability"]["routable_persons"] == 133 and
        r["reachability"]["unreachable_persons"] == 0 and
        r["reachability"]["coverage_pct"] == 100.0 and
        r["reachability"]["verdict"] == "PASS",
        "步位可达 133/133（不可达 0、覆盖 100.0%；36→45→66→133 四阶梯已成）")
    add("compound_persons_9", r["reachability"]["compound_persons"] == 9,
        "复合轴 9 席（S4;E*/S5;E*）由科学轴段承接，不再沉睡、不被 E* 双算")
    add("level_l3", r["mobilization_level"] == "L3",
        "动员层级 L3（登记全员在册 + 133/133 步位可达）")

    failed = [c for c in checks if not c["ok"]]
    return {"schema": SCHEMA + "-CHECK", "seal": SEAL, "total": len(checks),
            "passed": len(checks) - len(failed), "failed": len(failed),
            "verdict": "PASS" if not failed else "FAIL", "checks": checks}


def _human(r):
    rr = r["reachability"]
    print("legion_status ·", r["as_of"])
    print("  66 科学轴 : {} person / {} | track {}".format(
        r["sci66"]["persons"], r["sci66"]["domain"], r["sci66"]["track"]))
    print("  83 工程轴 : {} person + {} team | track {}".format(
        r["eng83"]["persons"], r["eng83"]["teams"], r["eng83"]["track"]))
    print("  140 主账  : {} person + {} team | 置信度 {} | 跨轴 {}".format(
        r["master140"]["persons"], r["master140"]["teams"],
        r["master140"]["confidence"], r["master140"]["cross_note"]))
    print("  三闸      : dispatch {}/{} {} · bridge {}/{} {} · seat {}/{} {}".format(
        r["gates"]["dispatch"]["passed"], r["gates"]["dispatch"]["total"],
        r["gates"]["dispatch"]["verdict"],
        r["gates"]["bridge"]["passed"], r["gates"]["bridge"]["total"],
        r["gates"]["bridge"]["verdict"],
        r["gates"]["seat_match"]["passed"], r["gates"]["seat_match"]["total"],
        r["gates"]["seat_match"]["verdict"]))
    print("  派活账    : {}".format(r["gates"]["ledger"]["states"]))
    print("  可达性    : segmented {}/{}（{}%；不可达 {}；复合轴 {} 席由 S4/S5 段承接；"
          "十步路由；演示上限 {} 席）".format(
              rr["routable_persons"], rr["total_persons"], rr["coverage_pct"],
              rr["unreachable_persons"], rr["compound_persons"],
              rr["demo_cap_total"]))
    print("  步位分布  : {}".format(
        {v["legion_track"]: v["persons"] for v in rr["by_step"].values()}))
    print("  动员层级  : {}（L3 = 登记全员 + 133/133 步位可达）".format(
        r["mobilization_level"]))


def write(r=None):
    r = r or status()
    os.makedirs(REPORT_DIR, exist_ok=True)
    fn = os.path.join(REPORT_DIR, "legion_status_{}.json".format(
        datetime.datetime.now().strftime("%Y%m%d")))
    with open(fn, "w", encoding="utf-8", newline="\n") as f:
        json.dump(r, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return fn


def _main(argv):
    cmd = argv[1] if len(argv) > 1 else "status"
    if cmd == "json":
        print(json.dumps(status(), ensure_ascii=False, indent=1))
        return 0
    if cmd == "check":
        c = check()
        print(json.dumps({k: c[k] for k in ("schema", "total", "passed",
                                           "failed", "verdict")},
                         ensure_ascii=False))
        for x in c["checks"]:
            if not x["ok"]:
                print("FAIL:", x["check"], x["note"])
        return 0 if c["verdict"] == "PASS" else 1
    if cmd == "write":
        fn = write()
        print(fn)
        return 0
    if cmd == "status":
        _human(status())
        return 0
    print("usage: legion_status.py [status|json|check|write]")
    return 2


if __name__ == "__main__":
    sys.exit(_main(sys.argv))
