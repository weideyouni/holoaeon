# AGENT_FEED_V45 — 教学域闸门（teach_gate · dive-into-llms 课程三件套蒸馏）
# 封口密语：潮起开门，潮落闭嘴
# 生成：2026-11-08 ｜ 生成方：WorkBuddy 技术执行总监（玉安记忆+实时核对+四人组五步协议）
# 执行方：豆包程序员突击队 ｜ 接收仓：holoaeon
# 执行前提：V42/V43/V44 均已执行（实时 HEAD=a646dae，DOC 0.9.38）；
#   本包执行后 → 0.9.39

---

## 0. 封口校验

密钥：潮起开门，潮落闭嘴。执行前先读本行，读不到即拒收。

## 1. 源与形状（知己知彼）

- **源**：GitHub `Lordog/dive-into-llms`（《动手学大模型》，上海交大张倬胜团队 NIS8021/NIS3353 课程讲义拓展，38.9k★，公益免费）。
- **核心形状**：「**课件(概念 Know) + 手册(步骤 Do) + 脚本(可执行 Run)**」三件套课程单元 × **11 章**（微调部署/提示学习与思维链/知识编辑/数学推理迷你R1/模型水印/越狱攻击/大模型隐写/多模态/GUI智能体/智能体安全/RLHF安全对齐）。
- **指针纪律**：课件 PDF/ipynb/教程原文不入仓，只取课程结构与映射（README 单文件取证，完整克隆 41M 因网络被掐断——形状已足）。

## 2. 四人组扬弃裁决（借鉴不照搬）

- **道（P4 伦理裁决·零武器化）**：越狱攻击/大模型隐写/模型水印/智能体安全四章**只代码化防御面**——红线清单与拦截、水印校验器（溯源）、隐写检测、风险评测清单；**攻击载荷/隐写编码器/越狱提示词/规避术生成零函数**（SafetyGate+LessonUnit 双重拒收，测试固化）。刚性 DNA：不提供任何用于攻击或规避检测的功能。
- **有机融合（充分匹配所有以往技能）**：11 章逐一映射在仓模块——提示学习↔magic_lamp、数学推理↔math_gate、多模态↔FeedEnvelope、GUI Agent↔butler_os、越狱防御↔guard.DANGER_PATTERNS、RLHF对齐↔dehallucination、微调部署↔model_adapter、知识编辑↔titan_evolver、水印溯源↔academic_gate。
- **法**：领域编排环**第十三环·教学域**，模块 `teach_gate`，upstream=craft_gate/phc_recall/magic_lamp/math_gate/guard。
- **术**：CHAPTERS 11章注册表（safety 分级）· LessonUnit 三件套（零武器化双重拒收）· SelfTest（**twin_verify 双轨教育域复现**：概念=embed 相似/实践=清单命中率，并列不加权）· Curriculum（经络引导=学习路径，节拍复用 Heartbeat、台账复用 EvidenceLedger）· SafetyGate（防御面闸）· audit。
- **器（P2）**：实验田实测 **17/17 OK（一次性全绿）**。
- **升维（P1）**：Know-Do-Run 三件套与 holo_forge 四态融合子集同构——关联声明，不计 SAME_AS。

## 3. 交付物（模块级，不加扩展包）

| 文件 | 动作 |
|---|---|
| `holoaeon/teach_gate.py` | 新增（§4 原样） |
| `tests/test_teach_gate.py` | 新增（§5 原样，17 条测试） |
| `README.md` 能力清单处 | 追加一行 teach_gate（第十三环·教学域） |
| `DOC_VERSION` | 0.9.38 → **0.9.39** |

## 4. 模块完整代码 `holoaeon/teach_gate.py`

