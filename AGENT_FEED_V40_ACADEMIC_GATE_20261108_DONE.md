# AGENT_FEED_V40 — 学术笔痕闸门（academic_gate · 学术诚实纪律蒸馏）
# 封口密语：潮起开门，潮落闭嘴
# 生成：2026-11-08 ｜ 生成方：WorkBuddy 技术执行总监（四人组五步协议）
# 执行方：豆包程序员突击队 ｜ 接收仓：holoaeon（好嘞预案，源码不碰→投喂包执行）
# 执行前提：V38（清单诚实化）、V39（README 工程宣言）均已执行完毕
#   实时 HEAD=6edfdd7 ｜ 实时 DOC=0.9.33（V39 不升号，本包执行后 → 0.9.34）

---

## 0. 封口校验

密钥：潮起开门，潮落闭嘴。执行前先读本行，读不到即拒收。

## 1. 源与裁决（知己知彼 · 先策划论证再去糟粕取精华）

- **源**：GitHub `AIScientists-Dev/academic-humanizer`（MIT，v0.3.3，Claude Code 技能形态，261 行 SKILL.md，六层结构）。
- **上游自陈红线**："It never changes a number, result, or citation, and it is **not for evading AI-use disclosure**."
- **P4 持衡第一性原理裁决**：该红线与本仓刚性 DNA（真实性、零虚构零模拟、处置权分离）**同向**。因此：
  - **取（形状，指针纪律）**：
    1. **图案目录**（L1 通用 tell + L2 学术 tell）→ 确定性正则规则表，只报不改；
    2. **保全台账**（L3：数字/引文/公式永不变更）→ 引文不动点多重集校验；
    3. **断言-证据纪律**（L4：没有动词比它的证据更强）→ 强动词句必须带数字/引文/图表指针。
  - **弃（X-items）**：
    1. "去 AI 味/人味"营销面与检测规避语境（违背诚实纪律，哪怕上游也没做，本环显式声明不做）；
    2. Layer 5 声音/期刊匹配（非确定性，主观风格，无法代码化为确定性规则）；
    3. Layer 6 NSF/NIH 提案结构与话术（领域资产，指针纪律：不搬，只承认其 claim↔feasibility 是 L4 的提案域变体，已在 docstring 记一笔）。
- **SAME_AS-06（待碳基终审裁定）**：断言≤证据的绑定纪律与医学母版（三态药理学的证据分级）无串谋同构——医学→数学→茶→宇宙→教育→**学术**，第六次独立趋同。与 V37 神龟 LIN-E01 同源认亲不同类，不可混记。

## 2. 链位

- **D-11 链式执行层**：领域编排环**第十环·学术域**——shengui_gate（第九环）之后。
- upstream：`shengui_gate`（域闸门范式）、`doc_anatomy`（文档解剖→本环笔痕审计）、`magic_lamp`（神灯输出前质检位）。
- **全息对位**：内容域引文不动点 ≈ 工程域 SHA 不动点（V38 check_sums）——同是"审计过的最小可信不变量"。
- **万物互联**：doc_anatomy 解剖产出 → academic_gate 笔痕审计 → 人类作者/碳基终审落笔改写（处置权分离闭环）。

## 3. 交付物（模块级，不加扩展包）

| 文件 | 动作 |
|---|---|
| `holoaeon/academic_gate.py` | 新增（完整代码见 §4） |
| `tests/test_academic_gate.py` | 新增（完整代码见 §5，19 条确定性测试，实验田已实测 19/19 OK） |
| `README.md` 能力清单处 | 追加一行 academic_gate（第十环） |
| `DOC_VERSION` | 0.9.33 → **0.9.34** |

## 4. 模块完整代码 `holoaeon/academic_gate.py`

