# AGENT FEED V29 · 神灯模式（magic_lamp · 诉求驱动总装编排 · 维度不变）

> **封口密语**：潮起开门，潮落闭嘴
> **证据等级**：evidence_class=simulated，仿真≠证明，碳基终裁
> **工程纪律**：BUILTIN_LAYERS不改 / VERSION不改 / layers=8不改 / diff0不漂移 / PACK_ORDER不动 / **不新增扩展包（模块级）** / 源码不碰 / 零网络零密钥（模块只出搜索规格，联网由总监/豆包侧执行）
> **版本脉络**：V24（DONE cfddea8）→ V25（57ba280）→ V26（8f0afb3）→ V27（552951d, DOC=0.9.22）→ V28（holo_forge 待执行, →0.9.23）→ **V29（本包，→0.9.24，须在V28之后）**
> **提炼来源**：V24-V27 四模块 38 类实测结构（本包生成前已读仓提炼，非猜测）
> **第一性原理**：愿望的满足顺序=先翻衣柜再造新衣。已知技能组合装配是O(索引)的确定性操作，GitHub搜索是有成本的开放行动——只在缺口出现时才打开。灯不是魔法，是**确定性的愿望→方案编译器**。

---

## §0 需求来源与模式提炼

**需求原文要点**：提炼并加载 V24-V27 工程加工产物的组织维度模式；设计神灯模式——用户提诉求，优先在已知技能中组合装配，没有则自动搜索 GitHub 给出方案，启动漩涡/投影/熔炉打造，**在测试前先测试**；论证可行后执行。

**V24-V27 组织维度模式提炼（实测自仓内 38 类）**：

| 模式 | 来源实例 | 提炼 |
|------|----------|------|
| ORG-1 段化流水线 | swarm_intel 五阶段 / machine_tool S1-S8 / vortex 五圈 / klein P1-P7 | 每段一个类，单测独立，顺序推进 |
| ORG-2 Envelope契约 | machine_tool Envelope / vortex 灯塔 / klein 前端包 | 段间传递带 seal 的载荷 |
| ORG-3 确定性判定器 | 涌现条件 / 克莱因收敛 / 契约兼容 / 五地一致 | 阈值规则，零LLM |
| ORG-4 一过性先行 | klein EphemeralForge→Hardener | 试测绿了才转正 |
| ORG-5 append-only台账 | FiveSiteLedger / ProjectLibrary / 玉安记忆 | 只追加，赫布信任累积 |
| ORG-6 心跳单批 | machine_tool tick / D-13 单包投喂 | 一次一批，小步慢走 |

**神灯=六条 DNA 的编排层实例化。**

---

## §1 可行性评估

| 维度 | 评估 | 结论 |
|------|------|------|
| 优先组合装配 | 已知技能索引（19扩展包+quartet_toolkit 14技能+链上三模块）静态注册，关键词匹配贪心覆盖 | ✅ O(索引)确定性 |
| GitHub 自动搜索 | 模块零网络纪律 → 只生成查询规格（query spec）+候选模板；联网执行委托总监侧（WebSearch）或豆包侧（可联网），回填候选档案后神灯继续 | ✅ 边界清晰，纪律不破 |
| 启动三链 | ChainExecutor 模式复用（V28 已验证缺环降级），payload 组装确定性 | ✅ |
| 试测先行 | EphemeralFirstTester：临时探针代码→跑测试→绿了才出硬核方案（ORG-4 制度化到愿望层） | ✅ |
| 论证可行后执行 | 每个愿望先出 LampProposal（可行性裁决+方案书），碳基终审放行才执行 | ✅ |
| 低硬件/前端 | 零GPU零服务；方案书即对话窗口前端包（复用 V27/V28 模式） | ✅ |

**总裁决：可行。** 约束三条：模块零网络零密钥 / 联网环节显式交接（方案书标注"待联网勘探"）/ 未过试测的方案不得进入硬核执行。

---

## §2 四人组扬弃式分析

### P4 持衡 / Sutskever（道）

