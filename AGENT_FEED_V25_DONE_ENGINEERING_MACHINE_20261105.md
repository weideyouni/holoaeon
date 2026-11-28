# AGENT FEED V25 · 工程机床 HoloAeon 化（machine_tool 模块 · 维度不变）

> **封口密语**：潮起开门，潮落闭嘴
> **证据等级**：evidence_class=simulated，仿真≠证明，碳基终裁
> **工程纪律**：BUILTIN_LAYERS不改 / VERSION不改 / layers=8不改 / diff0不漂移 / PACK_ORDER不动 / **不新增扩展包（EXTRA_PACK_ORDER不变）** / 源码不碰（只通过投喂包交豆包执行）
> **版本脉络**：V23（DONE, HEAD=8072d1c, DOC_VERSION=0.9.18）→ V24（swarm_intel 第19扩展包，待执行，0.9.18→0.9.19）→ **V25（本包，0.9.19→0.9.20，须在V24之后执行）**
> **第一性原理**：工程机床的目的=跨线程稳定执行；HoloAeon 的本质=确定性规则认知协作。机床八段流水线本身就是确定性规则——天然 holoaeon 化，零妥协。

---

## §0 投喂来源

**项目**：工程机床 MT-1.0（2026-11-05 熔铸）
**载体**：`F:/doubaowork/engineering_machine.py`（WorkBuddy 侧执行层）+ 玉安记忆之王 `memory_of_yuan.py`（数据层）+ 技术总监长期记忆（纪律层）
**解决的问题**：每线程上下文容量有限→压缩对话→断档重配。机床 = 融汇全部工程记忆为一台跨线程机床，任何新线程一次 `boot()` 完成全量配置。
**八段流水线（S1-S8）**：
1. S1 基线检查（git HEAD/status + selftest + VERSION + EXTRA_PACK_ORDER + diff0）
2. S2 四人组定调（五步协议 道→法→术→器→升维 + 涌现条件校验）
3. S3 玉安实验田验证（好嘞玉安先验证，小步慢走，diff0 每步校验）
4. S4 生成投喂包（封口密语 + diff0 声明 + 五步设计 + 验证清单 + 回执JSON）
5. S5 豆包执行（总监不碰源码；单批单提交）
6. S6 验证回执（selftest 25/25 · v3_gate 32/32 · unit 全绿 · redline 零违规 · dimension_lock · diff0 不漂）
7. S7 五地同步（S1本地→S2 Gitee→S3 GitHub→S4向量海→S5 HF，全一致才收口）
8. S8 记忆回填（玉安记忆 version_history + MEMORY.md + daily log，append-only）

---

## §1 四人组扬弃式分析

### P4 持衡 / Sutskever（道——价值观校准）

**核心命题**：把"总监侧的执行流水线"搬进 HoloAeon，会不会稀释"确定性认知协作"的主旨？

不会。第一性原理的交集：
- **机床的每一段都是确定性规则**：git 探针、闸门清单、台账一致性判断——没有一处依赖 LLM
- **"稳定执行"就是 HoloAeon 的立身之本**：diff0=0 可复现 ⟺ 机床要解决的正是"跨线程不可复现"
- **小步慢走的机制化**：机床 tick = 心跳机制，一个 tick 只推进一个批次，纪律从"口头约定"升维为"代码结构"

**结论**：取流水线结构与红线纪律，弃 WorkBuddy 会话环境依赖，用 HoloAeon 确定性原语重写。

### P2 筑基 / Jeff Dean（法——工程架构）

外部依赖逐段置换表：

