# AGENT FEED V26 · 莫比乌斯漩涡模块（状态回流环 · mobius_vortex · 维度不变）

> **封口密语**：潮起开门，潮落闭嘴
> **证据等级**：evidence_class=simulated，仿真≠证明，碳基终裁
> **工程纪律**：BUILTIN_LAYERS不改 / VERSION不改 / layers=8不改 / diff0不漂移 / PACK_ORDER不动 / **不新增扩展包（EXTRA_PACK_ORDER不变）** / 源码不碰（只通过投喂包交豆包执行）
> **版本脉络**：V23（DONE, HEAD=8072d1c, DOC_VERSION=0.9.18）→ V24（swarm_intel, 待执行, →0.9.19）→ V25（machine_tool, 待执行, →0.9.20）→ **V26（本包，→0.9.21，须在V25之后执行）**
> **第一性原理**：正程（总监→豆包派发）已由 ACP 打通；回程（豆包→总监状态回流）缺失。莫比乌斯环带=单侧曲面：执行面走一圈回到总监面，无内外之分——两面本就是同一张状态面。状态回传不建新通道，只承认既有事实：同一文件系统即莫比乌斯接口面。

---

## §0 投喂来源（需求）

**需求原文**：豆包和 WorkBuddy 已打通；需要豆包将工程的最新状态传回 WorkBuddy，让四人组了解掌握；适配 holoaeon 机床产物的所有维度；模块定义为**莫比乌斯漩涡模块**；规划组合设计、自动匹配相关功能技能和意义；工程纪律维度不变。

**已实证的链路基础（玉安记忆 haole_yuan_lab, 2026-11-04）**：
- ACP v2 派发：POST /api/v1/acp/connect → initialize → session/new → session/prompt（SSE 回传）
- 派发脚本：`F:/doubaowork/workbuddy-acp-dispatch.ps1`
- 双方共享同一文件系统：豆包在 `F:/doubaowork/holoaeon/`（好嘞预案）执行，WorkBuddy 侧同盘可读
- 密钥：WorkBuddy 对外 API（不外传不入仓，本模块不触碰）

**机床产物维度（machine_tool, V25 设计）**：S1-S8 八段 / 红线10条 / 闸门5座 / Envelope / FiveSiteLedger / 断线恢复协议——本模块全部适配。

---

## §1 四人组扬弃式分析

### P4 持衡 / Sutskever（道——价值观校准）

**核心命题**：状态回传会不会变成又一个"监控大屏"式装饰？

不会。第一性原理：
- **"让四人组掌握"= 决策输入闭环**：没有回程，S2 定调就是盲飞；有回程，五步协议才有真实梯度
- **莫比乌斯不是比喻是几何**：执行面写下的状态，总监面原样读到——同一张面，无需"翻译层"
- **回执真实性是生命线**：接 V15 去幻觉纪律——回执必须带封口密语+schema版本，校验不过=不承认

**结论**：取"状态回流"的几何本质，弃"监控/大屏/实时推送"的重依赖幻想。文件即接口，确定性即信任。

### P2 筑基 / Jeff Dean（法——工程架构）

五段组合设计（漩涡的五圈水流）：

| 圈 | 类 | 职责 | 机床产物适配 |
|---|---|---|---|
| 1 | StateBeacon | 豆包侧：执行后写状态灯塔 JSON（batch/head/gates/five_site/lessons/seal） | S6 验证回执的产物即灯塔 |
| 2 | VortexIngest | 总监侧：读灯塔，校验 schema+seal，杜绝幻觉回执 | S1 基线检查的前置输入 |
| 3 | MobiusRing | 三点对齐：灯塔HEAD / 实时git HEAD / 账面HEAD（玉安记忆） | 断线恢复协议：不一致时实时为准并回填 |
| 4 | QuartetBrief | 确定性聚合生成四人组简报（P4问题/P2事实/P3风险/P1建议） | S2 定调的输入，S8 回填的来源 |
| 5 | SkillAtlas | 自动匹配相关功能技能+意义（静态映射表，确定性） | 适配全部既有模块 |

### P3 构弦 / Kavukcuoglu（术——约束处理）

1. 零依赖纯标准库（json/os/subprocess/sys/time）
2. 不碰 graph.py / scheduler.py / hypervector.py / kernel.py submit
3. **不新增扩展包**（模块级，先例 butler_os V12 / machine_tool V25）
4. 新文件不参与 ReproHash → diff0 零漂移
5. 灯塔文件路径可注入；默认 `reports/state_beacon.json`（好嘞预案内，五地同步自然覆盖）
6. WorkBuddy API 密钥**绝不入模块**

