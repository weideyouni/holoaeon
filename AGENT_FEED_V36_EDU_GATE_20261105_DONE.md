# AGENT FEED V36 · 教育域编排闸门（edu_gate · 教育大师 V3.0 蒸馏 · 血缘与量规 · 维度不变）

> **封口密语**：潮起开门，潮落闭嘴
> **证据等级**：evidence_class=simulated，仿真≠证明，碳基终裁
> **工程纪律**：BUILTIN_LAYERS不改 / VERSION不改 / layers=8不改 / diff0不漂移 / PACK_ORDER不动 / **不新增扩展包（模块级）** / 源码不碰（只通过投喂包交豆包执行）
> **许可证纪律**：教育大师 V3.0 runtime 为本地自产（同母系），蒸馏评价形状；课程内容/题库/人设数据**不搬**——指针纪律
> **版本脉络**：V31（f4834b5, DOC=0.9.26）→ V32（gap_bridge →0.9.27）→ V33（math_gate →0.9.28）→ V34（tea_gate →0.9.29）→ V35（cosmo_gate →0.9.30）→ **V36（本包，→0.9.31，须在V35之后）**
> **需求来源**：`F:/doubaowork/人工智能教育大师1331x1331超级矩阵V3实战化_20261021/runtime_v3/`（33 py，selftest 12 组 PASS exit 0 实跑验证，矩阵 ID=SG-MASTER-EDU-1331x1331-SUPER-MAS-V3.0，D-EDU v3.0 / EDU-BUS-V1.1）
> **D-11 链位自声明**：**领域编排环（第八环·教育域）**——cosmo_gate（第七环·宇宙域）之后的领域纵队第四环
> **第一性原理**：前四域蒸馏了防护（闸门）、校准（三律）、节律（呼吸）；教育域贡献**评价**——血缘链回答"知识从哪来"（可追溯性），六维量规回答"学得怎么样"（可评量性）。评价是学习闭环缺失的最后一环。

---

## §0 投喂来源（已加载验证）

**项目**：教育大师智能体矩阵 · AI 与计算机科学板块 1331×1331 超级矩阵 V3.0（2026-10-21 交付，29分11秒构建）
**实跑验证（本包生成前）**：selftest 12 组全 PASS，exit 0，封口同源；redline_report.json（forbidden_hits/missing_required 自扫描）；round_scores.json（三轮六维自评：架构完整性/四机制实现/六域能力/安全红线/工程可复现/诚实边界，76.02 B+ 起步递进）
**四机制同构再现（全息公理第五次跨工程复现）**：全息心跳/细胞骨架/皮肤 SG-SKIN-V6.0/语义通信——外加茶域 JSONL 事实源+教育域 ThreadBus 血缘链的演进谱系
**教育域独有（本批蒸馏目标）**：ThreadBus 血缘链（owner/thread_id/血缘/消息序号）、六维三轮自评量规、红线自扫描报告化

---

## §1 四人组扬弃式分析

### P4 持衡 / Sutskever（道）

血缘链是**可追溯性**的代码化：每条消息携带"我是谁生的、第几号"——这与玉安记忆 append-only 台账同源但更细粒度（单消息级 vs 批次级）。量规是**可评量性**的代码化：三轮递进证明评价本身可以被工程化（分数会涨是因为改了什么被记录了）。两者合起来=学习闭环的评价段：教了什么（血缘）→学得怎样（量规）→下一步改什么（递进）。

### P2 筑基 / Jeff Dean（法）

三件蒸馏物 → 三类+总装：

| 段 | 类 | 来源 | 职责 |
|----|----|------|------|
| E1 | LineageBus | ThreadBus V1.1 | 血缘信封：owner/thread_id/父指针/序号严格单调，lineage() 回放血统链 |
| E2 | SelfEvalRubric | 六维三轮自评 | 量规：六固定维度×评分∈[0,15]×三轮递进判定（round N ≥ round N-1 才算递进） |
| E3 | RedlineSelfScan | redline_report.json | 红线自扫描：forbidden 触发词+missing_required 清单化（只报不改） |
| E4 | EduConductor | 总装 | 路由→血缘→扫描→量规 一次编排 |