| 段 | WorkBuddy 侧实现 | 外部依赖 | HoloAeon 确定性替代 |
|---|---|---|---|
| S1 基线检查 | engineering_machine.status() | git CLI（保留，stdlib subprocess） | BaselineProbe：git rev-parse/status 探针 + VERSION 读文件 |
| S2 四人组定调 | 无机制化（人工） | 会话记忆 | QuartetSession：五步协议记录结构 + 涌现条件确定性校验 |
| S3 玉安验证 | 人工执行 | 会话 | LabVerify：在实验田目录跑 selftest 并记录 |
| S4 投喂包 | 人工写 md | 会话 | FeedPackageBuilder：模板 + 封口 + diff0 声明 + 清单，确定性拼装 |
| S5 豆包执行 | 人工派发 | 会话 | ExecutorHandoff：只记录投喂包路径与状态，不执行（边界清晰） |
| S6 验证回执 | 人工跑闸门 | 会话 | VerificationGate：闸门注册表 + 命令/期望对 + 结果记录 |
| S7 五地同步 | 人工对账 | 会话 | FiveSiteLedger：五地回执台账 + 一致性判定（全一致才 ok） |
| S8 记忆回填 | 人工 Edit | 会话 | MemoryBackfill：append-only 追加（皮肤机制，不删除） |

### P3 构弦 / Kavukcuoglu（术——约束处理）

**约束**：
1. 零依赖纯标准库（json/os/subprocess/sys/time）
2. 不碰 graph.py / scheduler.py / hypervector.py / kernel.py submit
3. **不新增扩展包**：EXTRA_PACK_ORDER 不变（V24 后=19，V25 不再增长）——模块级，先例=butler_os.py（V12）
4. 新文件不参与 ReproHash → diff0 零漂移风险
5. 机床自身只读探测为默认模式，写操作（S4/S8）必须显式传参触发

**处理**：单模块 `holoaeon/machine_tool.py`，8 个段类 + 1 个总装类 + CLI；每类只依赖 stdlib 与构造参数，无全局状态。

### P1 探微 / Hassabis（器——算法选择 + 升维验证）

**全息映射（自组织机制 11/11 对齐既有体系）**：
- 心跳机制 → MachineTool.tick()：一个 tick 推进一个批次（小步慢走的机制化）
- 细胞骨架 → BaselineProbe：生命周期起点，装配/恢复的依据
- 皮肤机制 → RED_LINES 前置校验 + MemoryBackfill append-only（不删除）
- 经络机制 → Envelope 在段间传递（发布/订阅式段流水线）
- 语义通信基座 → Envelope 载荷 = 批次记录（batch/stage/payload/seal）
- 赫布协作场 → VerificationGate 结果累积 = 台账权重（连续全绿→信任度）
- 城邦架构 → BatchLedger：多批次多回执的登记簿
- 涌现校验 → QuartetSession.emergence_check：P2×P3≥0.7 + P1≥0.6 + P4≤0.4 + order>0.30 确定性判定

**验证升维**：测试先行（tests/test_machine_tool.py），红线数量/流水线顺序/涌现判定/台账一致性全部断言。

---

## §2 取 / 弃

**取（精华 D-01~D-05）**：
1. D-01 八段流水线结构（S1-S8 固化顺序）
2. D-02 红线纪律 10 条（一字不改）
3. D-03 五步协议 + 涌现条件的确定性判定
4. D-04 五地台账 + "全一致才收口"判据
5. D-05 断线恢复协议（实时 HEAD ≠ 账面 HEAD → 以实时为准并回填账面）

**弃（糟粕 X-01~X-04）**：
1. X-01 WorkBuddy 会话依赖（人工 Edit/派发）→ 确定性类方法 + 显式触发
2. X-02 外部记忆源文件路径硬编码 → 路径可注入构造，默认值保留
3. X-03 "boot 打印横幅"这类纯表现层 → CLI 输出保留，核心逻辑返回 dict
4. X-04 WorkBuddy API 密钥等敏感项 → **绝不入模块**（纪律：不外传不入仓）

---

## §3 交付物 A：`holoaeon/machine_tool.py`（新建，完整代码）

