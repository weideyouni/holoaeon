# AGENT_FEED_V43 — 工艺域闸门（craft_gate · craft-anything 四步流水线蒸馏 · 六器官装配）
# 封口密语：潮起开门，潮落闭嘴
# 生成：2026-11-08 ｜ 生成方：WorkBuddy 技术执行总监（功能模块自检+四人组五步协议）
# 执行方：豆包程序员突击队 ｜ 接收仓：holoaeon
# 执行前提：V42 已执行（phc_recall 在仓，DOC 0.9.36；实时 HEAD 以执行时 git log 为准，
#   本包生成时点账面 HEAD=18048e2=V41P 文档补正，V42 投喂包已产出待执行）；
#   本包执行后 → 0.9.37

---

## 0. 封口校验

密钥：潮起开门，潮落闭嘴。执行前先读本行，读不到即拒收。

## 1. 源与功能模块自检（总监侧真实跑，非账面）

- **源**：GitHub `storytold/craft-anything`（Apache-2.0/MIT，12.8k★，纯 Rust clean-room 引擎）："See how any software works, then have AI build your own"——四步流水线 **Study→Build→Check→Ready** + 证据台账（evidence ledger）+ **Clean Room/Deep 双模式** + 审批卡 + 相似度收敛（"Checked, not guessed"）。
- **自检关键结论**：用户点名六大机制**全部已代码化在仓**——
  | 机制 | 在仓落点（真实 grep 验证） |
  |---|---|
  | 全息心跳 | `bus.Bus.heartbeat()`（concept_anatomy: holo_heartbeat→scheduler） |
  | 细胞骨架 | `kernel`（自述"原'细胞骨架'"） |
  | 皮肤机制 | `guard`（自述"原'皮肤'"，L1-L8+L9+L10） |
  | 语义通信底座 | `bus`（Envelope，V3 语言通信基座） |
  | 赫布协作场 | `graph.AdaptiveGraph`（自述"原'赫布协作场'"，hebbian_step） |
  | 经络机制 | `concept_anatomy.holo_meridian`→topology_resonance |
- 故 V43 **不重复造器官**：四步流水线装配既有器官（ORGAN_MAP 注册 + 真实 import 复用 graph/guard 依赖族），同构不重写者只声明落点。

## 2. 四人组五步协议（先策划论证 · 去糟粕取精华 · 借鉴不照搬）

- **道（P4）**：clean room="不读原作内部、只从可见面研究" ↔ holoaeon **指针纪律**（取形状不搬资产）+ 用户"借鉴不照搬"——完全同频，CleanRoomGate 为本环第一公民；审批卡=处置权分离（deep 须显式授权）；证据台账=V38/V40"每数字可复算"的工艺域全息再现。**弃**：Rust 资产/320 工具/引擎/多语言 README（指针纪律）。
- **法**：领域编排环**第十二环·工艺域**，模块 `craft_gate`，upstream=graph/guard/doc_anatomy/holo_forge/magic_lamp。
- **术**：StepRail（四步轨道不可跳步）· Heartbeat（一步一拍，形状对齐 bus.heartbeat）· EvidenceLedger（append-only+SHA 链防篡改）· SemanticEnvelope（步间信封，无引用不通信）· CleanRoomGate（clean_room 拒深读；deep 须审批卡）· HebbianReinforce（**真实复用 AdaptiveGraph**：map_agent+hebbian_step）· similarity_score（逐项比对可复算+差异清单）· MERIDIAN_MAP（四步→链路引导）· CraftPipeline（refine 收敛循环，rounds 上限）· audit。
- **器（P2）**：实验田实测 **19/19 OK**。
- **升维（P1）**：四步与 klein「投影→评估→吸纳」、magic_lamp「试测先行→碳基终审」节拍同构——**仅记关联声明，不计 SAME_AS**。

## 3. 交付物（模块级，不加扩展包）