### P3 构弦 / Kavukcuoglu（术）

1. 零依赖纯标准库；不碰冻结维度；不新增扩展包（模块级）
2. 血缘序号严格单调递增（线程内）；父指针必须指向已存在序号（孤儿检测）
3. 量规分级阈值固定（grade 映射确定性）；扫描只报不改（处置权=碳基终审）
4. 课程内容/题库/人设不搬；新文件不参与 ReproHash → diff0 零漂移；API 密钥不入模块

### P1 探微 / Hassabis（器+升维）

全息机制映射：语义基座→LineageBus 是 Bus 的**谱系方言**（消息携带家谱）；细胞骨架→量规的递进判定即修复轮次的评价化；皮肤→红线自扫描即 Guard 的自查报告；城邦→六维量规即城邦考核制度。**元意义**：第五次复现，SAME_AS 定律序列 +1；形状库三类齐备（防护/节律/评价）——闸门家族自此有了完整的"学-练-评"闭环。

---

## §2 取 / 弃

**取（精华 D-01~D-03）**：
1. D-01 血缘链信封（owner/thread_id/父指针/序号单调 + 孤儿检测 + lineage 回放）
2. D-02 六维三轮自评量规（固定维度+确定性分级+递进判定）
3. D-03 红线自扫描报告化（forbidden/missing 清单化，只报不改）

**弃（不适用 X-01~X-03）**：
1. X-01 课程内容/每日课程/题库 —— 内容资产，指针纪律
2. X-02 教育人设/导师阵容 —— 人设资产不搬
3. X-03 EDU-BUS-V1.1 全套协议 —— 只取血缘形状，总线协议留在原域

---

## §3 SkillAtlas：自动匹配相关功能技能与意义

| 模块函数 | 匹配技能/模块 | 来源 | 意义 |
|----------|---------------|------|------|
| LineageBus 血缘链 | memory_of_yuan append-only | V17 | 台账纪律的消息级细化：批次账→单消息血统 |
| LineageBus 回放 | 细胞骨架（镜像重放） | 内核 | 镜像重放的谱系版：血统链回放 |
| SelfEvalRubric | round_scores.json 范式 | 教育域 | 评价被工程化：分数递进可审计 |
| SelfEvalRubric(对照) | 千问复评 | 锚点A | 内自评+外复评=双盲评价闭环 |
| RedlineSelfScan | redline_scan.py | 内核脚本 | 红线扫描的域内自检方言 |
| SAME_AS 第五次 | V33/V34/V35 | 同定律序列 | 复现序列 +1，定律稳定性增强 |

---

## §4 交付物 A：`holoaeon/edu_gate.py`（新建，完整代码）