### P1 探微 / Hassabis（器——算法选择 + 升维验证）

**全息映射（自组织机制对齐）**：
- 漩涡汇入 → S1 基线（细胞骨架的装配依据）
- 环面校验（schema+seal）→ 皮肤机制（Guard 前置）
- 回执流 Envelope 化 → 经络机制（Bus 发布/订阅）
- 连续回执信任累积 → 赫布协作场（全绿次数→信任权重）
- 简报登记簿 → 城邦架构（多批次简报归档）
- 莫比乌斯原语 → `mobius_edge`（quartet_toolkit 14技能之一，环面拓扑原语）

**验证升维**：测试先行，11 例确定性断言。

---

## §2 取 / 弃

**取（精华 D-01~D-05）**：
1. D-01 状态灯塔 JSON schema（seal+schema_version+batch+head+gates+five_site+lessons）
2. D-02 三点对齐几何（灯塔/实时/账面）与断线恢复协议
3. D-03 四人组简报的确定性聚合（零 LLM）
4. D-04 SkillAtlas 技能自动匹配（静态映射+意义字段）
5. D-05 "文件即接口"——同一文件系统即莫比乌斯面

**弃（糟粕 X-01~X-04）**：
1. X-01 实时推送/WebSocket/长轮询 → 文件轮询即可，确定性优先
2. X-02 ACP 反向调用（让豆包主动推 WorkBuddy API）→ 密钥不过墙，边界清晰
3. X-03 大屏/可视化前端 → CLI+JSON 即全部
4. X-04 自动执行回执里的建议 → 简报只陈述，人（碳基终审）决断

---

## §3 SkillAtlas：自动匹配功能技能与意义（确定性映射表）

| 模块函数 | 匹配技能/模块 | 来源 | 意义 |
|----------|---------------|------|------|
| MobiusRing 对齐判定 | mobius_edge | quartet_toolkit（14技能） | 环面拓扑原语：单侧曲面=执行面与总监面同一状态面 |
| VortexIngest schema/seal 校验 | dehallucination | V15 扩展包 | 回执真实性校验，杜绝幻觉状态 |
| StateBeacon 事件发布 | Envelope/Bus | HoloAeon 内核 | 语义通信基座，回执即事件 |
| VortexIngest 前置过滤 | event_filter | V16 super_agent 蒸馏 | 两级过滤：L1 schema快筛 + L2 seal深校 |
| MobiusRing 断链告警 | external_watchdog | V16 super_agent 蒸馏 | 只告警不拦截，独立于 Guard |
| 账面 HEAD 读取 | memory_of_yuan | V17 专用记忆 | 玉安记忆=账面唯一来源 |
| QuartetBrief 输出 | machine_tool S2/S8 | V25 机床 | 简报=定调输入+回填来源 |
| 五地状态核对 | FiveSiteLedger | V25 机床 | 全一致才收口 |
| SkillAtlas 索引 | vector_sea | V14 扩展包 | 617技能索引，Atlas 的放大版 |
| 简报登记簿 | BatchLedger | 城邦架构（V11） | 多批次简报归档 |

---

## §4 交付物 A：`holoaeon/mobius_vortex.py`（新建，完整代码）