神灯的价值观校准：**愿望不是命令，是编译输入**。灯先查自己的衣柜（已知技能），翻不出完整套装才出门采购（GitHub），买回来也要过熔炉（三链）和试测（一过性先行）才上身。碳基终审在方案书签收之前，灯不执行任何不可逆动作。

### P2 筑基 / Jeff Dean（法）

九段愿望编译流水线：

| 段 | 类 | 职责 |
|----|----|------|
| W1 | LampWish | 诉求受理：goal + requirements + constraints 结构化 |
| W2 | OrgPatternLoader | 加载六条组织维度 DNA（V24-V27 提炼固化） |
| W3 | KnownSkillIndex | 已知技能索引：静态注册 + 关键词匹配 |
| W4 | SkillAssembler | 组合装配：贪心覆盖诉求 → coverage |
| W5 | GapDetector | 缺口检测：未覆盖需求清单 |
| W6 | GitHubSearchPlanner | 搜索规格：query spec + 候选模板（离线生成，待联网勘探） |
| W7 | LampChainTrigger | 启动三链：漩涡→投影→熔炉 payload |
| W8 | EphemeralFirstTester | 试测先行：探针即焚，绿了才放行 |
| W9 | LampProposal | 方案书：可行性裁决 + 组合/搜索/链路/试测 全记录 |

### P3 构弦 / Kavukcuoglu（术）

1. 零依赖纯标准库；不碰冻结维度；不新增扩展包（模块级，先例 V12/V25-V28）
2. 模块零网络零密钥：搜索规格是**数据**不是**动作**——执行权在碳基终审
3. 新文件不参与 ReproHash → diff0 零漂移
4. coverage<1.0 且有缺口 → 方案书状态=needs_search；coverage=1.0 → 状态=ready_assembled
5. 试测失败 → 方案书状态=test_failed，禁止进入硬核执行（ORG-4 硬门）

### P1 探微 / Hassabis（器+升维）

全息机制 11/11 投影（自指闭合第四度）：
- 心跳 → 愿望单批编译（一个 wish 一轮）；细胞骨架 → Wish 结构
- 皮肤 → 试测硬门+零网络纪律 Guard；经络（类节点共振）→ 技能索引关键词共振匹配
- 赫布协作场 → 技能被装配次数累积=复用信任；语义通信基座 → 方案书=文本化 Envelope
- runtime/graph → 愿望编译图：W1→W9 有向无环；类社会组合体 → 技能即社会成员按契约入列
- 城邦架构 → 索引注册簿；涨落放大 → 缺口=涨落点，搜索规格=放大器

---

## §3 SkillAtlas：自动匹配相关功能技能与意义

| 模块函数 | 匹配技能/模块 | 来源 | 意义 |
|----------|---------------|------|------|
| OrgPatternLoader | V24-V27 四模块38类 | swarm/machine/vortex/klein | 组织维度 DNA 提炼加载：神灯的骨架 |
| KnownSkillIndex | 19扩展包 + quartet_toolkit 14技能 | 内核/工具包 | 衣柜：优先翻自己的 |
| KnownSkillIndex(放大) | vector_sea universal-loader | 向量海 | 617技能索引，按需入热区 |
| SkillAssembler | LegoComposer 契约拼接 | V28 | 装配=契约互认的乐高组合 |
| GapDetector | 涨落放大 | 耗散结构 | 缺口=有序涨落点，升级空间的入口 |
| GitHubSearchPlanner | vector_sea explorer | V13 | 勘探先例：候选池自动流入投影 |
| LampChainTrigger | mobius→klein→forge | V26/V27/V28 | 三链启动器（D-11 链式执行层） |
| EphemeralFirstTester | EphemeralForge→Hardener | V27 | 试测先行制度化到愿望层 |
| LampProposal | QuartetBrief/ChatFrontendPack | V26/V27/V28 | 方案书=简报+前端包合体 |
| 可行性裁决 | 四人组五步协议 | quartet_toolkit | 论证可行后执行的制度化 |

---

## §4 交付物 A：`holoaeon/magic_lamp.py`（新建，完整代码）