```python
# -*- coding: utf-8 -*-
"""edu_gate — 教育域编排闸门（V36，教育大师 V3.0 蒸馏 · 领域编排环第四环）
D-11 链位：领域编排环（第八环·教育域）——cosmo_gate（第七环）之后。
第一性原理：血缘链=可追溯性，量规=可评量性；评价是学习闭环的最后一环。
零依赖纯标准库。封口密语：潮起开门，潮落闭嘴。
"""
import json
import time

SEAL = "潮起开门，潮落闭嘴"

CHAIN_POSITION = {
    "ring": 8,
    "name": "教育域编排",
    "upstream": ("cosmo_gate", "tea_gate", "math_gate"),
    "role": "血缘信封（可追溯）+ 六维量规（可评量）+ 红线自扫描",
    "same_as_law": "5th independent reproduction (医学/数学/茶/宇宙/教育)",
}

# D-02 六维量规（固定维度，评分∈[0,15]，grade 确定性映射）
RUBRIC_DIMS = ("架构完整性", "四机制实现", "六域能力",
               "安全红线", "工程可复现", "诚实边界")


def grade_of(total):
    if total >= 90:
        return "A"
    if total >= 80:
        return "B+"
    if total >= 70:
        return "B"
    if total >= 60:
        return "C"
    return "D"


class LineageBus:
    """E1：血缘信封——owner/thread_id/父指针/序号严格单调。"""

    def __init__(self, owner, thread_id):
        self.owner = owner
        self.thread_id = thread_id
        self.seq = 0
        self.registry = {}   # seq -> row

    def emit(self, payload, parent=None):
        if parent is not None and parent not in self.registry:
            return {"ok": False, "error": "orphan parent", "seal": SEAL}
        self.seq += 1   # 严格单调
        row = {"owner": self.owner, "thread_id": self.thread_id,
               "seq": self.seq, "parent": parent, "payload": payload,
               "ts": time.strftime("%Y-%m-%dT%H:%M:%S"), "seal": SEAL}
        self.registry[self.seq] = row
        return {"ok": True, "seq": self.seq, "seal": SEAL}

    def lineage(self, seq):
        """血统链回放：从指定序号沿父指针回溯到根。"""
        chain = []
        cur = seq
        while cur is not None:
            if cur not in self.registry:
                return {"ok": False, "error": "missing seq", "seal": SEAL}
            row = self.registry[cur]
            chain.append(row["seq"])
            cur = row["parent"]
        return {"ok": True, "chain": list(reversed(chain)), "seal": SEAL}


class SelfEvalRubric:
    """E2：六维三轮自评量规（确定性分级+递进判定）。"""

    @staticmethod
    def score_round(scores):
        """scores: {dim: 分数∈[0,15]} → 总分+grade。"""
        if set(scores.keys()) != set(RUBRIC_DIMS):
            return {"ok": False, "error": "dims mismatch", "seal": SEAL}
        if any(not (0 <= v <= 15) for v in scores.values()):
            return {"ok": False, "error": "score out of range", "seal": SEAL}
        total = round(sum(scores.values()), 2)
        return {"ok": True, "total": total, "grade": grade_of(total),
                "seal": SEAL}

    @staticmethod
    def progression(rounds):
        """rounds: [{total,grade},...] 递进判定：每轮≥前轮。"""
        ok = all(b["total"] >= a["total"]
                 for a, b in zip(rounds, rounds[1:]))
        return {"progressive": ok, "rounds": len(rounds),
                "first": rounds[0]["grade"], "last": rounds[-1]["grade"],
                "seal": SEAL}


class RedlineSelfScan:
    """E3：红线自扫描——forbidden+missing 清单化（只报不改）。"""

    @staticmethod
    def scan(texts, required):
        """texts: {name: text}; required: [必须出现的键/词]"""
        forbidden_hits = []
        for name, txt in texts.items():
            for bad in ("必赚", "治愈", "应当判处"):
                if bad in txt:
                    forbidden_hits.append({"file": name, "hit": bad})
        missing = [r for r in required
                   if not any(r in t for t in texts.values())]
        return {"forbidden_hits": forbidden_hits,
                "missing_required": missing,
                "ok": not forbidden_hits and not missing,
                "action": "report_only（处置权=碳基终审）", "seal": SEAL}


class EduConductor:
    """总装：血缘→扫描→量规 一次编排。"""

    PIPELINE = ["E1_lineage", "E3_scan", "E2_rubric"]

    def conduct(self, owner, thread_id, emit_payload, texts, required,
                scores):
        bus = LineageBus(owner, thread_id)
        emitted = bus.emit(emit_payload)
        scan = RedlineSelfScan.scan(texts, required)
        rubric = SelfEvalRubric.score_round(scores)
        return {"emitted": emitted, "scan": scan, "rubric": rubric,
                "seal": SEAL}


def main(argv):
    cmd = argv[1] if len(argv) > 1 else "chain"
    if cmd == "chain":
        print(json.dumps(CHAIN_POSITION, ensure_ascii=False, indent=1))
    elif cmd == "rubric":
        print(json.dumps(list(RUBRIC_DIMS), ensure_ascii=False))
    else:
        print("usage: python -m holoaeon.edu_gate [chain|rubric]")
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main(sys.argv))
```