```python
# -*- coding: utf-8 -*-
"""academic_gate — 学术笔痕闸门（V40，学术诚实纪律蒸馏）
D-11 链位：领域编排环（第十环·学术域）——shengui_gate（第九环）之后。
源蒸馏：GitHub AIScientists-Dev/academic-humanizer（MIT，v0.3.3）。
指针纪律：只取形状，不搬资产——图案目录/保全台账/断言-证据纪律三形状入环，
上游六层提示词原文不入仓（取形状弃资产）。
P4 诚实裁决：上游自陈 "not for evading AI-use disclosure"，与本仓刚性 DNA
（真实性、零虚构零模拟）同向——本环是学术诚实闸（claim ≤ evidence），
不是检测规避器；"去 AI 味"营销面弃用，只保留确定性可审计的三纪律。
SAME_AS-06（第六次独立趋同，待碳基终审裁定）：断言≤证据的绑定纪律，
与医学母版（三态药理学的证据分级）在无串谋下同构——
医学→数学→茶→宇宙→教育→学术，第六次。
处置权分离：本环 report-only，零改写函数；改写权=人类作者/碳基终审。
零依赖纯标准库。封口密语：潮起开门，潮落闭嘴。
"""
import re
from collections import Counter

SEAL = "潮起开门，潮落闭嘴"

CHAIN_POSITION = {
    "ring": 10,
    "name": "学术域编排（学术笔痕闸门）",
    "upstream": ("shengui_gate", "doc_anatomy", "magic_lamp"),
    "role": "图案目录扫描+保全台账不动点+断言-证据强度对账，report-only",
    "ethics_note": "不为规避 AI 使用披露设计；学术诚实=claim ≤ evidence",
    "lineage_note": "SAME_AS-06：与医学母版证据绑定纪律独立趋同（待碳基终审裁定）",
    "disposition_note": "处置权分离：零改写函数，报告不落笔",
}

# 图案目录（上游 L1 通用 tell + L2 学术 tell 的确定性子集）：
# (编号, 类别, 编译正则, 处置建议)。只报不改（处置权分离）。
_TELL_DEFS = [
    ("T01", "hype",
     r"paves the way|opens new avenues|sheds light on|paramount importance"
     r"|bridges the gap|pivotal (?:moment|step)|has the potential to revolutionize"
     r"|groundbreaking|revolutioniz\w+",
     "改为具体失败模式/具体结果"),
    ("T02", "ai_vocab",
     r"\b(?:delve|underscor\w+|intricate|tapestry|testament|pivotal"
     r"|showcas\w+|foster\w*|realm|seamless(?:ly)?)\b",
     "删除或换朴素直述"),
    ("T03", "filler",
     r"[Ii]t is worth noting that|[Ii]t should be (?:noted|emphasized) that"
     r"|[Ii]n order to|(?<![\w-])Notably,|(?<![\w-])Importantly,",
     "若重要，句子自会显示；删外壳"),
    ("T04", "em_dash",
     r"—|(?<!\d)--(?!\d)",
     "改逗号/冒号/括号/拆句（上游裁定 em-dash 全移除；数字区间 en-dash 除外）"),
    ("T05", "empty_intensifier",
     r"(?:extensive|comprehensive|thorough) (?:experiments|evaluations?)"
     r"|a wide range of|\b(?:numerous|various)\b",
     "换具体清单：三个数据集/五颗种子"),
    ("T06", "novelty",
     r"\bnovel\b|to the best of our knowledge|for the first time",
     "每节≤1 次；改指认与最近前邻的具体差异"),
    ("T07", "formulaic_opener",
     r"In recent years,|With the rapid development of|Despite recent advances",
     "直接给出结构性局限/事实"),
    ("T08", "vague_hedge",
     r"\b(?:somewhat|relatively|fairly|quite)\b|to some extent",
     "量化或删除"),
    ("T09", "overclaim",
     r"\b(?:prove[sn]?|proving|demonstrat\w+|establish\w*|confirm\w*"
     r"|guarantee\w*)\b",
     "降级为 show/provide evidence，并挂证据指针"),
    ("T10", "copula", r"serves as", "改 is"),
    ("T11", "unbacked_significance",
     r"significantly(?!\s*(?:\(|p\s*[<≤]|\d))",
     "挂检验名与 p 值，或删词"),
]

TELL_PATTERNS = [(tid, cat, re.compile(rx), advice)
                 for tid, cat, rx, advice in _TELL_DEFS]

# 保全白名单（上游 L3）：证据系对冲是学术正确，绝不标红、绝不"加硬"。
HEDGE_WHITELIST = ("suggests", "is consistent with", "we hypothesize",
                   "may indicate", "appears to")

STRONG_VERBS = re.compile(
    r"\b(?:prove[s]?|proving|demonstrat\w+|establish\w*|confirm\w*"
    r"|guarantee\w*)\b", re.I)
_EVIDENCE_MARK = re.compile(r"\[\d|\(\s*(?:Table|Figure|Fig\.|Section|Eq)"
                            r"|\d")
_SENT_SPLIT = re.compile(r"(?<=[.!?])\s+")
_CONNECTIVES = ("Moreover", "Furthermore", "Additionally", "In particular")


def ledger(text):
    """保全台账：抽取数字与引文键（含计数）。引文不动点的最小不变量。

    全息对位：内容域的引文不动点 ≈ 工程域的 SHA 不动点（V38 check_sums）——
    都是"审计过的最小可信不变量"。数字/引文一律不改不增不减。
    """
    nums = Counter(re.findall(r"\d+(?:\.\d+)?", text))
    cites = Counter(re.findall(r"\[[0-9,\s]+\]|\[@?[A-Za-z][\w-]*\d{4}[\w;-]*\]",
                               text))
    return {"numbers": dict(nums), "cites": dict(cites), "seal": SEAL}


def check_preservation(original, rewritten):
    """引文不动点校验：数字与引文键多重集必须完全相等（L3 红线）。"""
    a, b = ledger(original), ledger(rewritten)
    ca, cb = Counter(a["numbers"]), Counter(b["numbers"])
    sa, sb = Counter(a["cites"]), Counter(b["cites"])
    missing = list((ca - cb) + (sa - sb))
    added = list((cb - ca) + (sb - sa))
    return {"ok": not missing and not added,
            "missing": missing, "added": added, "seal": SEAL}


def scan(text):
    """确定性扫描：返回 findings（编号/类别/位置/片段/建议）。不落笔。"""
    findings = []
    for tid, cat, rx, advice in TELL_PATTERNS:
        for m in rx.finditer(text):
            findings.append({"id": tid, "cat": cat, "pos": m.start(),
                             "snippet": m.group(0)[:60], "advice": advice})
    # 连接词连跑：相邻两句同以 Moreover/Furthermore/... 开头（上游 2.6）
    pos = 0
    starts = []
    for s in _SENT_SPLIT.split(text):
        starts.append((pos, s))
        pos += len(s) + 1
    for i in range(len(starts) - 1):
        w0 = starts[i][1].lstrip().split(" ", 1)[0].rstrip(",")
        w1 = starts[i + 1][1].lstrip().split(" ", 1)[0].rstrip(",")
        if w0 in _CONNECTIVES and w1 in _CONNECTIVES:
            findings.append({"id": "T12", "cat": "connective_run",
                             "pos": starts[i + 1][0], "snippet": w1,
                             "advice": "让逻辑承载衔接，删连接词"})
    return findings


def claim_evidence(text):
    """断言-证据对账（上游 L4）：强动词句必须带数字/引文/图表指针，
    否则记 unbacked_claim——没有动词比它的证据更强。"""
    out = []
    pos = 0
    for s in _SENT_SPLIT.split(text):
        if STRONG_VERBS.search(s) and not _EVIDENCE_MARK.search(s):
            out.append({"type": "unbacked_claim", "pos": pos,
                        "snippet": s.strip()[:80],
                        "advice": "挂证据指针或降级动词"})
        pos += len(s) + 1
    return out


def audit(text):
    """总闸：图案 findings + 断言对账 + 保全台账；verdict=PASS/FINDINGS。"""
    findings = scan(text)
    claims = claim_evidence(text)
    return {"verdict": "PASS" if not findings and not claims else "FINDINGS",
            "findings": findings, "claims": claims,
            "ledger": ledger(text), "seal": SEAL}
```