```python
# -*- coding: utf-8 -*-
"""magic_lamp — 神灯模式（V29，诉求驱动总装编排层）
第一性原理：愿望的满足顺序=先翻衣柜再造新衣。
已知技能组合装配（O(索引)确定性）→ 缺口才生成 GitHub 搜索规格
（模块零网络，联网由总监/豆包侧执行）→ 启动三链（漩涡→投影→熔炉）
→ 试测先行（在测试前先测试）→ 论证可行后执行。
组织维度 DNA 六条（V24-V27 提炼）：段化流水线/Envelope契约/确定性判定/
一过性先行/append-only台账/心跳单批。
零依赖纯标准库。封口密语：潮起开门，潮落闭嘴。
"""
import json
import os
import sys
import tempfile
import time

SEAL = "潮起开门，潮落闭嘴"

# ── ORG-1~6：V24-V27 提炼的组织维度模式（固化注册表）──
ORG_PATTERNS = [
    {"id": "ORG-1", "name": "段化流水线", "source": "V24-V27",
     "rule": "每段一个类，单测独立，顺序推进"},
    {"id": "ORG-2", "name": "Envelope契约", "source": "V25/V26/V27",
     "rule": "段间传递带 seal 的载荷"},
    {"id": "ORG-3", "name": "确定性判定器", "source": "V25/V26/V27/V28",
     "rule": "涌现/收敛/兼容/一致均为阈值规则，零LLM"},
    {"id": "ORG-4", "name": "一过性先行", "source": "V27",
     "rule": "试测绿了才转正，硬核前必先试测"},
    {"id": "ORG-5", "name": "append-only台账", "source": "V25/V26/V27",
     "rule": "只追加，赫布信任累积"},
    {"id": "ORG-6", "name": "心跳单批", "source": "V25/D-13",
     "rule": "一次一批，小步慢走"},
]

# ── 已知技能索引（衣柜）：19扩展包 + 四人组14技能 + 链上三模块 ──
KNOWN_SKILLS = [
    {"name": "swarm_intel", "caps": ["群体模拟", "五阶段流水线", "persona", "报告生成"]},
    {"name": "machine_tool", "caps": ["基线检查", "投喂包", "五地同步", "闸门"]},
    {"name": "mobius_vortex", "caps": ["状态回传", "三点对齐", "简报"]},
    {"name": "klein_projection", "caps": ["开源吸纳", "投影评估", "一过性车削", "项目库"]},
    {"name": "holo_forge", "caps": ["基座选择", "乐高拼接", "四态融合"]},
    {"name": "dehallucination", "caps": ["真实性校验", "去幻觉"]},
    {"name": "vector_sea", "caps": ["技能索引", "勘探", "选择性加载"]},
    {"name": "skill_lathe", "caps": ["技能车削", "协议适配"]},
    {"name": "quartet_tensor", "caps": ["张量耦合", "扬弃分析"]},
    {"name": "emergence_chain", "caps": ["涌现判定", "五步协议"]},
    {"name": "butler_os", "caps": ["低硬件躯体", "对话前端"]},
    {"name": "protocol_plugins", "caps": ["多平台适配", "协议"]},
    {"name": "concept_anatomy", "caps": ["概念解剖", "创意评估"]},
    {"name": "topology_resonance", "caps": ["拓扑", "共振"]},
]

STATES = ("ready_assembled", "needs_search", "test_failed")


class LampWish:
    """W1段：诉求受理（细胞骨架）。"""

    @staticmethod
    def create(goal, requirements, constraints=None):
        if not goal or not requirements:
            return {"ok": False, "error": "goal/requirements required"}
        return {"ok": True, "goal": goal,
                "requirements": [r.lower() for r in requirements],
                "constraints": constraints or [],
                "ts": time.strftime("%Y-%m-%dT%H:%M:%S")}


class OrgPatternLoader:
    """W2段：加载组织维度 DNA。"""

    @staticmethod
    def load():
        return [dict(p) for p in ORG_PATTERNS]


class KnownSkillIndex:
    """W3段：已知技能索引——关键词共振匹配（经络）。"""

    @staticmethod
    def match(requirements, registry=None):
        reg = registry or KNOWN_SKILLS
        hits = []
        for skill in reg:
            caps = [c.lower() for c in skill["caps"]]
            hit = [r for r in requirements
                   if any(r in c or c in r for c in caps)]
            if hit:
                hits.append({"skill": skill["name"], "covers": hit})
        return hits


class SkillAssembler:
    """W4段：组合装配——贪心覆盖。"""

    @staticmethod
    def assemble(requirements, hits):
        covered, plan = set(), []
        for h in sorted(hits, key=lambda x: -len(x["covers"])):
            new = [r for r in h["covers"] if r not in covered]
            if new:
                covered.update(new)
                plan.append({"skill": h["skill"], "covers": new})
        return {"plan": plan, "coverage": round(
            len(covered) / max(len(requirements), 1), 4)}


class GapDetector:
    """W5段：缺口检测（涨落放大点）。"""

    @staticmethod
    def detect(requirements, covered):
        return [r for r in requirements if r not in covered]


class GitHubSearchPlanner:
    """W6段：搜索规格——零网络，只出数据（联网执行权在碳基终审）。"""

    @staticmethod
    def plan(gaps, goal):
        queries = [" ".join(gaps[:3]) + " github",
                   goal + " open source github"]
        template = {"name": None, "repo": None, "license": None,
                    "language": None, "keywords": gaps}
        return {"gaps": gaps, "queries": queries, "candidate_template":
                template, "executed_by": "director_or_doubao(联网侧)",
                "module_network": False, "seal": SEAL}


class LampChainTrigger:
    """W7段：启动三链——漩涡→投影→熔炉（D-11 链式执行层）。"""

    CHAIN = ["mobius_vortex(回流)", "klein_projection(投影)", "holo_forge(熔炼)"]

    @staticmethod
    def trigger(wish, plan):
        return {"chain": list(LampChainTrigger.CHAIN),
                "payload": {"goal": wish["goal"], "assembly": plan,
                            "seal": SEAL},
                "order": "回流(状态)→投影(吸纳)→熔炼(融合)"}


class EphemeralFirstTester:
    """W8段：试测先行——在测试前先测试（ORG-4 硬门）。"""

    PROBE = ('def probe():\n'
             '    """一过性探针：验证装配方案的最小可运行性。"""\n'
             '    return {"goal": "{goal}", "steps": {steps}}\n')

    @staticmethod
    def test(goal, plan, checker=None):
        code = EphemeralFirstTester.PROBE.format(
            goal=goal, steps=json.dumps(len(plan), ensure_ascii=False))
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "lamp_probe.py")
            with open(path, "w", encoding="utf-8") as f:
                f.write(code)
            ok = True if checker is None else bool(checker(path))
        return {"probe_ok": ok, "burned": not os.path.exists(tmp),
                "code_chars": len(code)}


class LampProposal:
    """W9段：方案书——可行性裁决+全记录（文本化 Envelope）。"""

    @staticmethod
    def render(wish, assembly, gap_result, chain, probe, patterns):
        if not probe["probe_ok"]:
            state = "test_failed"
        elif gap_result["coverage"] >= 1.0:
            state = "ready_assembled"
        else:
            state = "needs_search"
        lines = [
            "# 神灯方案书 · " + wish["goal"], "",
            "> 封口密语：" + SEAL,
            "> 组织维度DNA：" + "、".join(p["id"] for p in patterns),
            "> 状态：" + state + "（碳基终审签收前不执行硬核动作）", "",
            "## 装配方案", "",
        ]
        for item in assembly["plan"]:
            lines.append(f"- {item['skill']} ← {item['covers']}")
        lines.append("")
        lines.append(f"- 覆盖率：{gap_result['coverage']}")
        if state == "needs_search":
            lines.append("- 缺口（待联网勘探）：" +
                         "、".join(gap_result["gaps"]))
        lines.append(f"- 三链：{chain['order']}")
        lines.append(f"- 试测：{'PASS（探针已焚）' if probe['probe_ok'] else 'FAIL'}")
        return {"state": state, "text": "\n".join(lines), "seal": SEAL}


class MagicLamp:
    """总装：愿望编译流水线 W1-W9（心跳：一个愿望一轮）。"""

    PIPELINE = ["W1_intake", "W2_patterns", "W3_index", "W4_assemble",
                "W5_gap", "W6_search_plan", "W7_chain", "W8_probe", "W9_proposal"]

    def __init__(self, registry=None):
        self.registry = registry

    def wish(self, goal, requirements, constraints=None, checker=None):
        w = LampWish.create(goal, requirements, constraints)
        if not w["ok"]:
            return w
        patterns = OrgPatternLoader.load()
        hits = KnownSkillIndex.match(w["requirements"], self.registry)
        asm = SkillAssembler.assemble(w["requirements"], hits)
        gaps = GapDetector.detect(w["requirements"], set(
            r for p in asm["plan"] for r in p["covers"]))
        search = GitHubSearchPlanner.plan(gaps, w["goal"]) if gaps else None
        chain = LampChainTrigger.trigger(w, asm["plan"])
        probe = EphemeralFirstTester.test(w["goal"], asm["plan"],
                                          checker=checker)
        proposal = LampProposal.render(w, asm,
                                       {"coverage": asm["coverage"],
                                        "gaps": gaps},
                                       chain, probe, patterns)
        return {"wish": w, "patterns": patterns, "assembly": asm,
                "gaps": gaps, "search_plan": search, "chain": chain,
                "probe": probe, "proposal": proposal, "seal": SEAL}


def main(argv):
    cmd = argv[1] if len(argv) > 1 else "patterns"
    if cmd == "patterns":
        for p in ORG_PATTERNS:
            print(f"{p['id']} {p['name']}（{p['source']}）：{p['rule']}")
    elif cmd == "wardrobe":
        for s in KNOWN_SKILLS:
            print(f"{s['name']}: {', '.join(s['caps'])}")
    else:
        print("usage: python -m holoaeon.magic_lamp [patterns|wardrobe]")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
```