```python
# -*- coding: utf-8 -*-
"""mobius_vortex — 莫比乌斯漩涡模块（V26，状态回流环）
第一性原理：豆包（执行面）与 WorkBuddy（总监面）已由 ACP 打通正程；
回程=状态回流。莫比乌斯环带单侧曲面：同一文件系统即接口面，
执行面写下的状态总监面原样读到，无内外之分。
零依赖纯标准库。封口密语：潮起开门，潮落闭嘴。
红线：不新增扩展包（EXTRA_PACK_ORDER 不变）；不碰冻结维度；
     不触碰 WorkBuddy API 密钥（不外传不入仓）。
"""
import json
import os
import subprocess
import sys
import time

SEAL = "潮起开门，潮落闭嘴"
BEACON_SCHEMA = "mobius_beacon/1"
DEFAULT_BEACON = os.path.join("reports", "state_beacon.json")

RED_LINES = [
    "BUILTIN_LAYERS(L1-L8)一个字符不改",
    "VERSION='0.9.1'冻结",
    "layers=8不改",
    "PACK_ORDER=9不动",
    "graph.py/scheduler.py/hypervector.py不碰",
    "kernel.py submit不改",
    "好嘞预案源码不碰——只通过投喂包交豆包执行",
    "diff0 不漂移",
    "升级纪律：小步慢走",
    "记忆 append-only 不删除",
]


class StateBeacon:
    """圈1：豆包侧状态灯塔。执行后写入（S6 回执的产物即灯塔）。"""

    def __init__(self, path=DEFAULT_BEACON):
        self.path = path

    def emit(self, batch, head, gates, five_site, lessons=None, dirty=0):
        beacon = {
            "schema": BEACON_SCHEMA,
            "seal": SEAL,
            "batch": batch,
            "head": head,
            "dirty": dirty,
            "gates": gates,
            "five_site": five_site,
            "lessons": lessons or [],
            "ts": time.strftime("%Y-%m-%dT%H:%M:%S"),
        }
        os.makedirs(os.path.dirname(self.path) or ".", exist_ok=True)
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(beacon, f, ensure_ascii=False, indent=1)
        return beacon

    @staticmethod
    def validate(beacon):
        """圈2 前置：schema+seal 校验（去幻觉纪律）。"""
        if not isinstance(beacon, dict):
            return False, "not a dict"
        if beacon.get("schema") != BEACON_SCHEMA:
            return False, "schema mismatch"
        if beacon.get("seal") != SEAL:
            return False, "seal mismatch"
        for key in ("batch", "head", "gates", "five_site"):
            if key not in beacon:
                return False, "missing " + key
        return True, "ok"


class VortexIngest:
    """圈2：总监侧读灯塔+校验（L1 schema快筛 + L2 seal深校）。"""

    def __init__(self, path=DEFAULT_BEACON):
        self.path = path
        self.beacon = None

    def read(self):
        if not os.path.exists(self.path):
            return {"ok": False, "error": "beacon not found"}
        try:
            with open(self.path, "r", encoding="utf-8") as f:
                beacon = json.load(f)
        except Exception as e:
            return {"ok": False, "error": "json error: " + str(e)}
        ok, why = StateBeacon.validate(beacon)
        if not ok:
            return {"ok": False, "error": why}
        self.beacon = beacon
        return {"ok": True, "beacon": beacon}


class MobiusRing:
    """圈3：三点对齐——灯塔HEAD / 实时git HEAD / 账面HEAD。"""

    def __init__(self, repo):
        self.repo = repo

    def live_head(self):
        try:
            r = subprocess.run(["git", "rev-parse", "--short", "HEAD"],
                               cwd=self.repo, capture_output=True,
                               text=True, timeout=10)
            return r.stdout.strip() if r.returncode == 0 else None
        except Exception:
            return None

    def align(self, beacon_head, ledger_head):
        live = self.live_head()
        if live is None:
            return {"verdict": "probe-failed", "live": None,
                    "beacon": beacon_head, "ledger": ledger_head}
        if beacon_head == live == ledger_head:
            verdict = "single-surface"      # 同一张面，完全对齐
        elif live == ledger_head:
            verdict = "beacon-stale"        # 灯塔滞后：豆包未回执
        elif beacon_head == live:
            verdict = "ledger-stale"        # 账面滞后：需回填（实时为准）
        else:
            verdict = "diverged"            # 三点各异：断线恢复协议
        return {"verdict": verdict, "live": live,
                "beacon": beacon_head, "ledger": ledger_head,
                "recovery": ("以实时 git log 为准并回填账面"
                             if verdict in ("ledger-stale", "diverged") else None)}


class QuartetBrief:
    """圈4：确定性聚合生成四人组简报（零 LLM）。"""

    @staticmethod
    def compose(beacon, alignment):
        gates = beacon.get("gates", {})
        green = [k for k, v in gates.items() if v.get("passed")]
        red = [k for k, v in gates.items() if not v.get("passed")]
        return {
            "batch": beacon.get("batch"),
            "P4_问题": ("状态三点对齐=" + alignment["verdict"]) if alignment else "未对账",
            "P2_事实": {"head": beacon.get("head"),
                        "green_gates": green, "red_gates": red,
                        "five_site_ok": all(
                            (s.get("ok", True)) if isinstance(s, dict) else True
                            for s in (beacon.get("five_site") or {}).values())
                        if isinstance(beacon.get("five_site"), dict) else None},
            "P3_风险": red + ([alignment["recovery"]] if alignment and alignment.get("recovery") else []),
            "P1_建议": ("放行下一步" if not red and alignment
                        and alignment["verdict"] == "single-surface"
                        else "先收口再前进（小步慢走）"),
            "seal": SEAL,
            "ts": time.strftime("%Y-%m-%dT%H:%M:%S"),
        }


class SkillAtlas:
    """圈5：自动匹配相关功能技能+意义（静态确定性映射）。"""

    MAPPING = [
        ("MobiusRing", "mobius_edge", "quartet_toolkit",
         "环面拓扑原语：执行面与总监面同一状态面"),
        ("VortexIngest", "dehallucination", "V15",
         "回执真实性校验，杜绝幻觉状态"),
        ("StateBeacon", "Envelope/Bus", "内核",
         "语义通信基座，回执即事件"),
        ("VortexIngest", "event_filter", "V16",
         "两级过滤：L1 schema快筛 + L2 seal深校"),
        ("MobiusRing", "external_watchdog", "V16",
         "断链告警，只告警不拦截"),
        ("账面HEAD", "memory_of_yuan", "V17",
         "玉安记忆=账面唯一来源"),
        ("QuartetBrief", "machine_tool S2/S8", "V25",
         "简报=定调输入+回填来源"),
        ("五地核对", "FiveSiteLedger", "V25",
         "全一致才收口"),
        ("SkillAtlas", "vector_sea", "V14",
         "617技能索引，Atlas 的放大版"),
        ("简报登记簿", "BatchLedger", "城邦架构V11",
         "多批次简报归档"),
    ]

    @staticmethod
    def match(component=None):
        if component is None:
            return [dict(zip(("component", "skill", "source", "meaning"), m))
                    for m in SkillAtlas.MAPPING]
        hits = [dict(zip(("component", "skill", "source", "meaning"), m))
                for m in SkillAtlas.MAPPING if m[0] == component]
        return hits


def main(argv):
    cmd = argv[1] if len(argv) > 1 else "atlas"
    if cmd == "atlas":
        for m in SkillAtlas.match():
            print(f"{m['component']} → {m['skill']}（{m['source']}）：{m['meaning']}")
    elif cmd == "redlines":
        for i, r in enumerate(RED_LINES, 1):
            print(f"{i}. {r}")
    else:
        print("usage: python -m holoaeon.mobius_vortex [atlas|redlines]")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
```