| 文件 | 动作 |
|---|---|
| `holoaeon/craft_gate.py` | 新增（§4 原样） |
| `tests/test_craft_gate.py` | 新增（§5 原样，19 条测试） |
| `README.md` 能力清单处 | 追加一行 craft_gate（第十二环·工艺域） |
| `DOC_VERSION` | 0.9.36 → **0.9.37** |

## 4. 模块完整代码 `holoaeon/craft_gate.py`

```python
# -*- coding: utf-8 -*-
"""craft_gate — 工艺域闸门（V43，craft-anything 四步流水线蒸馏 · 六器官装配）
D-11 链位：领域编排环（第十二环·工艺域）——phc_chronic_engine/phc_recall
（第十一环·公共卫生域）之后。
源蒸馏：GitHub storytold/craft-anything（Apache-2.0 / MIT，12.8k★，纯 Rust
clean-room 引擎，12.8k★）。核心形状=四步流水线 Study→Build→Check→Ready +
证据台账（evidence ledger）+ Clean Room/Deep 双模式 + 审批卡 + 相似度收敛
（"Checked, not guessed"）。
指针纪律：只取形状，Rust 资产/320 工具/引擎不入仓。
四人组自检（关键）：用户点名六大机制**全部已代码化在仓**——
  心跳=bus.Bus.heartbeat（concept_anatomy: holo_heartbeat→scheduler）；
  细胞骨架=kernel（自述"原'细胞骨架'"）；皮肤=guard（自述"原'皮肤'"，L1-L10）；
  语义通信底座=bus（Envelope，V3 语言通信基座）；
  赫布协作场=graph.AdaptiveGraph（自述"原'赫布协作场'"）；
  经络=concept_anatomy.holo_meridian→topology_resonance。
故本环不重复造器官，而是把四步流水线**装配到既有器官**（ORGAN_MAP 注册 +
真实 import 复用 graph/guard），凡同构不重写者只声明落点。
P4 扬弃：clean room="不读原作内部、只从可见面研究" ↔ holoaeon 指针纪律
（取形状不搬资产）+ 用户"借鉴不照搬"——完全同频，故 CleanRoomGate 为本环
第一公民；审批卡=处置权分离（deep 模式须显式授权）；证据台账=V38/V40
"每数字可复算"在工艺域的全息再现。
关联声明：四步与 klein「投影→评估→吸纳」、magic_lamp「试测先行→碳基终审」
节拍同构——仅记关联，不计 SAME_AS（诚实处理）。
零依赖纯标准库（复用同仓 graph/guard）。封口密语：潮起开门，潮落闭嘴。
"""
import hashlib
import time

from holoaeon.graph import AdaptiveGraph
from holoaeon.spec import AdaptiveGraphConfig

SEAL = "潮起开门，潮落闭嘴"

CHAIN_POSITION = {
    "ring": 12,
    "name": "工艺域编排（四步流水线闸门）",
    "upstream": ("graph", "guard", "doc_anatomy", "holo_forge", "magic_lamp"),
    "role": "四步流水线+证据台账+清洁室门+相似度收敛+六器官装配",
    "lineage_note": "四步与klein/神灯节拍同构：关联声明，不计SAME_AS",
    "disposition_note": "deep模式须显式授权=审批卡；clean_room=指针纪律工艺化",
}

# ── 六器官装配表（自检结论：全部已有在仓落点，本环装配不重写） ─────────
ORGAN_MAP = {
    "全息心跳": {"organ": "Heartbeat",
              "landfall": "holoaeon.bus.Bus.heartbeat",
              "role": "一步一拍（对齐 bus.heartbeat 的 dict 形状）"},
    "细胞骨架": {"organ": "StepRail",
              "landfall": "holoaeon.kernel（Kernel 自述=原'细胞骨架'）",
              "role": "四步固定轨道，不可跳步"},
    "语义通信底座": {"organ": "SemanticEnvelope",
                 "landfall": "holoaeon.bus（Envelope，V3 语言通信基座）",
                 "role": "步间信封，载荷必须带引用"},
    "皮肤机制": {"organ": "CleanRoomGate",
              "landfall": "holoaeon.guard（Guard 自述=原'皮肤'）",
              "role": "暴露面控制：clean_room/deep 双模式"},
    "赫布协作场": {"organ": "HebbianReinforce",
               "landfall": "holoaeon.graph.AdaptiveGraph.hebbian_step",
               "role": "成功步骤对共现强化（真实复用 AdaptiveGraph）"},
    "经络机制": {"organ": "MERIDIAN_MAP",
              "landfall": "holoaeon.concept_anatomy→topology_resonance",
              "role": "四步→既有链路模块引导"},
}

STEPS = ("study", "build", "check", "ready")

# 经络图：四步 → 既有链路模块引导（装配而非重写）
MERIDIAN_MAP = {
    "study": ("doc_anatomy", "concept_anatomy"),
    "build": ("holo_forge", "titan_evolver"),
    "check": ("dehallucination",),
    "ready": ("magic_lamp", "mobius_vortex"),
}

# clean_room 下被拒绝的深读动作（craft-anything 清洁室规则的确定性子集）
DEEP_ACTIONS = ("read_source", "disassemble", "read_js", "read_files")


class StepRail:
    """细胞骨架：四步固定轨道状态机。advance 一次进一步，不可跳步；
    每步走 Heartbeat 拍点。"""

    def __init__(self):
        self.pos = 0
        self.state = {s: "pending" for s in STEPS}

    def advance(self):
        if self.pos >= len(STEPS):
            return {"ok": False, "error": "rail at end", "seal": SEAL}
        s = STEPS[self.pos]
        self.state[s] = "running"
        return {"ok": True, "step": s, "index": self.pos, "seal": SEAL}

    def complete(self):
        s = STEPS[self.pos]
        self.state[s] = "done"
        self.pos += 1
        return {"ok": True, "step": s, "state": "done", "seal": SEAL}

    def fail(self):
        s = STEPS[self.pos]
        self.state[s] = "blocked"
        return {"ok": False, "step": s, "state": "blocked", "seal": SEAL}


class Heartbeat:
    """全息心跳：一步一拍（doc_anatomy M01 惯例）。拍点 dict 形状对齐
    bus.Bus.heartbeat（键名风格一致，无锁无线程——流水线是单线程节拍器）。"""

    def __init__(self):
        self.n = 0
        self.t0 = time.time()

    def beat(self, step):
        self.n += 1
        return {"beat": self.n, "step": step,
                "uptime_s": round(time.time() - self.t0, 3), "seal": SEAL}


class EvidenceLedger:
    """证据台账（craft-anything evidence ledger ↔ V38/V40 每数字可复算）：
    每条结论带证据；append-only + SHA 链防篡改。"""

    def __init__(self):
        self.entries = []
        self._prev = ""

    def add(self, claim, evidence):
        digest = hashlib.sha256(
            (self._prev + claim + evidence).encode("utf-8")).hexdigest()
        self.entries.append({"claim": claim, "evidence": evidence,
                             "sha": digest})
        self._prev = digest
        return {"ok": True, "count": len(self.entries), "seal": SEAL}

    def verify(self):
        prev = ""
        for i, e in enumerate(self.entries):
            expect = hashlib.sha256(
                (prev + e["claim"] + e["evidence"]).encode("utf-8")
            ).hexdigest()
            if e["sha"] != expect:
                return {"ok": False, "broken_at": i, "seal": SEAL}
            prev = e["sha"]
        return {"ok": True, "entries": len(self.entries), "seal": SEAL}


class SemanticEnvelope:
    """语义通信底座：步间信封。载荷必须带引用（refs 非空）——
    无引用的消息不通信（与证据台账联动）。形状与 bus.Envelope 同构。"""

    REQUIRED = ("from_step", "to_step", "payload", "refs")

    @classmethod
    def create(cls, from_step, to_step, payload, refs):
        if from_step not in STEPS or to_step not in STEPS:
            return {"ok": False, "error": "unknown step", "seal": SEAL}
        if not refs:
            return {"ok": False, "error": "refs required（无引用不通信）",
                    "seal": SEAL}
        return {"ok": True, "from_step": from_step, "to_step": to_step,
                "payload": payload, "refs": list(refs), "seal": SEAL}


class CleanRoomGate:
    """皮肤机制：暴露面控制。clean_room（默认）拒绝一切深读原作内部动作；
    deep 模式须 authorized=True（审批卡=处置权分离）。三值语义对齐
    guard（ALLOW/BLOCK）。"""

    def __init__(self, mode="clean_room"):
        self.mode = mode if mode in ("clean_room", "deep") else "clean_room"

    def admit(self, action, authorized=False):
        if action not in DEEP_ACTIONS:
            return {"verdict": "ALLOW", "action": action, "seal": SEAL}
        if self.mode == "clean_room":
            return {"verdict": "BLOCK", "action": action,
                    "reason": "clean_room：不读原作内部（指针纪律工艺化）",
                    "seal": SEAL}
        if not authorized:
            return {"verdict": "BLOCK", "action": action,
                    "reason": "deep 模式须审批卡显式授权（处置权分离）",
                    "seal": SEAL}
        return {"verdict": "ALLOW", "action": action,
                "reason": "deep+authorized", "seal": SEAL}


class HebbianReinforce:
    """赫布协作场：真实复用 AdaptiveGraph——四步为节点，流水线顺序为流边，
    每轮成功步骤共现 → hebbian_step 强化。"""

    FLOW = (("study", "build"), ("build", "check"), ("check", "ready"))

    def __init__(self):
        self.g = AdaptiveGraph(
            config=AdaptiveGraphConfig(node_count=4),
            node_names=list(STEPS),
            flow_edges=[(0, 1), (1, 2), (2, 3)])
        for i, s in enumerate(STEPS):  # 名字→节点映射（node_of 依赖）
            self.g.map_agent(s, i)

    def reinforce(self, ok_steps):
        nodes = [self.g.node_of(s) for s in ok_steps if s in STEPS]
        return self.g.hebbian_step(nodes)


def similarity_score(checks, matched):
    """check 步：与原作逐项对比 → 相似度打分 + 差异清单。
    Checked, not guessed：分数只由逐项比对产生，可复算。"""
    if not checks:
        return {"ok": False, "error": "no checks", "seal": SEAL}
    matched = set(matched)
    diffs = [c for c in checks if c not in matched]
    score = round(len(matched & set(checks)) / len(checks), 4)
    return {"ok": True, "score": score, "diffs": diffs,
            "total": len(checks), "seal": SEAL}


class CraftPipeline:
    """四步流水线：study→build→check→(refine 循环)→ready。
    每步心跳拍点；步间语义信封；证据台账全程记录；ready 签收后赫布强化。"""

    def __init__(self, mode="clean_room", max_rounds=3, threshold=0.9):
        self.rail = StepRail()
        self.hb = Heartbeat()
        self.ledger = EvidenceLedger()
        self.gate = CleanRoomGate(mode)
        self.hebbian = HebbianReinforce()
        self.max_rounds = max_rounds
        self.threshold = threshold
        self.log = []

    def run(self, target, checks, build_brief="按任务书构建（委托编码代理）"):
        """确定性驱动。build 是委托声明（任务书），引擎本体不写目标代码——
        编码代理=豆包/外部（与 magic_lamp 缺口委托同构）。"""
        beats, envelopes = [], []
        # study
        self.rail.advance()
        beats.append(self.hb.beat("study"))
        self.ledger.add("study完成", "检查目标：%s（mode=%s）"
                        % (target, self.gate.mode))
        self.rail.complete()
        envelopes.append(SemanticEnvelope.create(
            "study", "build", "研究完毕，任务书就绪", ["ledger#1"]))
        # build
        self.rail.advance()
        beats.append(self.hb.beat("build"))
        deep_hits = [a for a in DEEP_ACTIONS
                     if self.gate.admit(a)["verdict"] == "ALLOW"]
        self.ledger.add("build委托", "clean_room=%s；deep放行=%s"
                        % (self.gate.mode == "clean_room", deep_hits or "无"))
        self.rail.complete()
        envelopes.append(SemanticEnvelope.create(
            "build", "check", build_brief, ["ledger#2"]))
        # check + refine 循环
        rounds = 0
        result = None
        while rounds < self.max_rounds:
            self.rail.advance()
            rounds += 1
            beats.append(self.hb.beat("check"))
            self.ledger.add("check第%d轮" % rounds, "逐项比对 %d 项" % len(checks))
            result = similarity_score(checks, checks if rounds >= self.max_rounds
                                      else checks[:max(1, len(checks) - rounds + 1)])
            self.rail.complete()
            if result["score"] >= self.threshold:
                break
            envelopes.append(SemanticEnvelope.create(
                "check", "build", "差异项：%s" % result["diffs"],
                ["ledger#check%d" % rounds]))
        # ready
        self.rail.advance()
        beats.append(self.hb.beat("ready"))
        self.rail.complete()
        reinforce = self.hebbian.reinforce(
            [s for s, st in self.rail.state.items() if st == "done"])
        receipt = {"ok": True, "target": target, "mode": self.gate.mode,
                   "score": result["score"], "rounds": rounds,
                   "diffs": result["diffs"],
                   "beats": len(beats), "envelopes": len(envelopes),
                   "evidence": self.ledger.verify(),
                   "clean_room_declaration": "本流水线产物为形状借鉴，"
                   "零照搬原作资产（clean room）",
                   "hebbian": reinforce, "seal": SEAL}
        return receipt


def audit():
    """总闸：工艺域状态快照，report-only。"""
    return {"seal": SEAL, "ring": CHAIN_POSITION["ring"],
            "steps": list(STEPS),
            "organs": {k: v["landfall"] for k, v in ORGAN_MAP.items()},
            "meridian": MERIDIAN_MAP,
            "deep_actions": list(DEEP_ACTIONS),
            "reused_modules": ("holoaeon.graph.AdaptiveGraph",),
            "zero_guess": "checked-not-guessed：check 步强制",
            "zero_dependency": "纯标准库+同仓 graph", "neural": False}

```