---

## §5 交付物 B：`tests/test_edu_gate.py`（新建，完整代码）

```python
# -*- coding: utf-8 -*-
"""V36 教育域编排闸门测试。零依赖，确定性断言。"""
import unittest

from holoaeon.edu_gate import (CHAIN_POSITION, EduConductor,
                               LineageBus, RedlineSelfScan,
                               SelfEvalRubric, SEAL)

SCORES = {"架构完整性": 14.5, "四机制实现": 14.5, "六域能力": 14.0,
          "安全红线": 14.0, "工程可复现": 13.5, "诚实边界": 13.0}


class TestEduGate(unittest.TestCase):
    def test_chain_ring8(self):
        self.assertEqual(CHAIN_POSITION["ring"], 8)
        self.assertEqual(CHAIN_POSITION["name"], "教育域编排")
        self.assertIn("5th", CHAIN_POSITION["same_as_law"])

    def test_emit_seq_monotonic(self):
        bus = LineageBus("edu", "t1")
        a = bus.emit({"m": 1})
        b = bus.emit({"m": 2}, parent=a["seq"])
        self.assertEqual(b["seq"], a["seq"] + 1)   # 严格单调

    def test_orphan_rejected(self):
        bus = LineageBus("edu", "t1")
        r = bus.emit({"m": 1}, parent=99)
        self.assertFalse(r["ok"])

    def test_lineage_chain(self):
        bus = LineageBus("edu", "t1")
        a = bus.emit({"m": 1})
        b = bus.emit({"m": 2}, parent=a["seq"])
        c = bus.emit({"m": 3}, parent=b["seq"])
        r = bus.lineage(c["seq"])
        self.assertEqual(r["chain"], [a["seq"], b["seq"], c["seq"]])

    def test_rubric_grade(self):
        r = SelfEvalRubric.score_round(SCORES)
        self.assertTrue(r["ok"])
        self.assertEqual(r["grade"], "B+")

    def test_rubric_dim_mismatch(self):
        self.assertFalse(SelfEvalRubric.score_round({"bad": 1})["ok"])

    def test_rubric_range_guard(self):
        s = dict(SCORES); s["架构完整性"] = 16
        self.assertFalse(SelfEvalRubric.score_round(s)["ok"])

    def test_progression_true(self):
        r1 = SelfEvalRubric.score_round(SCORES)
        higher = {k: v + 0.5 for k, v in SCORES.items()}
        r2 = SelfEvalRubric.score_round(higher)
        p = SelfEvalRubric.progression([r1, r2])
        self.assertTrue(p["progressive"])

    def test_progression_false_on_regression(self):
        r1 = SelfEvalRubric.score_round(SCORES)
        lower = {k: v - 1 for k, v in SCORES.items()}
        r2 = SelfEvalRubric.score_round(lower)
        self.assertFalse(SelfEvalRubric.progression([r1, r2])["progressive"])

    def test_scan_forbidden_and_missing(self):
        r = RedlineSelfScan.scan({"a.md": "这个必赚"},
                                 required=["诚实边界"])
        self.assertFalse(r["ok"])
        self.assertEqual(r["forbidden_hits"][0]["hit"], "必赚")
        self.assertIn("诚实边界", r["missing_required"])

    def test_scan_report_only_clean(self):
        r = RedlineSelfScan.scan({"a.md": "诚实边界 完整"}, required=["诚实边界"])
        self.assertTrue(r["ok"])

    def test_conductor_end_to_end(self):
        r = EduConductor().conduct(
            "edu", "t1", {"hello": 1}, {"a.md": "诚实边界 完整"},
            ["诚实边界"], SCORES)
        self.assertTrue(r["emitted"]["ok"])
        self.assertTrue(r["scan"]["ok"])
        self.assertEqual(r["rubric"]["grade"], "B+")

    def test_seal_all(self):
        for obj in (LineageBus("o", "t").emit({}),
                    SelfEvalRubric.score_round(SCORES),
                    RedlineSelfScan.scan({}, [])):
            self.assertEqual(obj["seal"], SEAL)


if __name__ == "__main__":
    unittest.main()
```

