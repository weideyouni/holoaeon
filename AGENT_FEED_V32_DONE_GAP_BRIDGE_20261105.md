# AGENT FEED V32 · 缺口进化桥（gap_bridge · 神灯×泰坦通路 + 环境自检 · 维度不变）

> **封口密语**：潮起开门，潮落闭嘴
> **证据等级**：evidence_class=simulated，仿真≠证明，碳基终裁
> **工程纪律**：BUILTIN_LAYERS不改 / VERSION不改 / layers=8不改 / diff0不漂移 / PACK_ORDER不动 / **不新增扩展包（模块级）** / 源码不碰（只通过投喂包交豆包执行）
> **版本脉络**：V28（91d7dad）→ V29（d4f25da）→ V30（3340bc1）→ V31（f4834b5, DOC=0.9.26, 五地closed）→ **V32（本包，DOC→0.9.27）**
> **需求来源**：工程生态整合复盘（RETROSPECTIVE_ECOLOGY_20261105）五枚升级锚点中三项可代码化（C/D/E），经四人组扬弃裁决构成本批；A（千问复评）与 B（Gitee 凭据）为非代码动作，不入批
> **D-11 链位自声明**：**桥梁环**（非新环）——连接 神灯 magic_lamp（W5 缺口）与 泰坦 titan_evolver（propose 入口），链位写入模块 docstring 与 CHAIN_POSITION 常量
> **第一性原理**：神灯发现缺口只能"举手"（needs_search），泰坦能 propose 却等不到喂。缺口是涨落放大点——把涨落直接接入进化原语，全息闭环的最后一段。环境自检是这条通路的路面平整度检查：路坏了，桥再好也过不去（本轮 Temp\inspect.py 实战教训代码化）。

---

## §0 需求来源（生态复盘结果 → 升级需求）

| 锚点 | 复盘发现 | 本批处置 |
|------|----------|----------|
| C | unittest skipped=3 待查因 | SkipAuditor：skipped 清单化审计工具 |
| D | Temp\inspect.py 遮蔽 stdlib，import 链路全断 | StdlibShadowGuard：cwd 杂散文件遮蔽检测，只报不删 |
| E | 神灯缺口（W5）与泰坦 propose 未打通 | GapProposer：缺口→propose 自动化通路 |
| A | 千问复评未跑 | 非代码动作，不在本批 |
| B | Gitee 凭据 publickey | 环境管理，不在本批 |

## §1 四人组扬弃式分析

### P4 持衡 / Sutskever（道）
桥的价值观：**缺口不是失败，是进化的入口**。神灯三态里 needs_search 是唯一没有下文的出口——本批给它接上下文。环境自检只报不删：审计权与处置权分离，碳基终审保留一切不可逆动作的决定权。

### P2 筑基 / Jeff Dean（法）
三段流水线：

| 段 | 类 | 职责 |
|----|----|------|
| G1 | StdlibShadowGuard | 扫描 cwd 与 sys.path[0]：常见 stdlib 同名 .py 遮蔽检测，输出污染清单（只报不删） |
| G2 | SkipAuditor | unittest 结果审计：skipped 用例清单化（-v 文本或 json），输出待查清单 |
| G3 | GapProposer | 神灯 gaps → 泰坦 propose 格式映射（capability/source/evidence/threshold 契约），一条 gap 一条 propose |

### P3 构弦 / Kavukcuoglu（术）
1. 零依赖纯标准库；不碰冻结维度；不新增扩展包（模块级，先例 V12/V25-V31）
2. 只读探测：G1 绝不删除/改名任何文件（处置权=碳基终审）
3. G3 契约字段与 titan CapabilityManifest 对齐（豆包执行时如字段名有出入允许适配，测试只测桥自身逻辑）
4. 新文件不参与 ReproHash → diff0 零漂移；API 密钥不入模块

### P1 探微 / Hassabis（器+升维）
全息机制对齐：皮肤=G1 前置路面检查（Guard 前置）；涨落放大=缺口→propose 的放大器；赫布场=propose 被 adopt 的累计信任；城邦=桥梁环注册。全息 11/11 机制在本批的角色均为"连接器"——桥不是新器官，是神经网络的新突触。