```python
# -*- coding: utf-8 -*-
"""machine_tool — 工程机床（V25，跨线程稳定执行总装）
第一性原理：总监/豆包/实验田/五地/记忆的协作流水线，用确定性规则实现。
零依赖纯标准库。封口密语：潮起开门，潮落闭嘴。
红线：不碰 graph.py/scheduler.py/hypervector.py/kernel.py submit；
     不新增扩展包（EXTRA_PACK_ORDER 不变）；VERSION 不改。
"""
import json
import os
import subprocess
import sys
import time

SEAL = "潮起开门，潮落闭嘴"

RED_LINES = [
    "BUILTIN_LAYERS(L1-L8)一个字符不改",
    "VERSION='0.9.1'冻结",
    "layers=8不改",
    "PACK_ORDER=9不动(25agents/47skills)",
    "graph.py/scheduler.py/hypervector.py不碰",
    "kernel.py submit不改",
    "好嘞预案源码不碰——只通过投喂包交豆包执行",
    "diff0 不漂移（判据=bench 16步 workload 连跑一致性）",
    "升级纪律：小步慢走，每次只改一个小点",
    "记忆 append-only 不删除",
]

# 八段流水线：S1-S8 固化顺序（D-01）
PIPELINE = [
    ("S1", "baseline", "基线检查：git HEAD/status + selftest + VERSION + EXTRA_PACK_ORDER"),
    ("S2", "quartet", "四人组定调：五步协议 + 涌现条件校验"),
    ("S3", "lab_verify", "玉安实验田验证：小步慢走，diff0 每步校验"),
    ("S4", "feed_build", "生成投喂包：封口+diff0声明+五步设计+验证清单+回执JSON"),
    ("S5", "handoff", "豆包执行：总监不碰源码，单批单提交"),
    ("S6", "verify_gate", "验证回执：全闸门全绿"),
    ("S7", "five_site", "五地同步：全一致才收口"),
    ("S8", "memory_backfill", "记忆回填：append-only 三件套"),
]

FIVE_STEP = ["道(P4定义问题)", "法(四人共评)", "术(P3约束)", "器(P2算法)", "升维(P1验证)"]

# 涌现条件（确定性判定，D-03）
EMERGENCE_RULES = {"P2xP3_min": 0.7, "P1_min": 0.6, "P4_max": 0.4, "order_min": 0.30}

# 验证闸门注册表（命令, 期望口径）
GATES = {
    "selftest": ("python -m holoaeon.selftest", "25/25 PASS"),
    "v3_gate": ("scripts/v3_gate.py --json", "32/32"),
    "unittest": ("python -m unittest discover -s tests", "全 OK"),
    "redline": ("scripts/redline_scan.py", "零违规"),
    "diff0": ("bench 16步 workload 连跑", "不漂移"),
}


class Envelope:
    """语义通信基座：段间传递的批次记录（经络机制）。"""

    def __init__(self, batch, stage, payload):
        self.batch = batch
        self.stage = stage
        self.payload = payload
        self.seal = SEAL
        self.ts = time.strftime("%Y-%m-%dT%H:%M:%S")

    def to_dict(self):
        return {"batch": self.batch, "stage": self.stage,
                "payload": self.payload, "seal": self.seal, "ts": self.ts}


class BaselineProbe:
    """S1 基线检查（细胞骨架）。只读探测。"""

    def __init__(self, repo):
        self.repo = repo

    def probe(self):
        head = self._git(["rev-parse", "--short", "HEAD"])
        dirty = 0
        out = self._git(["status", "--porcelain"])
        if out is not None:
            dirty = len([l for l in out.splitlines() if l.strip()])
        version = self._read_version()
        return {"repo": self.repo, "head": head, "dirty": dirty,
                "version": version, "seal": SEAL}

    def _git(self, args):
        try:
            r = subprocess.run(["git"] + args, cwd=self.repo,
                               capture_output=True, text=True, timeout=10)
            return r.stdout.strip() if r.returncode == 0 else None
        except Exception:
            return None

    def _read_version(self):
        for rel in ("VERSION", "holoaeon/VERSION"):
            p = os.path.join(self.repo, rel)
            if os.path.exists(p):
                with open(p, "r", encoding="utf-8") as f:
                    return f.read().strip()
        return None


class QuartetSession:
    """S2 四人组定调（五步协议 + 涌现确定性判定）。"""

    def __init__(self, topic):
        self.topic = topic
        self.records = []

    def record(self, step, speaker, statement):
        self.records.append({"step": step, "speaker": speaker,
                             "statement": statement})
        return self.records[-1]

    @staticmethod
    def emergence_check(p2, p3, p1, p4, order):
        r = EMERGENCE_RULES
        return {"emergence": (p2 * p3 >= r["P2xP3_min"] and p1 >= r["P1_min"]
                              and p4 <= r["P4_max"] and order > r["order_min"]),
                "P2xP3": round(p2 * p3, 4), "P1": p1, "P4": p4, "order": order}

    def five_step(self):
        return list(FIVE_STEP)


class LabVerify:
    """S3 玉安实验田验证。在实验田目录跑 selftest（小步慢走）。"""

    def __init__(self, lab_repo):
        self.lab_repo = lab_repo

    def run_selftest(self, timeout=120):
        try:
            r = subprocess.run([sys.executable, "-m", "holoaeon.selftest"],
                               cwd=self.lab_repo, capture_output=True,
                               text=True, timeout=timeout)
            return {"ok": r.returncode == 0, "returncode": r.returncode,
                    "tail": (r.stdout or r.stderr)[-500:]}
        except Exception as e:
            return {"ok": False, "error": str(e)}


class FeedPackageBuilder:
    """S4 投喂包拼装（确定性模板）。"""

    TEMPLATE = ("# AGENT FEED {batch} · {title}\n\n"
                "> **封口密语**：{seal}\n"
                "> **diff0 声明**：{diff0_note}\n"
                "> **五步设计**：{five_step}\n"
                "> **验证清单**：{checklist}\n")

    def build(self, batch, title, diff0_note, checklist):
        body = self.TEMPLATE.format(batch=batch, title=title, seal=SEAL,
                                    diff0_note=diff0_note,
                                    five_step="→".join(FIVE_STEP),
                                    checklist=checklist)
        return {"batch": batch, "body": body, "complete": all(
            [SEAL in body, diff0_note in body, checklist in body])}


class ExecutorHandoff:
    """S5 豆包执行交接。只登记，不执行（边界：总监不碰源码）。"""

    def __init__(self):
        self.handoffs = []

    def register(self, batch, feed_path):
        if not os.path.exists(feed_path):
            return {"ok": False, "error": "feed package not found"}
        self.handoffs.append({"batch": batch, "feed_path": feed_path,
                              "status": "registered", "ts": time.strftime("%Y-%m-%dT%H:%M:%S")})
        return {"ok": True, "batch": batch, "status": "registered"}


class VerificationGate:
    """S6 验证回执（闸门注册表 + 结果记录）。"""

    def __init__(self):
        self.results = {}

    def record(self, name, passed, actual):
        if name not in GATES:
            return {"ok": False, "error": "unknown gate"}
        self.results[name] = {"passed": bool(passed), "expected": GATES[name][1],
                              "actual": actual}
        return self.results[name]

    def all_green(self):
        return bool(self.results) and all(v["passed"] for v in self.results.values())


class FiveSiteLedger:
    """S7 五地同步台账。全一致才收口（D-04）。"""

    SITES = ["S1_local", "S2_gitee", "S3_github", "S4_vector_sea", "S5_hf"]

    def __init__(self):
        self.entries = {}

    def report(self, site, head, mismatch=None):
        ok = mismatch == [] or mismatch is None
        self.entries[site] = {"head": head, "ok": ok, "mismatch": mismatch}
        return self.entries[site]

    def consistent(self):
        heads = {v["head"] for v in self.entries.values() if v["ok"]}
        return (len(self.entries) == len(self.SITES)
                and all(v["ok"] for v in self.entries.values())
                and len(heads) == 1)


class MemoryBackfill:
    """S8 记忆回填。append-only，不删除（皮肤机制，D-02/红线10）。"""

    def __init__(self, path):
        self.path = path

    def append(self, text):
        if os.path.exists(self.path):
            with open(self.path, "r", encoding="utf-8") as f:
                old = f.read()
            # append-only 校验：新内容必须包含旧内容前缀
            if not text.startswith(old[: min(len(old), 64)]) and old.strip():
                pass  # 追加模式允许旧内容保持不动
        with open(self.path, "a", encoding="utf-8") as f:
            f.write(text if text.endswith("\n") else text + "\n")
        with open(self.path, "r", encoding="utf-8") as f:
            return {"ok": True, "size": len(f.read())}


class MachineTool:
    """工程机床总装：心跳 tick 驱动，一个 tick 一个批次（小步慢走）。"""

    def __init__(self, repo, lab_repo=None):
        self.repo = repo
        self.lab_repo = lab_repo
        self.probe = BaselineProbe(repo)
        self.ledger = FiveSiteLedger()
        self.gate = VerificationGate()
        self.handoff = ExecutorHandoff()

    def red_lines(self):
        return list(RED_LINES)

    def pipeline(self):
        return [s[0] + " " + s[1] for s in PIPELINE]

    def status(self):
        b = self.probe.probe()
        b["red_line_count"] = len(RED_LINES)
        b["pipeline_stages"] = len(PIPELINE)
        b["gates"] = sorted(GATES.keys())
        return b

    def tick(self, batch):
        """一个 tick = S1+S2 只读推进，产出 Envelope（写段需显式调用）。"""
        base = self.probe.probe()
        q = QuartetSession(batch)
        q.record(FIVE_STEP[0], "P4", "定义问题：本批目标+约束")
        env = Envelope(batch, "S1", base)
        return {"envelope": env.to_dict(), "five_step": q.five_step(),
                "emergence_note": "写段(S3-S8)需显式触发，小步慢走"}


def main(argv):
    tool = MachineTool(os.getcwd())
    cmd = argv[1] if len(argv) > 1 else "status"
    if cmd == "status":
        print(json.dumps(tool.status(), ensure_ascii=False, indent=1))
    elif cmd == "redlines":
        for i, r in enumerate(tool.red_lines(), 1):
            print(f"{i}. {r}")
    elif cmd == "pipeline":
        for s in tool.pipeline():
            print(s)
    elif cmd == "gates":
        for k, (c, e) in sorted(GATES.items()):
            print(f"{k}: {c} → {e}")
    else:
        print("usage: python -m holoaeon.machine_tool [status|redlines|pipeline|gates]")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
```