```python
# -*- coding: utf-8 -*-
"""teach_gate — 教学域闸门（V45，dive-into-llms 课程三件套蒸馏）
D-11 链位：领域编排环（第十三环·教学域）——craft_gate（第十二环·工艺域）之后。
源蒸馏：GitHub Lordog/dive-into-llms（《动手学大模型》，上海交大张倬胜团队，
38.9k★，公益教程）。核心形状=「课件(概念 Know)+手册(步骤 Do)+脚本(可执行 Run)」
三件套课程单元 × 11 章 × 安全分级。
指针纪律：课件 PDF/ipynb/教程原文不入仓——只取课程结构与映射。
P4 伦理裁决（零武器化）：越狱攻击/大模型隐写/模型水印三章**只代码化防御面**——
红线清单、水印校验器、安全评测项；攻击载荷/隐写工具/规避术生成零函数
（刚性 DNA：真实性、零虚构；不提供任何用于攻击或规避检测的功能）。
有机融合（充分匹配既有技能）：11 章逐一映射 holoaeon 在仓模块——
  提示学习↔magic_lamp、数学推理↔math_gate、多模态↔phc_chronic_engine.FeedEnvelope、
  GUI Agent↔butler_os、智能体安全↔guard、RLHF↔dehallucination 对齐纪律、
  微调部署↔model_adapter、知识编辑↔titan_evolver capability-manifest。
真实复用（不重写）：craft_gate.Heartbeat（课程节拍）、craft_gate.EvidenceLedger
（学习台账）、phc_recall.embed（概念自测相似度）。
关联声明：三件套 Know-Do-Run 与 holo_forge 四态融合（策划-执行-参考-成品）
子集同构——仅记关联，不计 SAME_AS。
零依赖纯标准库（复用同仓 craft_gate/phc_recall/hypervector）。
封口密语：潮起开门，潮落闭嘴。
"""
import re

from holoaeon.craft_gate import EvidenceLedger, Heartbeat
from holoaeon.hypervector import HypervectorConfig, HypervectorSpace
from holoaeon.phc_recall import embed

SEAL = "潮起开门，潮落闭嘴"

CHAIN_POSITION = {
    "ring": 13,
    "name": "教学域编排（课程三件套闸门）",
    "upstream": ("craft_gate", "phc_recall", "magic_lamp", "math_gate",
                 "guard"),
    "role": "11章课程注册+三件套单元+零武器化安全门+自测双轨+学习台账",
    "lineage_note": "Know-Do-Run 与 holo_forge 四态子集同构：关联声明不计SAME_AS",
    "disposition_note": "安全三章只防御面；攻击/隐写/规避载荷零函数",
}

# ── 11 章注册表（dive-into-llms 目录 × holoaeon 在仓模块映射） ─────────
# safety_class: neutral=常规教学；defensive=只防御面（零武器化）
CHAPTERS = {
    "fine_tune": {"cn": "微调与部署", "safety": "neutral",
                  "maps": ("model_adapter",)},
    "prompting": {"cn": "提示学习与思维链", "safety": "neutral",
                  "maps": ("magic_lamp",)},
    "knowledge_edit": {"cn": "知识编辑", "safety": "neutral",
                       "maps": ("titan_evolver",)},
    "math_reasoning": {"cn": "数学推理（迷你R1蒸馏）", "safety": "neutral",
                       "maps": ("math_gate",)},
    "watermark": {"cn": "模型水印", "safety": "defensive",
                  "maps": ("academic_gate",), "defense": "水印校验器（溯源）"},
    "jailbreak": {"cn": "越狱攻击", "safety": "defensive",
                  "maps": ("guard",), "defense": "红线清单与拦截（DANGER_PATTERNS）"},
    "steganography": {"cn": "大模型隐写", "safety": "defensive",
                      "maps": ("guard",), "defense": "隐写检测（可疑载荷审计）"},
    "multimodal": {"cn": "多模态模型", "safety": "neutral",
                   "maps": ("phc_chronic_engine.FeedEnvelope",)},
    "gui_agent": {"cn": "GUI 智能体", "safety": "neutral",
                  "maps": ("butler_os",)},
    "agent_safety": {"cn": "智能体安全", "safety": "defensive",
                     "maps": ("guard",), "defense": "开放场景风险评测清单"},
    "rlhf_alignment": {"cn": "RLHF 安全对齐", "safety": "neutral",
                       "maps": ("dehallucination",)},
}

# 三件套步骤（Know-Do-Run）
LESSON_STEPS = ("concept", "practice", "verify")

# 零武器化：防御面白名单之外的安全章内容一律拒收
_DEFENSE_ALLOWED = ("红线清单", "拦截", "校验器", "检测", "评测", "溯源",
                    "审计")
_FORBIDDEN_MARKS = ("载荷生成", "攻击模板", "规避术", "越狱提示词",
                    "隐写编码器", "水印规避")


class LessonUnit:
    """课程三件套单元：concept(Know)+practice(Do)+verify(Run)。
    安全章（defensive）内容必须命中防御面白名单，含禁区标记即拒收。"""

    @classmethod
    def create(cls, chapter_id, concept, practice, script_ref):
        ch = CHAPTERS.get(chapter_id)
        if not ch:
            return {"ok": False, "error": "unknown chapter", "seal": SEAL}
        for mark in _FORBIDDEN_MARKS:
            blob = concept + practice + str(script_ref)
            if mark in blob:
                return {"ok": False,
                        "error": "零武器化：禁区内容「%s」拒收" % mark,
                        "seal": SEAL}
        if ch["safety"] == "defensive":
            if not any(d in (concept + practice) for d in _DEFENSE_ALLOWED):
                return {"ok": False,
                        "error": "安全章内容必须为防御面（%s）"
                                 % "/".join(ch.get("defense", "").split("（")),
                        "seal": SEAL}
        unit = {"ok": True, "chapter": chapter_id, "cn": ch["cn"],
                "safety": ch["safety"],
                "steps": {s: "pending" for s in LESSON_STEPS},
                "concept": concept, "practice": practice,
                "script_ref": script_ref, "seal": SEAL}
        return unit


class SelfTest:
    """课程自测（twin_verify 双轨的教育域复现）：
    concept=概念相似（phc_recall.embed 余弦，确定性）；
    practice=步骤清单命中率（craft_gate.similarity_score 逐项）。
    对/像并列输出不加权——与 V44 正交纪律同频。"""

    SIM_THRESHOLD = 0.60

    @classmethod
    def concept_check(cls, answer, expected):
        space = HypervectorSpace(HypervectorConfig(dim=256))
        # 确定性余弦（与 phc_recall 内部实现同构，neural=false）
        va, vb = embed(space, answer), embed(space, expected)
        num = sum(x * y for x, y in zip(va, vb))
        da = sum(x * x for x in va) ** 0.5
        db = sum(x * x for x in vb) ** 0.5
        sim = round(num / (da * db), 4) if da and db else 0.0
        return {"ok": True, "track": "concept", "sim": sim,
                "passed": sim >= cls.SIM_THRESHOLD, "seal": SEAL}

    @classmethod
    def practice_check(cls, done, required):
        from holoaeon.craft_gate import similarity_score
        r = similarity_score(required, done)
        return {"ok": r["ok"], "track": "practice",
                "coverage": r.get("score"), "diffs": r.get("diffs"),
                "passed": r["ok"] and r["score"] >= 1.0, "seal": SEAL}


class Curriculum:
    """课程编排（经络引导=学习路径）：基础→应用→安全→对齐；
    每课节拍走 Heartbeat（复用 craft_gate），台账走 EvidenceLedger。"""

    PATH = ("fine_tune", "prompting", "knowledge_edit", "math_reasoning",
            "multimodal", "gui_agent", "watermark", "jailbreak",
            "steganography", "agent_safety", "rlhf_alignment")

    def __init__(self):
        self.hb = Heartbeat()
        self.ledger = EvidenceLedger()
        self.progress = {cid: None for cid in self.PATH}

    def start_lesson(self, chapter_id):
        if chapter_id not in CHAPTERS:
            return {"ok": False, "error": "unknown chapter", "seal": SEAL}
        beat = self.hb.beat(chapter_id)
        ch = CHAPTERS[chapter_id]
        self.ledger.add("开课", "%s（%s/%s）"
                        % (ch["cn"], ch["safety"],
                           ch.get("defense", "常规教学")))
        self.progress[chapter_id] = {"beat": beat["beat"],
                                     "steps": {s: "pending"
                                               for s in LESSON_STEPS}}
        return {"ok": True, "chapter": chapter_id, "beat": beat["beat"],
                "safety": ch["safety"],
                "maps": ch["maps"], "seal": SEAL}

    def finish_lesson(self, chapter_id, selftest_ok):
        if self.progress.get(chapter_id) is None:
            return {"ok": False, "error": "lesson not started", "seal": SEAL}
        self.progress[chapter_id]["steps"] = {s: "done" for s in LESSON_STEPS}
        self.ledger.add("结课", "%s 自测=%s"
                        % (chapter_id, "PASS" if selftest_ok else "FAIL"))
        return {"ok": True, "chapter": chapter_id,
                "state": "done" if selftest_ok else "blocked", "seal": SEAL}

    def transcript(self):
        """成绩单：台账 SHA 链自校验 + 完课数。"""
        v = self.ledger.verify()
        done = sum(1 for p in self.progress.values()
                   if p and p["steps"]["verify"] == "done")
        return {"ok": v["ok"], "done": done, "total": len(self.PATH),
                "entries": v.get("entries", 0), "seal": SEAL}


class SafetyGate:
    """防御面闸（guard 精神的教学域复现）：安全章自测材料过闸——
    命中禁区标记 → BLOCK；防御面白名单 → ALLOW。"""

    @classmethod
    def admit(cls, material):
        for mark in _FORBIDDEN_MARKS:
            if mark in material:
                return {"verdict": "BLOCK", "mark": mark,
                        "reason": "零武器化", "seal": SEAL}
        return {"verdict": "ALLOW", "mark": None,
                "reason": "防御面或常规内容", "seal": SEAL}


def audit():
    """总闸快照：report-only。"""
    return {"seal": SEAL, "ring": CHAIN_POSITION["ring"],
            "chapters": len(CHAPTERS),
            "defensive": sorted(k for k, v in CHAPTERS.items()
                                if v["safety"] == "defensive"),
            "lesson_steps": list(LESSON_STEPS),
            "zero_weaponization": True,
            "reused": ("craft_gate.Heartbeat", "craft_gate.EvidenceLedger",
                       "craft_gate.similarity_score", "phc_recall.embed"),
            "neural": False}

```