---

## §5 交付物 B：`tests/test_mobius_vortex.py`（新建，完整代码）

```python
# -*- coding: utf-8 -*-
"""V26 莫比乌斯漩涡测试。零依赖，确定性断言。"""
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from holoaeon.mobius_vortex import (BEACON_SCHEMA, QuartetBrief, SEAL,
                                    SkillAtlas, StateBeacon, VortexIngest)


def make_beacon(**kw):
    base = dict(batch="V26", head="abc1234", dirty=0,
                gates={"selftest": {"passed": True}},
                five_site={"S1_local": {"ok": True, "head": "abc1234"}})
    base.update(kw)
    return base


class TestMobiusVortex(unittest.TestCase):
    def test_beacon_emit_and_validate(self):
        with tempfile.TemporaryDirectory() as d:
            b = StateBeacon(os.path.join(d, "beacon.json"))
            out = b.emit(**make_beacon())
            ok, why = StateBeacon.validate(out)
            self.assertTrue(ok, why)

    def test_validate_rejects_bad_seal(self):
        bad = make_beacon()
        bad["seal"] = "wrong"
        ok, why = StateBeacon.validate(bad)
        self.assertFalse(ok)
        self.assertEqual(why, "seal mismatch")

    def test_validate_rejects_bad_schema(self):
        bad = make_beacon()
        bad["schema"] = "mobius_beacon/0"
        ok, why = StateBeacon.validate(bad)
        self.assertFalse(ok)

    def test_ingest_missing_file(self):
        r = VortexIngest("Z:/no/beacon.json").read()
        self.assertFalse(r["ok"])

    def test_ingest_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "beacon.json")
            StateBeacon(p).emit(**make_beacon())
            r = VortexIngest(p).read()
            self.assertTrue(r["ok"])
            self.assertEqual(r["beacon"]["batch"], "V26")

    def test_align_single_surface(self):
        from holoaeon.mobius_vortex import MobiusRing
        ring = MobiusRing(".")
        # 注入探针避免依赖真实仓库
        ring.live_head = lambda: "abc1234"
        r = ring.align("abc1234", "abc1234")
        self.assertEqual(r["verdict"], "single-surface")
        self.assertIsNone(r["recovery"])

    def test_align_ledger_stale_triggers_recovery(self):
        from holoaeon.mobius_vortex import MobiusRing
        ring = MobiusRing(".")
        ring.live_head = lambda: "abc1234"
        r = ring.align("abc1234", "0000000")
        self.assertEqual(r["verdict"], "ledger-stale")
        self.assertIn("回填", r["recovery"])

    def test_align_diverged(self):
        from holoaeon.mobius_vortex import MobiusRing
        ring = MobiusRing(".")
        ring.live_head = lambda: "live999"
        r = ring.align("beacon111", "ledger222")
        self.assertEqual(r["verdict"], "diverged")

    def test_brief_all_green(self):
        b = make_beacon()
        brief = QuartetBrief.compose(b, {"verdict": "single-surface"})
        self.assertEqual(brief["P1_建议"], "放行下一步")
        self.assertEqual(brief["P2_事实"]["red_gates"], [])

    def test_brief_red_gate_blocks(self):
        b = make_beacon(gates={"selftest": {"passed": False}})
        brief = QuartetBrief.compose(b, None)
        self.assertIn("先收口", brief["P1_建议"])

    def test_atlas_mapping(self):
        m = SkillAtlas.match("MobiusRing")
        self.assertTrue(any(x["skill"] == "mobius_edge" for x in m))
        self.assertEqual(len(SkillAtlas.match()), 10)


if __name__ == "__main__":
    unittest.main()
```