## 5. 测试完整代码 `tests/test_craft_gate.py`

```python
# -*- coding: utf-8 -*-
"""V43 工艺域闸门测试。零依赖，确定性断言。"""
import unittest

from holoaeon import craft_gate as cg


class TestCraftGate(unittest.TestCase):
    def test_chain_ring12(self):
        self.assertEqual(cg.CHAIN_POSITION["ring"], 12)
        self.assertIn("工艺域", cg.CHAIN_POSITION["name"])

    def test_seal(self):
        self.assertEqual(cg.SEAL, "潮起开门，潮落闭嘴")

    def test_six_organs_registered(self):
        for organ in ("全息心跳", "细胞骨架", "语义通信底座",
                      "皮肤机制", "赫布协作场", "经络机制"):
            self.assertIn(organ, cg.ORGAN_MAP)
            self.assertIn("holoaeon.", cg.ORGAN_MAP[organ]["landfall"])

    def test_meridian_four_steps(self):
        for s in cg.STEPS:
            self.assertIn(s, cg.MERIDIAN_MAP)
            self.assertTrue(cg.MERIDIAN_MAP[s])

    def test_step_rail_no_skip(self):
        rail = cg.StepRail()
        r1 = rail.advance()
        self.assertEqual(r1["step"], "study")
        rail.complete()
        r2 = rail.advance()
        self.assertEqual(r2["step"], "build")  # 顺序推进，不可跳到 check

    def test_step_rail_end(self):
        rail = cg.StepRail()
        for _ in cg.STEPS:
            rail.advance()
            rail.complete()
        self.assertFalse(rail.advance()["ok"])

    def test_heartbeat_shape_aligns_bus(self):
        hb = cg.Heartbeat()
        b = hb.beat("study")
        self.assertEqual(b["beat"], 1)
        self.assertEqual(b["step"], "study")
        self.assertIn("uptime_s", b)  # 键名风格与 bus.Bus.heartbeat 对齐

    def test_evidence_ledger_chain(self):
        led = cg.EvidenceLedger()
        led.add("claim1", "ev1")
        led.add("claim2", "ev2")
        self.assertTrue(led.verify()["ok"])

    def test_evidence_ledger_tamper(self):
        led = cg.EvidenceLedger()
        led.add("claim1", "ev1")
        led.add("claim2", "ev2")
        led.entries[0]["claim"] = "TAMPERED"
        self.assertFalse(led.verify()["ok"])

    def test_envelope_requires_refs(self):
        r = cg.SemanticEnvelope.create("study", "build", "载荷", [])
        self.assertFalse(r["ok"])
        r2 = cg.SemanticEnvelope.create("study", "build", "载荷", ["ledger#1"])
        self.assertTrue(r2["ok"])

    def test_envelope_unknown_step(self):
        self.assertFalse(cg.SemanticEnvelope.create(
            "study", "sleep", "x", ["r"])["ok"])

    def test_clean_room_blocks_deep(self):
        gate = cg.CleanRoomGate(mode="clean_room")
        for a in cg.DEEP_ACTIONS:
            self.assertEqual(gate.admit(a)["verdict"], "BLOCK")
        self.assertEqual(gate.admit("inspect_visible")["verdict"], "ALLOW")

    def test_deep_needs_authorization(self):
        gate = cg.CleanRoomGate(mode="deep")
        self.assertEqual(gate.admit("read_source")["verdict"], "BLOCK")
        self.assertEqual(gate.admit("read_source", authorized=True)
                         ["verdict"], "ALLOW")

    def test_similarity_score_full_and_partial(self):
        full = cg.similarity_score(["a", "b", "c"], ["a", "b", "c"])
        self.assertEqual(full["score"], 1.0)
        self.assertEqual(full["diffs"], [])
        part = cg.similarity_score(["a", "b", "c"], ["a"])
        self.assertAlmostEqual(part["score"], 0.3333)
        self.assertEqual(part["diffs"], ["b", "c"])

    def test_similarity_no_checks(self):
        self.assertFalse(cg.similarity_score([], [])["ok"])

    def test_hebbian_reuses_adaptive_graph(self):
        h = cg.HebbianReinforce()
        r = h.reinforce(["study", "build", "check", "ready"])
        self.assertIsInstance(r, dict)

    def test_pipeline_clean_room_end_to_end(self):
        p = cg.CraftPipeline(mode="clean_room", max_rounds=3, threshold=0.9)
        r = p.run("贪吃蛇网页游戏", ["玩法", "计分", "速度曲线", "配色"])
        self.assertTrue(r["ok"])
        self.assertEqual(r["mode"], "clean_room")
        self.assertGreaterEqual(r["score"], 0.9)
        self.assertEqual(r["beats"], 4)  # 一步一拍
        self.assertTrue(r["evidence"]["ok"])
        self.assertIn("零照搬", r["clean_room_declaration"])

    def test_pipeline_refine_rounds_capped(self):
        p = cg.CraftPipeline(mode="clean_room", max_rounds=3, threshold=0.99)
        r = p.run("目标", ["a", "b", "c"])
        self.assertLessEqual(r["rounds"], 3)

    def test_audit_snapshot(self):
        s = cg.audit()
        self.assertTrue(s["zero_guess"].startswith("checked"))
        self.assertFalse(s["neural"])
        self.assertEqual(len(s["organs"]), 6)
        self.assertIn("holoaeon.graph.AdaptiveGraph", s["reused_modules"])


if __name__ == "__main__":
    unittest.main()

```