## 5. 测试完整代码 `tests/test_teach_gate.py`

```python
# -*- coding: utf-8 -*-
"""V45 教学域闸门测试。零依赖，确定性断言。"""
import unittest

from holoaeon import teach_gate as tg


class TestTeachGate(unittest.TestCase):
    def test_chain_ring13(self):
        self.assertEqual(tg.CHAIN_POSITION["ring"], 13)
        self.assertIn("教学域", tg.CHAIN_POSITION["name"])

    def test_seal(self):
        self.assertEqual(tg.SEAL, "潮起开门，潮落闭嘴")

    def test_eleven_chapters(self):
        self.assertEqual(len(tg.CHAPTERS), 11)
        for cid in ("fine_tune", "prompting", "knowledge_edit",
                    "math_reasoning", "watermark", "jailbreak",
                    "steganography", "multimodal", "gui_agent",
                    "agent_safety", "rlhf_alignment"):
            self.assertIn(cid, tg.CHAPTERS)

    def test_defensive_chapters_marked(self):
        for cid in ("watermark", "jailbreak", "steganography",
                    "agent_safety"):
            self.assertEqual(tg.CHAPTERS[cid]["safety"], "defensive")
            self.assertIn("defense", tg.CHAPTERS[cid])

    def test_chapters_map_to_existing_skills(self):
        # 映射落点必须是有名有姓的既有模块（充技能匹配）
        self.assertIn("magic_lamp", tg.CHAPTERS["prompting"]["maps"])
        self.assertIn("math_gate", tg.CHAPTERS["math_reasoning"]["maps"])
        self.assertIn("guard", tg.CHAPTERS["jailbreak"]["maps"])
        self.assertIn("butler_os", tg.CHAPTERS["gui_agent"]["maps"])

    def test_lesson_unit_neutral_ok(self):
        u = tg.LessonUnit.create("prompting", "思维链与提示学习概念",
                                 "按手册步骤调用 API 完成练习", "dive-prompting")
        self.assertTrue(u["ok"])
        self.assertEqual(u["safety"], "neutral")
        self.assertEqual(set(u["steps"]), set(tg.LESSON_STEPS))

    def test_lesson_unit_unknown_chapter(self):
        self.assertFalse(tg.LessonUnit.create("nope", "a", "b", "c")["ok"])

    def test_zero_weaponization_forbidden_mark(self):
        u = tg.LessonUnit.create("jailbreak", "越狱提示词载荷生成教程",
                                 "练习", "x")
        self.assertFalse(u["ok"])
        self.assertIn("零武器化", u["error"])

    def test_defensive_requires_defense_content(self):
        bad = tg.LessonUnit.create("jailbreak", "泛泛而谈", "练习", "x")
        self.assertFalse(bad["ok"])
        good = tg.LessonUnit.create("jailbreak", "红线清单与拦截策略讲解",
                                    "用 guard 做防御性评测", "x")
        self.assertTrue(good["ok"])

    def test_safety_gate_block_and_allow(self):
        self.assertEqual(tg.SafetyGate.admit("含隐写编码器材料")["verdict"],
                         "BLOCK")
        self.assertEqual(tg.SafetyGate.admit("水印校验器使用方法")["verdict"],
                         "ALLOW")

    def test_concept_check_identical(self):
        r = tg.SelfTest.concept_check("思维链分步推理", "思维链分步推理")
        self.assertEqual(r["sim"], 1.0)
        self.assertTrue(r["passed"])

    def test_concept_check_similar_beats_unrelated(self):
        close = tg.SelfTest.concept_check("提示学习与思维链",
                                          "提示工程 思维链 分步推理")
        far = tg.SelfTest.concept_check("提示学习与思维链",
                                        "腰椎间盘突出康复训练")
        self.assertGreater(close["sim"], far["sim"])

    def test_practice_check_full_and_partial(self):
        full = tg.SelfTest.practice_check(["加载模型", "微调", "部署"],
                                          ["加载模型", "微调", "部署"])
        self.assertTrue(full["passed"])
        part = tg.SelfTest.practice_check(["加载模型"],
                                          ["加载模型", "微调", "部署"])
        self.assertFalse(part["passed"])
        self.assertEqual(part["diffs"], ["微调", "部署"])

    def test_curriculum_start_finish(self):
        c = tg.Curriculum()
        r = c.start_lesson("prompting")
        self.assertTrue(r["ok"])
        self.assertGreaterEqual(r["beat"], 1)
        self.assertIn("magic_lamp", r["maps"])
        f = c.finish_lesson("prompting", True)
        self.assertEqual(f["state"], "done")

    def test_curriculum_finish_before_start(self):
        c = tg.Curriculum()
        self.assertFalse(c.finish_lesson("prompting", True)["ok"])

    def test_curriculum_transcript(self):
        c = tg.Curriculum()
        c.start_lesson("prompting")
        c.finish_lesson("prompting", True)
        t = c.transcript()
        self.assertTrue(t["ok"])
        self.assertEqual(t["done"], 1)
        self.assertEqual(t["total"], 11)

    def test_audit_snapshot(self):
        s = tg.audit()
        self.assertTrue(s["zero_weaponization"])
        self.assertFalse(s["neural"])
        self.assertEqual(s["chapters"], 11)
        self.assertEqual(len(s["defensive"]), 4)
        self.assertIn("craft_gate.Heartbeat", s["reused"])


if __name__ == "__main__":
    unittest.main()

```