## 5. 测试完整代码 `tests/test_academic_gate.py`

```python
# -*- coding: utf-8 -*-
"""V40 学术笔痕闸门测试。零依赖，确定性断言。"""
import unittest

from holoaeon import academic_gate as ag


class TestAcademicGate(unittest.TestCase):
    def test_chain_ring10(self):
        self.assertEqual(ag.CHAIN_POSITION["ring"], 10)
        self.assertIn("学术", ag.CHAIN_POSITION["name"])

    def test_seal(self):
        self.assertEqual(ag.SEAL, "潮起开门，潮落闭嘴")

    def test_notes_present(self):
        for key in ("ethics_note", "disposition_note", "lineage_note"):
            self.assertIn(key, ag.CHAIN_POSITION)

    def test_ethics_not_evasion(self):
        self.assertIn("规避", ag.CHAIN_POSITION["ethics_note"])

    def test_disposition_report_only(self):
        self.assertFalse(hasattr(ag, "rewrite"))
        self.assertFalse(hasattr(ag, "humanize"))

    def test_scan_hype(self):
        f = ag.scan("This work paves the way for a new paradigm.")
        self.assertTrue(any(x["id"] == "T01" for x in f))

    def test_scan_ai_vocab(self):
        f = ag.scan("We delve into intricate dependencies.")
        self.assertIn("ai_vocab", {x["cat"] for x in f})

    def test_scan_filler(self):
        f = ag.scan("It is worth noting that the gain holds.")
        self.assertTrue(any(x["id"] == "T03" for x in f))

    def test_scan_em_dash(self):
        f = ag.scan("The method — surprisingly — scales.")
        self.assertTrue(any(x["id"] == "T04" for x in f))

    def test_en_dash_range_not_flagged(self):
        self.assertFalse(any(x["id"] == "T04"
                             for x in ag.scan("improves 2--6 points")))

    def test_hedge_whitelist_clean(self):
        f = ag.scan("The results suggest the mechanism is consistent "
                    "with the data.")
        self.assertEqual(f, [])

    def test_connective_run(self):
        f = ag.scan("Moreover, it is fast. Furthermore, it scales.")
        self.assertTrue(any(x["id"] == "T12" for x in f))

    def test_unbacked_claim(self):
        c = ag.claim_evidence("We prove that the method is superior.")
        self.assertEqual(len(c), 1)

    def test_backed_claim_clean(self):
        c = ag.claim_evidence("We establish convergence at rate 0.01 "
                              "(Table 3).")
        self.assertEqual(c, [])

    def test_ledger(self):
        d = ag.ledger("Accuracy is 0.91 vs 0.86 [7] and [3, 9].")
        self.assertEqual(d["numbers"]["0.91"], 1)
        self.assertEqual(d["cites"]["[7]"], 1)

    def test_preservation_ok(self):
        a = "Accuracy is 0.91 [7] over 3 seeds."
        self.assertTrue(ag.check_preservation(a, a)["ok"])

    def test_preservation_number_changed(self):
        r = ag.check_preservation("Accuracy is 0.91 [7].",
                                  "Accuracy is 0.95 [7].")
        self.assertFalse(r["ok"])
        self.assertIn("0.91", r["missing"])
        self.assertIn("0.95", r["added"])

    def test_preservation_cite_dropped(self):
        r = ag.check_preservation("as shown [7, 9].", "as shown [7].")
        self.assertFalse(r["ok"])

    def test_audit_verdict(self):
        self.assertEqual(
            ag.audit("Clean text with 3 seeds [7].")["verdict"], "PASS")
        self.assertEqual(
            ag.audit("It is worth noting that 2 points are gained.")
            ["verdict"], "FINDINGS")


if __name__ == "__main__":
    unittest.main()
```