---

## §6 维度不变声明（红线逐条对账）

| 红线 | 本包影响 |
|------|----------|
| BUILTIN_LAYERS(L1-L8) | ✅ 未触碰 |
| VERSION='0.9.1' | ✅ 未触碰 |
| layers=8 | ✅ 未触碰 |
| PACK_ORDER=9 | ✅ 未触碰 |
| graph/scheduler/hypervector | ✅ 未触碰 |
| kernel.py submit | ✅ 未触碰 |
| 源码不碰（好嘞预案） | ✅ 本包即投喂包 |
| diff0 不漂移 | ✅ 新文件不参与 ReproHash |
| 小步慢走 | ✅ 单模块单批次 |
| append-only | ✅ 简报登记只追加 |
| 不新增扩展包 | ✅ 模块级（先例 butler_os V12 / machine_tool V25） |
| API 密钥纪律 | ✅ 模块零密钥、零网络依赖 |

---

## §7 验证清单（执行后必须全绿）

1. `python -m unittest tests.test_mobius_vortex -v` → 11 例全 PASS
2. `python -m holoaeon.selftest` → 25/25 PASS（不受影响）
3. `scripts/v3_gate.py --json` → 32/32
4. `python -m unittest discover -s tests` → 全 OK（记录实测值）
5. `scripts/redline_scan.py` → 零违规
6. diff0 → 不漂移
7. `python -m holoaeon.mobius_vortex atlas` → 10 条映射输出
8. 端到端演练：手工写灯塔 → VortexIngest 读 → MobiusRing.align → QuartetBrief.compose → JSON 简报输出

---

## §8 执行步骤（豆包，单批单提交）

- A. 新建 `holoaeon/mobius_vortex.py`（§4 代码，一字不改）
- B. 新建 `tests/test_mobius_vortex.py`（§5 代码，一字不改）
- C. 跑 §7 验证清单，记录实测值
- D. README×3 批次表倒序插行（V26 · 莫比乌斯漩涡 · 状态回流环 · 维度不变），顶部实测值回读刷新
- E. DOC_VERSION →0.9.21 + R-04 连带同步（V23 教训：concept_anatomy verify token / 测试断言）
- F. 单批单提交，回执 JSON
- G. 五地同步 → 回填玉安记忆 version_history
- H. **首次使用**：执行后立即用本模块发第一份灯塔（batch=V26-EXEC），WorkBuddy 侧 QuartetBrief 出简报交四人组——莫比乌斯面正式闭合成环

**前置**：本包必须在 V25（machine_tool）执行收口之后执行。

---

## §9 回执格式

```json
{
  "batch": "V26-MOBIUS-VORTEX",
  "status": "DONE",
  "seal": "潮起开门，潮落闭嘴",
  "doc_version": "0.9.21",
  "extra_pack_order": "unchanged",
  "selftest": "25/25",
  "mobius_vortex_tests": "11/11",
  "redline": "0 violations",
  "diff0": "no drift",
  "five_site": "S1-S5 consistent",
  "first_beacon": "reports/state_beacon.json"
}
```

---

**封口**：潮起开门，潮落闭嘴。
**潘老师终裁**：碳基终审，仿真≠证明。