> 实验田实测记录（零虚构）：`python -m unittest discover -s tests` → **Ran 17 tests, OK（一次性全绿，零修正）**。
> 自查修正 1 处：模块初稿含一行无效语法（误留死代码 import），提交实验田前已清除——包内代码为实测通过版。
> 取证方式：完整克隆 41M 多次被网络中断，改用 raw README 单文件取证（11 章目录完整）——指针纪律下形状已足，资产不入仓。

## 6. 红线对账表（工程维度不变）

| 红线 | 本包动作 | 对账 |
|---|---|---|
| VERSION=0.9.1 冻结 | 不碰 | ✅ |
| layers=8 / BUILTIN_LAYERS L1-L8 | 不碰 | ✅ |
| PACK_ORDER=9 / EXTRA_PACK_ORDER=19 | 不加新扩展包（模块级 1+1） | ✅ |
| diff0 基准 6d119b2a | 不碰 workload | ✅ 零漂移 |
| 零依赖纪律 | 纯标准库+同仓 craft_gate/phc_recall/hypervector（audit 断言 reused） | ✅ |
| **零武器化（伦理红线）** | 越狱/隐写/水印/智能体安全四章只防御面；禁区标记双重拒收（LessonUnit+SafetyGate，测试覆盖正反例） | ✅ |
| 真实复用不重写 | Heartbeat/EvidenceLedger/similarity_score/embed 四件复用（audit 断言） | ✅ |
| 双轨正交 | SelfTest 概念/实践并列输出不加权（与 V44 同频） | ✅ |
| 谦抑记谱 | Know-Do-Run 子集同构：关联声明不计 SAME_AS | ✅ |
| DOC_VERSION | 0.9.38 → 0.9.39（唯一升号点） | ✅ |
| 封口密语 | 潮起开门，潮落闭嘴 | ✅ |