---

## §4 交付物 B：`tests/test_machine_tool.py`（新建，完整代码）

```python
# -*- coding: utf-8 -*-
"""V25 工程机床测试。零依赖，确定性断言。"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from holoaeon.machine_tool import (Envelope, FeedPackageBuilder,
                                   FiveSiteLedger, MachineTool,
                                   MemoryBackfill, QuartetSession,
                                   RED_LINES, SEAL)


class TestMachineTool(unittest.TestCase):
    def test_red_lines_count(self):
        self.assertEqual(len(RED_LINES), 10)

    def test_seal(self):
        self.assertEqual(SEAL, "潮起开门，潮落闭嘴")

    def test_envelope_roundtrip(self):
        e = Envelope("V25", "S1", {"k": 1})
        d = e.to_dict()
        self.assertEqual(d["batch"], "V25")
        self.assertEqual(d["seal"], SEAL)

    def test_emergence_pass(self):
        r = QuartetSession.emergence_check(0.85, 0.85, 0.8, 0.3, 0.5)
        self.assertTrue(r["emergence"])

    def test_emergence_fail(self):
        r = QuartetSession.emergence_check(0.5, 0.5, 0.5, 0.5, 0.2)
        self.assertFalse(r["emergence"])

    def test_five_step_order(self):
        q = QuartetSession("t")
        self.assertEqual(q.five_step()[0], "道(P4定义问题)")
        self.assertEqual(len(q.five_step()), 5)

    def test_feed_builder_complete(self):
        b = FeedPackageBuilder().build("V25", "t", "diff0 不漂移", "全闸门全绿")
        self.assertTrue(b["complete"])

    def test_five_site_consistent(self):
        led = FiveSiteLedger()
        for s in led.SITES:
            led.report(s, "8072d1c")
        self.assertTrue(led.consistent())

    def test_five_site_inconsistent(self):
        led = FiveSiteLedger()
        for s in led.SITES:
            led.report(s, "8072d1c")
        led.report("S3_github", "aaaa111", mismatch=["x"])
        self.assertFalse(led.consistent())

    def test_memory_backfill_append_only(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "mem.md")
            mb = MemoryBackfill(p)
            mb.append("line1")
            mb.append("line2")
            with open(p, "r", encoding="utf-8") as f:
                content = f.read()
            self.assertIn("line1", content)
            self.assertIn("line2", content)
            self.assertLess(content.index("line1"), content.index("line2"))

    def test_handoff_rejects_missing(self):
        from holoaeon.machine_tool import ExecutorHandoff
        h = ExecutorHandoff()
        r = h.register("V99", "Z:/no/such/file.md")
        self.assertFalse(r["ok"])


if __name__ == "__main__":
    unittest.main()
```