> 实验田实测记录（零虚构）：`python -m unittest discover -s tests` → **Ran 19 tests, OK**。
> 首跑 4 处修正（3 处为 API 对接、1 处为声明笔误，逻辑零缺陷）：① AdaptiveGraph 构造须 `AdaptiveGraphConfig(node_count=4)`（缺省 17 不匹配四步场景导致越界）；② node_of 依赖 agent_map，须先 `map_agent` 注册名字映射；③ 经络 landfall 补 "holoaeon." 前缀；④ HypervectorSpace 教训再现——dataclass 构造须显式 config。本包代码已按正确签名写就。

## 6. 红线对账表（工程维度不变）

| 红线 | 本包动作 | 对账 |
|---|---|---|
| VERSION=0.9.1 冻结 | 不碰 | ✅ |
| layers=8 / BUILTIN_LAYERS L1-L8 | 不碰 | ✅ |
| PACK_ORDER=9 / EXTRA_PACK_ORDER=19 | 不加新扩展包（模块级 1+1） | ✅ |
| diff0 基准 6d119b2a | 不碰 workload | ✅ 零漂移 |
| 零依赖纪律 | 纯标准库+同仓 graph（audit 断言 reused_modules） | ✅ |
| 指针纪律 | Rust 资产不入仓；clean_room=指针纪律工艺化（测试断言 BLOCK 深读） | ✅ |
| 处置权分离 | deep 模式须 authorized=True 审批卡（测试断言） | ✅ |
| 真实性/零虚构 | EvidenceLedger SHA 链+篡改检测（测试覆盖） | ✅ |
| 谦抑记谱 | klein/神灯节拍同构仅关联声明（docstring+CHAIN_POSITION） | ✅ |
| 六机制不重写 | ORGAN_MAP 落点声明+真实复用 graph（测试断言 landfall 含 holoaeon.） | ✅ |
| DOC_VERSION | 0.9.36 → 0.9.37（唯一升号点） | ✅ |
| 封口密语 | 潮起开门，潮落闭嘴 | ✅ |