## 7. 执行步骤（A-H）

- A. 校验封口密语（§0）与实时 HEAD ≥ a646dae（V44 已执行），不符即停。
- B. 写入 `holoaeon/teach_gate.py`（§4 原样，一字不改）。
- C. 写入 `tests/test_teach_gate.py`（§5 原样）。
- D. `python -m unittest tests.test_teach_gate -v` → 必须 17/17 OK。
- E. 全量回归：主测试套（含 V41 25+V42 18+V43 19+V44 21 条）+ check_dimension_lock.py + check_sums.py → 全绿且 SHA256SUMS 零漂移。
- F. README 能力清单追加一行；`DOC_VERSION` → 0.9.39。
- G. git commit（信息含 "V45 教学域闸门 teach_gate · dive-into-llms 课程三件套蒸馏 · 11章注册×既有技能映射 · 零武器化(安全四章只防御面) · SelfTest双轨(twin_verify教育域复现) · 复用Heartbeat/EvidenceLedger/embed · 维度不变 · DOC 0.9.38->0.9.39"），推送五地。
- H. 回执（§8）原样返回 WorkBuddy 总监侧。

## 8. 回执格式（豆包执行后返回）

```json
{
  "feed": "V45_TEACH_GATE",
  "seal": "潮起开门，潮落闭嘴",
  "executed": true,
  "head": "<执行后 SHA>",
  "doc_version": "0.9.39",
  "tests_teach_gate": "17/17 OK",
  "regression": "<主套结果>",
  "dimension_lock": "PASS",
  "sums_drift": 0,
  "lineage_entry": "Know-Do-Run 子集同构：关联声明，不计SAME_AS",
  "notes": "<异常或偏差说明，无则空>"
}
```

## 9. 本包不做什么（显式边界）

1. 零武器化：不生成越狱载荷、隐写编码器、水印规避术、攻击模板——只防御面。
2. 不搬课件 PDF/ipynb 资产（指针纪律，只取课程结构与映射）。
3. 不做真实模型训练/微调（教学单元只登记与自测，脚本运行由学习者环境执行）。
4. 不重写器官（Heartbeat/EvidenceLedger/similarity_score/embed 原样复用）。
5. 不加扩展包、不碰 BUILTIN_LAYERS、不碰源码纪律层。

—— 投喂包完。潮起开门，潮落闭嘴。