---

## §2 SkillAtlas：自动匹配相关功能技能与意义

| 模块函数 | 匹配技能/模块 | 来源 | 意义 |
|----------|---------------|------|------|
| GapProposer | titan_evolver ADOPTION_STEPS | V31 | 缺口直接进入进化合入编排，七步闭环 |
| GapProposer(上游) | magic_lamp GapDetector | V29 | 涨落放大点（缺口）的供给侧 |
| StdlibShadowGuard | machine_tool S1 基线检查 | V25 | 路面平整度=基线可信的前提 |
| StdlibShadowGuard(纪律) | dehallucination | V15 | 环境真实性校验：遮蔽即幻觉源 |
| SkipAuditor | VerificationGate | V25 | 闸门结果的透明化审计 |
| 桥梁环自声明 | D-11 链式执行层 | 纪律 | 连接器不新增环，维度不变 |

---

## §3 交付物 A：`holoaeon/gap_bridge.py`（新建，完整代码）

```python
# -*- coding: utf-8 -*-
"""gap_bridge — 缺口进化桥（V32）
D-11 链位：桥梁环（非新环）——连接 神灯 magic_lamp（W5 缺口）
与 泰坦 titan_evolver（propose 入口）。
第一性原理：缺口是涨落放大点——把涨落直接接入进化原语，
全息闭环的最后一段。环境自检是通路的路面平整度检查。
零依赖纯标准库。封口密语：潮起开门，潮落闭嘴。
红线：不新增扩展包；不碰冻结维度；G1 只报不删（处置权=碳基终审）。
"""
import json
import os
import sys

SEAL = "潮起开门，潮落闭嘴"

# D-11 链位自声明（桥梁环）
CHAIN_POSITION = {
    "ring": "bridge",
    "name": "缺口进化桥",
    "upstream": ("magic_lamp", "titan_evolver"),
    "role": "神灯缺口(W5) → 泰坦 propose 入口的最后一米",
    "note": "连接器不新增环，维度不变",
}

# 常被遮蔽的 stdlib 名（高频受害模块，可扩展）
SHADOWABLE = ("inspect", "json", "os", "sys", "time", "types",
              "test", "code", "token", "copy", "queue", "email")

# 泰坦 propose 契约（对齐 CapabilityManifest，执行时可适配字段名）
PROPOSE_FIELDS = ("capability", "source", "evidence", "threshold")


class StdlibShadowGuard:
    """G1：环境自检——stdlib 遮蔽检测（只报不删）。"""

    def __init__(self, cwd=None):
        self.cwd = cwd or os.getcwd()

    def scan(self, extra_paths=None):
        offenders = []
        checked = []
        for d in [self.cwd] + list(extra_paths or []):
            if not d or not os.path.isdir(d):
                continue
            checked.append(d)
            for name in SHADOWABLE:
                p = os.path.join(d, name + ".py")
                if os.path.exists(p):
                    offenders.append({"dir": d, "shadow": name + ".py",
                                      "stdlib": name})
        return {"ok": len(offenders) == 0, "offenders": offenders,
                "dirs_checked": checked, "action": "report_only"
                "（处置权=碳基终审，本模块不删除不改名）", "seal": SEAL}

    @staticmethod
    def unblock_hint(offenders):
        """给出处置建议（仍不执行）：改名或换 cwd。"""
        return [{"offender": o, "hint": f"rename {o['shadow']} or run from a clean cwd"}
                for o in offenders]


class SkipAuditor:
    """G2：unittest skipped 审计——清单化待查。"""

    @staticmethod
    def audit(lines):
        """输入 unittest -v 文本行，提取 skipped 用例。"""
        skips = []
        for ln in lines:
            if "skipped" in ln.lower():
                skips.append(ln.strip())
        return {"skipped_count": len(skips), "skipped": skips,
                "verdict": "needs_review" if skips else "clean",
                "seal": SEAL}


class GapProposer:
    """G3：神灯 gaps → 泰坦 propose 通路（最后一米）。"""

    def __init__(self, threshold=0.6):
        self.threshold = threshold

    def propose(self, gaps, goal, source="magic_lamp.W5"):
        """一条 gap 一条 propose（契约字段对齐 CapabilityManifest）。"""
        if isinstance(gaps, str):
            gaps = [gaps]
        props = []
        for g in gaps or []:
            props.append({"capability": g,
                          "source": source,
                          "evidence": f"wish goal: {goal}",
                          "threshold": self.threshold})
        return {"proposals": props, "count": len(props),
                "next_step": "titan_evolver adopt 编排（七步合入）",
                "seal": SEAL}

    @staticmethod
    def to_titan(proposals):
        """输出泰坦可读格式（dict 流，豆包执行时按 CapabilityManifest 适配）。"""
        return [{k: p.get(k) for k in PROPOSE_FIELDS} for p in proposals]


def main(argv):
    cmd = argv[1] if len(argv) > 1 else "chain"
    if cmd == "chain":
        print(json.dumps(CHAIN_POSITION, ensure_ascii=False, indent=1))
    elif cmd == "shadowscan":
        g = StdlibShadowGuard(sys.argv[2] if len(argv) > 2 else None)
        print(json.dumps(g.scan(), ensure_ascii=False, indent=1))
    else:
        print("usage: python -m holoaeon.gap_bridge [chain|shadowscan [dir]]")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
```