---

## §6 维度不变声明（红线逐条对账）

| 红线 | 本包影响 |
|------|----------|
| 冻结值（BUILTIN_LAYERS/VERSION/layers/PACK_ORDER） | ✅ 全未触碰 |
| graph/scheduler/hypervector/kernel submit | ✅ 未触碰 |
| 源码不碰 | ✅ 本包即投喂包 |
| diff0 不漂移 | ✅ 新文件不参与 ReproHash |
| 小步慢走（D-13 单包投喂） | ✅ 单模块单批次 |
| append-only | ✅ 血缘注册表只追加 |
| 不新增扩展包 | ✅ 模块级（先例 V12/V25-V35） |
| API 密钥纪律 | ✅ 零密钥零网络 |
| **指针纪律** | ✅ 课程内容/题库/人设/EDU-BUS 协议不搬 |
| **处置权分离** | ✅ 红线扫描只报不改 |
| D-11 链式执行层 | ✅ 领域编排环（第八环·教育域）自声明 |

---

## §7 验证清单（执行后必须全绿）

1. `python -m unittest tests.test_edu_gate -v` → 12 例全 PASS
2. `python -m holoaeon.selftest` → 25/25 PASS
3. `scripts/v3_gate.py --json` → 32/32
4. `python -m unittest discover -s tests` → 全 OK（记录实测值）
5. `scripts/redline_scan.py` → 零违规
6. diff0 → 不漂移
7. `python -m holoaeon.edu_gate chain` → 第八环自声明输出
8. `python -m holoaeon.edu_gate rubric` → 六维量规输出
9. 端到端演练：血缘三级链回放 / 孤儿拒绝 / 量规 B+ 分级 / 递进判定 / 红线扫描命中

---

## §8 执行步骤（豆包，单批单提交 · D-13）

- A. 新建 `holoaeon/edu_gate.py`（§4 代码，一字不改）
- B. 新建 `tests/test_edu_gate.py`（§5 代码，一字不改）
- C. 跑 §7 验证清单，记录实测值
- D. README×3 批次表倒序插行（V36 · 教育域编排闸门 · 血缘与量规 · 维度不变），顶部实测值回读刷新
- E. DOC_VERSION 0.9.30→0.9.31 + R-04 连带同步
- F. 单批单提交，回执 JSON
- G. 五地同步 → 回填玉安记忆 version_history
- H. **SAME_AS 第五次复现归档**：教育域四机制+血缘演进谱系（JSONL事实源→ThreadBus血缘链）确认入定律序列，与 V33/V34/V35 互链

**前置**：V35（cosmo_gate）执行收口后执行。

---

## §9 回执格式

```json
{
  "batch": "V36-EDU-GATE",
  "status": "DONE",
  "seal": "潮起开门，潮落闭嘴",
  "doc_version": "0.9.31",
  "extra_pack_order": "unchanged(19)",
  "selftest": "25/25",
  "edu_gate_tests": "12/12",
  "redline": "0 violations",
  "diff0": "no drift",
  "five_site": "S1-S5 consistent",
  "chain_position": "ring8(教育域编排)",
  "same_as_law": "5th reproduction; evaluation-shape archived"
}
```

---

**封口**：潮起开门，潮落闭嘴。
**潘老师终裁**：碳基终审，仿真≠证明。