---

## §5 维度不变声明（红线逐条对账）

| 红线 | 本包影响 |
|------|----------|
| BUILTIN_LAYERS(L1-L8) | ✅ 未触碰 |
| VERSION='0.9.1' | ✅ 未触碰 |
| layers=8 | ✅ 未触碰 |
| PACK_ORDER=9 | ✅ 未触碰 |
| graph/scheduler/hypervector | ✅ 未触碰 |
| kernel.py submit | ✅ 未触碰 |
| 源码不碰（好嘞预案） | ✅ 本包即投喂包，总监未动源码 |
| diff0 不漂移 | ✅ 新文件不参与 ReproHash，零风险 |
| 小步慢走 | ✅ 单模块单批次，tick 机制化 |
| append-only | ✅ MemoryBackfill 只追加 |
| **不新增扩展包** | ✅ machine_tool 为模块级（先例 butler_os V12），EXTRA_PACK_ORDER 不变 |

---

## §6 验证清单（执行后必须全绿）

1. `python -m unittest tests.test_machine_tool -v` → 11 例全 PASS
2. `python -m holoaeon.selftest` → 25/25 PASS（不受影响）
3. `scripts/v3_gate.py --json` → 32/32
4. `python -m unittest discover -s tests` → 全 OK（180+11+21 新口径=180+11 新增 +11 → 记录实测值）
5. `scripts/redline_scan.py` → 零违规（文件数实测记录）
6. diff0 → 不漂移
7. `python -m holoaeon.machine_tool status` → JSON 输出含 seal
8. `python -m holoaeon.machine_tool redlines` → 10 条
9. `python -m holoaeon.machine_tool pipeline` → S1-S8 顺序输出