---

## §4 交付物 B：`tests/test_gap_bridge.py`（新建，完整代码）

```python
# -*- coding: utf-8 -*-
"""V32 缺口进化桥测试。零依赖，确定性断言。"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from holoaeon.gap_bridge import (CHAIN_POSITION, GapProposer,
                                 SkipAuditor, StdlibShadowGuard, SEAL)


class TestGapBridge(unittest.TestCase):
    def test_chain_position_bridge(self):
        self.assertEqual(CHAIN_POSITION["ring"], "bridge")
        self.assertIn("magic_lamp", CHAIN_POSITION["upstream"])
        self.assertIn("titan_evolver", CHAIN_POSITION["upstream"])

    def test_shadow_scan_clean_dir(self):
        with tempfile.TemporaryDirectory() as d:
            r = StdlibShadowGuard(d).scan()
            self.assertTrue(r["ok"])
            self.assertEqual(r["offenders"], [])

    def test_shadow_scan_detects_inspect(self):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "inspect.py"), "w",
                      encoding="utf-8") as f:
                f.write("# stray\n")
            r = StdlibShadowGuard(d).scan()
            self.assertFalse(r["ok"])
            self.assertEqual(r["offenders"][0]["shadow"], "inspect.py")

    def test_shadow_scan_report_only(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "json.py")
            with open(p, "w", encoding="utf-8") as f:
                f.write("# stray\n")
            StdlibShadowGuard(d).scan()
            self.assertTrue(os.path.exists(p))   # 只报不删

    def test_unblock_hint(self):
        hints = StdlibShadowGuard.unblock_hint(
            [{"dir": "x", "shadow": "inspect.py", "stdlib": "inspect"}])
        self.assertIn("rename", hints[0]["hint"])

    def test_skip_audit(self):
        r = SkipAuditor.audit(["test_a ... ok",
                               "test_b ... skipped 'reason'",
                               "test_c ... ok"])
        self.assertEqual(r["skipped_count"], 1)
        self.assertEqual(r["verdict"], "needs_review")

    def test_skip_audit_clean(self):
        r = SkipAuditor.audit(["test_a ... ok"])
        self.assertEqual(r["verdict"], "clean")

    def test_gap_proposer(self):
        r = GapProposer(threshold=0.5).propose(
            ["图数据库", "时序异常检测"], goal="康复工程整合")
        self.assertEqual(r["count"], 2)
        self.assertEqual(r["proposals"][0]["capability"], "图数据库")
        self.assertEqual(r["proposals"][0]["threshold"], 0.5)

    def test_gap_proposer_accepts_str(self):
        r = GapProposer().propose("单gap", goal="g")
        self.assertEqual(r["count"], 1)

    def test_to_titan_contract(self):
        r = GapProposer().propose(["g1"], goal="g")
        rows = GapProposer.to_titan(r["proposals"])
        self.assertEqual(set(rows[0].keys()),
                         {"capability", "source", "evidence", "threshold"})

    def test_seal_everywhere(self):
        for obj in (StdlibShadowGuard(os.getcwd()).scan(),
                    SkipAuditor.audit([]),
                    GapProposer().propose([], goal="g")):
            self.assertEqual(obj["seal"], SEAL)


if __name__ == "__main__":
    unittest.main()
```