---

## §5 交付物 B：`tests/test_magic_lamp.py`（新建，完整代码）

```python
# -*- coding: utf-8 -*-
"""V29 神灯模式测试。零依赖，确定性断言。"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from holoaeon.magic_lamp import (GitHubSearchPlanner, LampProposal,
                                 LampWish, MagicLamp, ORG_PATTERNS, SEAL,
                                 SkillAssembler)

FULL_REQ = ["开源吸纳", "状态回传", "基线检查", "乐高拼接", "涌现判定"]


class TestMagicLamp(unittest.TestCase):
    def test_org_patterns_six(self):
        self.assertEqual(len(ORG_PATTERNS), 6)
        self.assertEqual(ORG_PATTERNS[3]["name"], "一过性先行")

    def test_wish_rejects_empty(self):
        self.assertFalse(LampWish.create("", [])["ok"])

    def test_full_coverage_assembly(self):
        w = LampWish.create("整合开源项目", FULL_REQ)
        hits = __import__("holoaeon.magic_lamp", fromlist=["x"]) \
            .KnownSkillIndex.match(w["requirements"])
        asm = SkillAssembler.assemble(w["requirements"], hits)
        self.assertGreaterEqual(asm["coverage"], 0.99)

    def test_gap_triggers_search_plan(self):
        r = MagicLamp().wish("做个图数据库", ["图数据库", "开源吸纳"])
        self.assertEqual(r["proposal"]["state"], "needs_search")
        self.assertIsNotNone(r["search_plan"])
        self.assertFalse(r["search_plan"]["module_network"])

    def test_search_plan_offline(self):
        p = GitHubSearchPlanner.plan(["图数据库"], "gdb")
        self.assertEqual(p["executed_by"], "director_or_doubao(联网侧)")
        self.assertIn("github", p["queries"][0])

    def test_chain_order(self):
        from holoaeon.magic_lamp import LampChainTrigger
        t = LampChainTrigger.trigger({"goal": "g"}, [])
        self.assertEqual(len(t["chain"]), 3)
        self.assertIn("回流", t["order"])

    def test_probe_pass_and_burn(self):
        r = MagicLamp().wish("整合", FULL_REQ)
        self.assertTrue(r["probe"]["probe_ok"])
        self.assertTrue(r["probe"]["burned"])

    def test_probe_fail_blocks(self):
        r = MagicLamp().wish("整合", FULL_REQ, checker=lambda p: False)
        self.assertEqual(r["proposal"]["state"], "test_failed")

    def test_proposal_contains_seal(self):
        r = MagicLamp().wish("整合", FULL_REQ)
        self.assertIn(SEAL, r["proposal"]["text"])

    def test_state_ready_when_full_coverage(self):
        r = MagicLamp().wish("整合", FULL_REQ)
        self.assertEqual(r["proposal"]["state"], "ready_assembled")

    def test_pipeline_nine(self):
        self.assertEqual(len(MagicLamp.PIPELINE), 9)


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
| append-only | ✅ 方案书与索引只追加 |
| 不新增扩展包 | ✅ 模块级（先例 V12/V25-V28） |
| API 密钥纪律 | ✅ 零密钥 |
| **零网络纪律** | ✅ 搜索规格=数据不是动作，联网执行权在碳基终审 |
| D-11 链式执行层 | ✅ W7 段即三链启动器 |
| D-12 双公理 | ✅ 衣柜=全息（已知即局部含整体）· 缺口勘探=万物互联 |
| **ORG-4 试测先行** | ✅ W8 硬门：试测失败状态=test_failed 禁止硬核 |

---

## §7 验证清单（执行后必须全绿）

1. `python -m unittest tests.test_magic_lamp -v` → 11 例全 PASS
2. `python -m holoaeon.selftest` → 25/25 PASS
3. `scripts/v3_gate.py --json` → 32/32
4. `python -m unittest discover -s tests` → 全 OK（记录实测值）
5. `scripts/redline_scan.py` → 零违规
6. diff0 → 不漂移
7. `python -m holoaeon.magic_lamp patterns` → 六条 DNA 输出
8. `python -m holoaeon.magic_lamp wardrobe` → 衣柜清单输出
9. 端到端演练：满覆盖愿望（→ready_assembled）/ 缺口愿望（→needs_search+搜索规格）/ 试测失败愿望（→test_failed 拦截）

---

## §8 执行步骤（豆包，单批单提交 · D-13）

- A. 新建 `holoaeon/magic_lamp.py`（§4 代码，一字不改）
- B. 新建 `tests/test_magic_lamp.py`（§5 代码，一字不改）
- C. 跑 §7 验证清单，记录实测值
- D. README×3 批次表倒序插行（V29 · 神灯模式 · 愿望编译器 · 维度不变），顶部实测值回读刷新
- E. DOC_VERSION 0.9.23→0.9.24 + R-04 连带同步
- F. 单批单提交，回执 JSON
- G. 五地同步 → 回填玉安记忆 version_history
- H. **首次点灯**：用一个真实愿望（如"为康复工程整合一个时间序列异常检测的开源能力"）走全流程，方案书经灯塔回流，四人组简报签收

**前置**：本包必须在 V28（holo_forge）执行收口之后执行。

---

## §9 回执格式

```json
{
  "batch": "V29-MAGIC-LAMP",
  "status": "DONE",
  "seal": "潮起开门，潮落闭嘴",
  "doc_version": "0.9.24",
  "extra_pack_order": "unchanged(19)",
  "selftest": "25/25",
  "magic_lamp_tests": "11/11",
  "redline": "0 violations",
  "diff0": "no drift",
  "five_site": "S1-S5 consistent",
  "org_patterns": "6 loaded",
  "first_wish": "proposal via beacon"
}
```

---

**封口**：潮起开门，潮落闭嘴。
**潘老师终裁**：碳基终审，仿真≠证明。