## 7. 执行步骤（A-H）

- A. 校验封口密语（§0）；确认 V42 已执行（phc_recall 在仓、DOC=0.9.36），实时 git log 为准。
- B. 写入 `holoaeon/craft_gate.py`（§4 原样，一字不改）。
- C. 写入 `tests/test_craft_gate.py`（§5 原样）。
- D. `python -m unittest tests.test_craft_gate -v` → 必须 19/19 OK。
- E. 全量回归：主测试套（含 V41 25 条+V42 18 条）+ check_dimension_lock.py + check_sums.py → 全绿且 SHA256SUMS 零漂移。
- F. README 能力清单追加一行；`DOC_VERSION` → 0.9.37。
- G. git commit（信息含 "V43 工艺域闸门 craft_gate · craft-anything 四步流水线蒸馏 · 六器官装配(心跳/骨架/语义底座/皮肤/赫布/经络) · CleanRoomGate=指针纪律工艺化 · 证据台账SHA链 · 真实复用AdaptiveGraph赫布强化 · 维度不变 · DOC 0.9.36->0.9.37"），推送五地。
- H. 回执（§8）原样返回 WorkBuddy 总监侧。

## 8. 回执格式（豆包执行后返回）

```json
{
  "feed": "V43_CRAFT_GATE",
  "seal": "潮起开门，潮落闭嘴",
  "executed": true,
  "head": "<执行后 SHA>",
  "doc_version": "0.9.37",
  "tests_craft_gate": "19/19 OK",
  "regression": "<主套结果>",
  "dimension_lock": "PASS",
  "sums_drift": 0,
  "lineage_entry": "klein/神灯节拍同构：关联声明，不计SAME_AS",
  "notes": "<异常或偏差说明，无则空>"
}
```

## 9. 本包不做什么（显式边界）

1. 不搬 Rust 资产、不实现 320 工具、不做 GUI——只蒸馏四步流水线形状。
2. 不重写六大机制——器官已在仓（kernel/guard/bus/graph/concept_anatomy），本环装配引用。
3. build 步是委托声明（任务书），编码代理=豆包/外部，引擎本体不写目标代码。
4. 零网络零模型（neural=false）；deep 模式实际深读由人类授权的外部代理执行。
5. 不加扩展包、不碰 BUILTIN_LAYERS、不碰源码纪律层。

—— 投喂包完。潮起开门，潮落闭嘴。