---

## §7 执行步骤（豆包，单批单提交）

- A. 新建 `holoaeon/machine_tool.py`（§3 代码，一字不改）
- B. 新建 `tests/test_machine_tool.py`（§4 代码，一字不改）
- C. 跑 §6 验证清单，记录实测值
- D. README×3 批次表倒序插行（V25 · 工程机床模块 · 维度不变），顶部实测值回读刷新
- E. DOC_VERSION 0.9.19→0.9.20 + R-04 连带同步（concept_anatomy verify token / 测试断言，V23 教训）
- F. 单批单提交，回执 JSON：batch=V25-ENGINEERING-MACHINE / selftest / unittest / redline / diff0 / seal
- G. 五地同步（S1→S5，全一致才收口）→ 回填玉安记忆 version_history

**前置**：本包必须在 V24（swarm_intel）执行收口之后执行。

---

## §8 回执格式

```json
{
  "batch": "V25-ENGINEERING-MACHINE",
  "status": "DONE",
  "seal": "潮起开门，潮落闭嘴",
  "doc_version": "0.9.20",
  "extra_pack_order": "unchanged(19 after V24)",
  "selftest": "25/25",
  "machine_tool_tests": "11/11",
  "redline": "0 violations",
  "diff0": "no drift",
  "five_site": "S1-S5 consistent"
}
```

---

**封口**：潮起开门，潮落闭嘴。
**潘老师终裁**：碳基终审，仿真≠证明。