> 实验田实测记录（零虚构）：`python -m unittest discover -s tests` → **Ran 19 tests, OK**。首跑曾 1 失败（测试文本漏 "that"，模块无 bug），修正后全绿。

## 6. 红线对账表（工程维度不变）

| 红线 | 本包动作 | 对账 |
|---|---|---|
| VERSION=0.9.1 冻结 | 不碰 | ✅ |
| layers=8 / BUILTIN_LAYERS L1-L8 | 不碰 | ✅ |
| PACK_ORDER=9 | 不碰 | ✅ |
| EXTRA_PACK_ORDER=19 | **不加新扩展包**（模块级：1 模块 + 1 测试） | ✅ |
| diff0 基准 6d119b2a | 不碰 workload | ✅ 零漂移 |
| 处置权分离 | report-only，无 rewrite/humanize 函数（测试断言） | ✅ |
| 刚性 DNA 不主张意识觉醒 | 不涉及；伦理声明显式入 CHAIN_POSITION | ✅ |
| 指针纪律 | 只取三形状，六层提示词原文不入仓 | ✅ |
| 检测规避 | 显式拒绝（ethics_note + 测试） | ✅ |
| DOC_VERSION | 0.9.33 → 0.9.34（唯一升号点） | ✅ |
| 封口密语 | 潮起开门，潮落闭嘴 | ✅ |

## 7. 执行步骤（A-H）

- A. 校验封口密语（§0）与实时 HEAD ≥ 6edfdd7，不符即停。
- B. 写入 `holoaeon/academic_gate.py`（§4 原样，一字不改）。
- C. 写入 `tests/test_academic_gate.py`（§5 原样）。
- D. `python -m unittest tests.test_academic_gate -v` → 必须 19/19 OK。
- E. 全量回归：主测试套 + `check_dimension_lock.py` + `check_sums.py`（V38 产物）→ 全绿且 SHA256SUMS 零漂移。
- F. README 能力清单追加一行；`DOC_VERSION` → 0.9.34。
- G. git commit（信息含 "V40 学术笔痕闸门 academic_gate · 学术诚实纪律蒸馏 · 维度不变 · DOC 0.9.33->0.9.34"），推送五地。
- H. 回执（见 §8）原样返回 WorkBuddy 总监侧。

## 8. 回执格式（豆包执行后返回）

```json
{
  "feed": "V40_ACADEMIC_GATE",
  "seal": "潮起开门，潮落闭嘴",
  "executed": true,
  "head": "<执行后 SHA>",
  "doc_version": "0.9.34",
  "tests_academic_gate": "19/19 OK",
  "regression": "<主套结果>",
  "dimension_lock": "PASS",
  "sums_drift": 0,
  "same_as_entry": "SAME_AS-06（待碳基终审裁定）",
  "notes": "<异常或偏差说明，无则空>"
}
```

## 9. 本包不做什么（显式边界）

1. 不做检测规避、不做"人味伪装"（哪怕上游也没做，本环以测试固化拒绝立场）。
2. 不改写任何文本（处置权分离：报告→人类作者/碳基终审落笔）。
3. 不新增扩展包、不碰 BUILTIN_LAYERS、不碰源码纪律层。
4. Layer 5/6（声音匹配/NSF-NIH 话术）不入仓，仅 docstring 记一笔 claim↔feasibility 变体。

—— 投喂包完。潮起开门，潮落闭嘴。