---

## §5 维度不变声明（红线逐条对账）

| 红线 | 本包影响 |
|------|----------|
| 冻结值（BUILTIN_LAYERS/VERSION/layers/PACK_ORDER） | ✅ 全未触碰 |
| graph/scheduler/hypervector/kernel submit | ✅ 未触碰 |
| 源码不碰 | ✅ 本包即投喂包 |
| diff0 不漂移 | ✅ 新文件不参与 ReproHash |
| 小步慢走（D-13 单包投喂） | ✅ 单模块单批次 |
| append-only | ✅ 审计与 propose 记录只追加 |
| 不新增扩展包 | ✅ 模块级（先例 V12/V25-V31） |
| API 密钥纪律 | ✅ 零密钥零网络 |
| **D-11 链式执行层** | ✅ 桥梁环自声明（非新环），CHAIN_POSITION 常量 |
| **处置权分离** | ✅ G1 只报不删，删除权=碳基终审 |

---

## §6 验证清单（执行后必须全绿）

1. `python -m unittest tests.test_gap_bridge -v` → 11 例全 PASS
2. `python -m holoaeon.selftest` → 25/25 PASS
3. `scripts/v3_gate.py --json` → 32/32
4. `python -m unittest discover -s tests` → 全 OK（记录实测值；**同时用 SkipAuditor 审计 skipped=3 的三个用例，输出待查清单**）
5. `scripts/redline_scan.py` → 零违规
6. diff0 → 不漂移
7. `python -m holoaeon.gap_bridge chain` → 桥梁环自声明输出
8. `python -m holoaeon.gap_bridge shadowscan .` → 干净目录 ok=true
9. 端到端演练：StdlibShadowGuard 扫 cwd → SkipAuditor 审计主套 skipped → GapProposer 把两条真实缺口转为泰坦 propose 格式

---

## §7 执行步骤（豆包，单批单提交 · D-13）

- A. 新建 `holoaeon/gap_bridge.py`（§3 代码，一字不改）
- B. 新建 `tests/test_gap_bridge.py`（§4 代码，一字不改）
- C. 跑 §6 验证清单，记录实测值；**§6-4 的 SkipAuditor 审计结果（skipped=3 清单）写入回执 skipped_audit 字段**
- D. README×3 批次表倒序插行（V32 · 缺口进化桥 · 桥梁环 · 维度不变），顶部实测值回读刷新
- E. DOC_VERSION 0.9.26→0.9.27 + R-04 连带同步（concept_anatomy verify token / 测试断言）
- F. 单批单提交，回执 JSON
- G. 五地同步 → 回填玉安记忆 version_history
- H. **首次过桥**：取一条真实缺口（如锚点E演示用的"时序异常检测"）走 神灯→桥→泰坦 propose 全链，灯塔 lessons 记录

**前置**：V31 已五地 closed（f4834b5）。

---

## §8 回执格式

```json
{
  "batch": "V32-GAP-BRIDGE",
  "status": "DONE",
  "seal": "潮起开门，潮落闭嘴",
  "doc_version": "0.9.27",
  "extra_pack_order": "unchanged(19)",
  "selftest": "25/25",
  "gap_bridge_tests": "11/11",
  "redline": "0 violations",
  "diff0": "no drift",
  "five_site": "S1-S5 consistent",
  "chain_position": "bridge(magic_lamp <-> titan_evolver)",
  "skipped_audit": "3 items listed for review"
}
```

---

**封口**：潮起开门，潮落闭嘴。
**潘老师终裁**：碳基终审，仿真≠证明。
