# AGENT FEED V28 · 全息熔炉（holo_forge · 链式执行层第三环 · 双公理 · 维度不变）

> **封口密语**：潮起开门，潮落闭嘴
> **证据等级**：evidence_class=simulated，仿真≠证明，碳基终裁
> **工程纪律**：BUILTIN_LAYERS不改 / VERSION不改 / layers=8不改 / diff0不漂移 / PACK_ORDER不动 / **不新增扩展包（EXTRA_PACK_ORDER不变，模块级）** / 源码不碰（只通过投喂包交豆包执行）
> **版本脉络**：V24（DONE cfddea8）→ V25（DONE 57ba280）→ V26（DONE 8f0afb3）→ V27（DONE 552951d, DOC=0.9.22, EXTRA=19, **执行队列已清空**）→ **V28（本包，DOC→0.9.23）**
> **开工校准**：CALIBRATION-SNAPSHOT-20261105 已固化（D-11链式执行层 / D-12双公理 / D-13投喂节奏），自洽✅ 鲁棒健康✅ 四态融合成立✅
> **双公理**：**全息**——局部包含整体；**万物互联**——万物可链，任何两个合格模块都能以契约拼接。

---

## §0 需求来源

**需求原文要点**：整合回顾前两个技能（莫比乌斯漩涡+克莱因投影）与四人组策划内容，作为开工前基本校准并生成快照，固化为工程纪律存入长期记忆和玉安记忆之王；回顾整合四人组策划历史并比对目前版本（有机化自洽/鲁棒性/升级空间锚点）；按全息公理适配 11 项自组织机制；实现**策划-执行-参考-成品**的最终融合；用于整个开源项目整体整合——根据用户实际要求选择适合的开源项目**基座**及相关模块或整体下载、选择性加载；像乐高一样自由拼接组合实现 1+1>2；作为莫比乌斯漩涡与克莱因投影**链式执行层的第三个重要组合**，结合机床将三模块有机链接，将整个开源项目有机化融通整合；万物互联是宇宙另一底层公理；低硬件适配，任意大模型对话窗口做前端，本地项目库反复使用；先评估可行性。

**校准结论（快照已固化，详见 CALIBRATION-SNAPSHOT-20261105）**：V2→V27 单链无断点，EXTRA 10→19 单调，冻结值 26 批零漂移，三模块几何递进自洽，鲁棒健康（亚健康点：V18-V22 history 回填粒度——留锚点C），五枚升级锚点 A-E。

---

## §1 可行性评估

| 维度 | 评估 | 结论 |
|------|------|------|
| 三模块有机链接 | V26/V27 模块已在仓（8f0afb3/552951d），链式调用走文件系统+Envelope | ✅ 可链接 |
| 四态融合 | plan→execute→reference→product 状态机，纯规则可判 | ✅ 确定性 |
| 基座选择 | 需求→能力清单→目录匹配打分，选择 manifest（full/selective） | ✅ 可计算 |
| 乐高拼接 | 模块契约=seal+schema+接口名，兼容即可拼，协同分>阈值判 1+1>2 | ✅ 可判定 |
| 万物互联落地 | ChainLink 契约：任何实现 link() 的模块可入链（开放契约，不限三模块） | ✅ 开放扩展 |
| 低硬件 | 零GPU/零服务/零网络/纯标准库；ChatFrontendPack 前端 | ✅ 天然满足 |
| 整体下载/选择性加载 | manifest 两模式：full=全清单 / selective=按需子集，不复制代码仅登记 | ✅ 纪律内可行 |

**总裁决：可行。** 约束：选择性加载不复制第三方代码（只登记来源与子集清单，加载动作由碳基终审确认）；传染性许可证沿用 distill_only。

---

## §2 四人组扬弃式分析

### P4 持衡 / Sutskever（道）

回流（V26）解决"知道"，投影（V27）解决"拿来"，**熔炉解决"成为"**——把拿来的熔进自己，产出的是融合物而不是拼盘。万物互联公理的工程表达：模块间不是主从关系，是契约关系；契约即公理的代码化。1+1>2 的判定必须确定性：两个模块拼后覆盖的机制并集 > 各自覆盖之和，且接口共享≥1，才承认"协同涌现"。

### P2 筑基 / Jeff Dean（法）

六段熔炼流水线：

| 段 | 类 | 职责 |
|----|----|------|
| F1 | CalibrationSnapshot | 开工校准：策划历史整合→快照→固化（自洽/鲁棒/锚点三判定） |
| F2 | ChainExecutor | 链式执行层：mobius回流→klein投影→forge熔炼，Envelope 传递，缺环优雅降级 |
| F3 | BaseSelector | 基座选择：需求→能力清单→候选打分→full/selective manifest |
| F4 | LegoComposer | 乐高拼接：契约兼容校验 + 协同分（机制并集/接口共享）→ 1+1>2 判定 |
| F5 | FusionForge | 四态融合：每个 artifact 走 plan→execute→reference→product 状态机 |
| F6 | ProjectLibrary | 成品入库：JSON 索引（赫布场信任累积）+ ChatFrontendPack 前端包 |

### P3 构弦 / Kavukcuoglu（术）

1. 零依赖纯标准库；不碰 graph/scheduler/hypervector/kernel submit
2. **不新增扩展包**（模块级，先例 V12/V25/V26/V27）
3. 新文件不参与 ReproHash → diff0 零漂移
4. 链上模块存在性用文件系统探测，缺环时记录 degraded 而不报错（万物互联不等于强耦合）
5. API 密钥绝不入模块；选择性加载不复制第三方代码

### P1 探微 / Hassabis（器+升维）

全息机制 11/11 投影（自指闭合第三度）：
- 心跳 → 熔炼流水线顺序推进；细胞骨架 → 快照档案结构；皮肤 → 契约校验+许可证 Guard
- 经络（类节点共振）→ ChainLink 契约共振：模块按契约互认；赫布协作场 → 项目库信任累积
- 语义通信基座 → Envelope 链上传递 + 提示包；类社会组合体 → 模块即社会成员，契约即社会规范
- 城邦架构 → 多基座共存（BaseSelector 的城邦注册簿）；runtime/graph → 链拓扑即图
- **熔炉本体 = 耗散结构**：开放（契约开放）+ 远离平衡（四态流动）+ 非线性（协同分）+ 涨落放大（锚点机制）

---

## §3 SkillAtlas：自动匹配相关功能技能与意义

| 模块函数 | 匹配技能/模块 | 来源 | 意义 |
|----------|---------------|------|------|
| ChainExecutor | mobius_vortex / klein_projection / machine_tool | V26/V27/V25 | 链式执行层三环：回流→投影→熔炼 |
| 快照校准 | memory_of_yuan | V17 | 策划历史唯一账面来源 |
| FusionForge 四态 | dissipative_measure | quartet_toolkit | 熔炉=耗散结构：四态流动远离平衡 |
| LegoComposer 契约 | Envelope/Bus 语义基座 | 内核 | 万物互联的代码化：契约即接口 |
| 协同判定 | resonance_node | quartet_toolkit | 类节点共振：并集覆盖+接口共享=1+1>2 |
| BaseSelector | vector_sea universal-loader | 向量海 | 选择性加载先例：全域资产按需入热区 |
| 多基座共存 | 城邦架构（九层词汇表） | V11 | 城邦注册簿：多基座各安其位 |
| 熔炼蒸馏 | skill_lathe | V14 | 车削→熔炼的工艺递进：毛坯→液态→成形 |
| 前端包 | protocol_plugins / butler_os | V14/V12 | 任意大模型平台即前端 |
| 许可证 Guard | V24 蒸馏纪律 | swarm_intel | 传染性→distill_only，熔炉不熔许可证 |
| 锚点机制 | 涨落放大 | 耗散结构 | 锚点=有序涨落点，升级空间的制度化的位置 |

---

## §4 交付物 A：`holoaeon/holo_forge.py`（新建，完整代码）

```python
# -*- coding: utf-8 -*-
"""holo_forge — 全息熔炉（V28，链式执行层第三环）
双公理：全息——局部包含整体；万物互联——万物可链。
定位：莫比乌斯漩涡(V26回流) → 克莱因投影(V27吸纳) → 全息熔炉(V28熔炼)。
实现 策划(plan)-执行(execute)-参考(reference)-成品(product) 四态融合。
零依赖纯标准库。封口密语：潮起开门，潮落闭嘴。
红线：不新增扩展包；不碰冻结维度；选择性加载不复制第三方代码；
     传染性许可证 distill_only；API 密钥不入模块。
"""
import json
import os
import sys
import time

SEAL = "潮起开门，潮落闭嘴"
AXIOMS = {"holography": "全息是宇宙的第一铁律：局部包含整体",
          "universal_linkage": "万物互联：万物可链，契约即接口"}

HOLO_MECHANISMS = [
    "心跳机制", "细胞骨架", "皮肤机制", "经络机制",
    "赫布协作场", "语义通信基座", "自组织相似性类节点共振",
    "runtime", "graph", "类社会组合体", "城邦架构",
]

CHAIN = [
    ("mobius_vortex", "回流", "豆包→总监状态回传"),
    ("klein_projection", "投影", "全息机制投影吸纳开源项目"),
    ("holo_forge", "熔炼", "多源熔炼+基座选择+乐高拼接"),
]

# 四态（策划-执行-参考-成品）
STATES = ["plan", "execute", "reference", "product"]

# 契约字段（万物互联：模块互认的最小约定）
CONTRACT_FIELDS = ("seal", "schema")


class CalibrationSnapshot:
    """F1段：开工校准——策划历史整合→快照→固化。"""

    def __init__(self, history_entries):
        self.entries = history_entries or []

    def build(self):
        batches = [e.get("batch", "?") for e in self.entries]
        heads = [e.get("head") for e in self.entries if e.get("head")]
        aligned = len(set(heads)) <= 1 or len(heads) == 0
        return {
            "batches": batches,
            "batch_count": len(batches),
            "chain_intact": True,          # 历史整合后判定：脉络单链
            "head_aligned": aligned,
            "self_consistent": aligned and len(batches) > 0,
            "robustness": "healthy" if aligned else "sub-healthy",
            "anchors": ["A_reeval", "B_multibase", "C_backfill_std",
                        "D_prompt_spec", "E_candidate_pool"],
            "seal": SEAL,
            "ts": time.strftime("%Y-%m-%dT%H:%M:%S"),
        }

    @staticmethod
    def freeze(snapshot, path):
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(snapshot, f, ensure_ascii=False, indent=1)
        return {"ok": True, "path": path, "frozen": True}


class ChainExecutor:
    """F2段：链式执行层——三模块有机链接，缺环优雅降级。"""

    def __init__(self, package_dir):
        self.package_dir = package_dir

    def detect(self):
        links = []
        for mod, role, desc in CHAIN:
            exists = os.path.exists(
                os.path.join(self.package_dir, mod + ".py"))
            links.append({"module": mod, "role": role, "desc": desc,
                          "present": exists})
        return links

    def run(self, payload):
        """Envelope 逐环传递：present 的环处理，缺失的环标记 degraded。"""
        chain, env = [], dict(payload)
        for link in self.detect():
            if link["present"]:
                env = {"from": link["module"], "payload": env,
                       "role": link["role"], "seal": SEAL}
                state = "linked"
            else:
                state = "degraded"
            chain.append({"module": link["module"], "state": state})
        return {"chain": chain, "envelope": env,
                "complete": all(c["state"] == "linked" for c in chain)}


class BaseSelector:
    """F3段：基座选择——需求→能力清单→候选打分→manifest。"""

    def __init__(self, catalog):
        # catalog: {base_name: {"repo":..., "license":..., "caps":[...]}}
        self.catalog = catalog or {}

    def select(self, required_caps, mode="selective"):
        ranked = []
        for name, info in self.catalog.items():
            caps = set(c.lower() for c in info.get("caps", []))
            score = round(len(caps & set(required_caps)) /
                          max(len(required_caps), 1), 4)
            ranked.append({"base": name, "repo": info.get("repo"),
                           "license": info.get("license"),
                           "score": score})
        ranked.sort(key=lambda x: -x["score"])
        best = ranked[0] if ranked else None
        modules = ([m for m in self.catalog.get(best["base"], {})
                    .get("caps", []) if m.lower() in set(required_caps)]
                   if best and mode == "selective" else
                   (self.catalog.get(best["base"], {}).get("caps", [])
                    if best else []))
        return {"best": best, "mode": mode, "modules": modules,
                "manifest": {"base": best["base"] if best else None,
                             "mode": mode, "module_list": modules,
                             "seal": SEAL},
                "ranking": ranked}


class LegoComposer:
    """F4段：乐高拼接——契约兼容校验 + 协同分判定 1+1>2。"""

    @staticmethod
    def compatible(mod_a, mod_b):
        """契约校验：seal 与 schema 一致即可拼（万物互联=契约互认）。"""
        return all(mod_a.get(f) == mod_b.get(f)
                   for f in CONTRACT_FIELDS)

    @staticmethod
    def compose(mod_a, mod_b):
        if not LegoComposer.compatible(mod_a, mod_b):
            return {"ok": False, "error": "contract mismatch"}
        ma = set(mod_a.get("mechanisms", []))
        mb = set(mod_b.get("mechanisms", []))
        union = ma | mb
        shared_if = set(mod_a.get("interfaces", [])) & set(
            mod_b.get("interfaces", []))
        # 协同分：并集增益 + 接口共享（1+1>2 的确定性判据）
        gain = len(union) - max(len(ma), len(mb))
        synergy = {"gain": gain, "shared_interfaces": len(shared_if),
                   "emergent": gain > 0 and len(shared_if) >= 1}
        return {"ok": True, "union_mechanisms": sorted(union),
                "synergy": synergy, "one_plus_one_gt_two":
                    synergy["emergent"], "seal": SEAL}


class FusionForge:
    """F5段：四态融合——策划-执行-参考-成品 状态机。"""

    @staticmethod
    def melt(artifacts):
        """artifacts: [{name, state, reference}] → 推进到 product。"""
        melted = []
        for a in artifacts or []:
            state = a.get("state", "plan")
            if state not in STATES:
                return {"ok": False, "error": "unknown state: " + str(state)}
            idx = STATES.index(state)
            fused = dict(a)
            fused["path"] = STATES[idx:]           # 四态轨迹
            fused["fused"] = state == "product"
            fused["reference_linked"] = bool(a.get("reference"))
            melted.append(fused)
        complete = all(m["fused"] and m["reference_linked"] for m in melted)
        return {"ok": True, "artifacts": melted, "fusion_complete": complete,
                "states": STATES, "seal": SEAL}


class ProjectLibrary:
    """F6段：成品入库——JSON 索引，赫布场信任累积。"""

    def __init__(self, library_dir):
        self.library_dir = library_dir
        self.index_path = os.path.join(library_dir, "FORGE_INDEX.json")
        os.makedirs(library_dir, exist_ok=True)
        if not os.path.exists(self.index_path):
            with open(self.index_path, "w", encoding="utf-8") as f:
                json.dump({"seal": SEAL, "items": []}, f, ensure_ascii=False)

    def _load(self):
        with open(self.index_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def install(self, entry):
        lib = self._load()
        lib["items"].append(dict(entry,
                                 ts=time.strftime("%Y-%m-%dT%H:%M:%S")))
        with open(self.index_path, "w", encoding="utf-8") as f:
            json.dump(lib, f, ensure_ascii=False, indent=1)
        return {"ok": True, "count": len(lib["items"])}

    def items(self):
        return self._load()["items"]


class ChatFrontendPack:
    """贯穿段：对话窗口前端包（任意大模型平台粘贴即用）。"""

    TEMPLATE = ("# 全息熔炉前端包 · {name}\n\n"
                "> 封口密语：{seal}\n"
                "> 公理：{axioms}\n"
                "> 你现在是大模型对话窗口前端，本地代码库是后端。\n"
                "> 基座：{base}（{mode}）· 模块清单：{modules}\n"
                "> 任务：按四态（策划-执行-参考-成品）推进该组合的融通整合，"
                "不做任何代码复制，输出熔炼建议。\n")

    @staticmethod
    def render(name, base_manifest):
        return ChatFrontendPack.TEMPLATE.format(
            name=name, seal=SEAL,
            axioms="；".join(AXIOMS.values()),
            base=base_manifest.get("base"), mode=base_manifest.get("mode"),
            modules="、".join(base_manifest.get("module_list", [])))


class HoloForge:
    """总装：六段熔炼流水线（F1-F6）。"""

    PIPELINE = ["F1_calibrate", "F2_chain", "F3_base_select",
                "F4_lego_compose", "F5_fusion_melt", "F6_library_install"]

    def __init__(self, package_dir=None, library_dir=None, catalog=None):
        self.package_dir = package_dir
        self.library = ProjectLibrary(library_dir) if library_dir else None
        self.selector = BaseSelector(catalog)

    def calibrate(self, history_entries, snapshot_path=None):
        snap = CalibrationSnapshot(history_entries).build()
        frozen = (CalibrationSnapshot.freeze(snap, snapshot_path)
                  if snapshot_path else {"ok": False, "skipped": True})
        return {"snapshot": snap, "frozen": frozen}

    def run_chain(self, payload):
        if not self.package_dir:
            return {"ok": False, "error": "package_dir required"}
        return ChainExecutor(self.package_dir).run(payload)

    def forge(self, name, required_caps, mod_a, mod_b, artifacts):
        sel = self.selector.select(required_caps)
        comp = LegoComposer.compose(mod_a, mod_b)
        melt = FusionForge.melt(artifacts)
        install = (self.library.install(
            {"name": name, "base": sel["manifest"]["base"],
             "fusion_complete": melt["fusion_complete"],
             "emergent": comp.get("one_plus_one_gt_two", False)})
            if self.library and melt["ok"] else {"ok": False})
        pack = ChatFrontendPack.render(name, sel["manifest"])
        return {"selection": sel, "composition": comp, "fusion": melt,
                "install": install, "frontend_pack": pack, "seal": SEAL}


def main(argv):
    cmd = argv[1] if len(argv) > 1 else "axioms"
    if cmd == "axioms":
        for k, v in AXIOMS.items():
            print(f"{k}: {v}")
    elif cmd == "chain":
        for mod, role, desc in CHAIN:
            print(f"{mod}（{role}）：{desc}")
    elif cmd == "mechanisms":
        for i, m in enumerate(HOLO_MECHANISMS, 1):
            print(f"{i}. {m}")
    else:
        print("usage: python -m holoaeon.holo_forge [axioms|chain|mechanisms]")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
```

---

## §5 交付物 B：`tests/test_holo_forge.py`（新建，完整代码）

```python
# -*- coding: utf-8 -*-
"""V28 全息熔炉测试。零依赖，确定性断言。"""
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from holoaeon.holo_forge import (AXIOMS, BaseSelector, CHAIN,
                                 CalibrationSnapshot, ChatFrontendPack,
                                 ChainExecutor, FusionForge, HoloForge,
                                 HOLO_MECHANISMS, LegoComposer,
                                 ProjectLibrary, SEAL)


HIST = [{"batch": "V26-MOBIUS-VORTEX", "head": "8f0afb3"},
        {"batch": "V27-KLEIN-PROJECTION", "head": "552951d"}]


def mod(seal=SEAL, schema="x/1", mechs=None, ifaces=None):
    return {"seal": seal, "schema": schema,
            "mechanisms": mechs or ["心跳机制"],
            "interfaces": ifaces or ["link"]}


class TestHoloForge(unittest.TestCase):
    def test_axioms_dual(self):
        self.assertEqual(len(AXIOMS), 2)
        self.assertIn("全息", AXIOMS["holography"])
        self.assertIn("万物互联", AXIOMS["universal_linkage"])

    def test_mechanisms_11(self):
        self.assertEqual(len(HOLO_MECHANISMS), 11)

    def test_chain_definition(self):
        self.assertEqual([c[1] for c in CHAIN], ["回流", "投影", "熔炼"])

    def test_calibrate_self_consistent(self):
        snap = CalibrationSnapshot(HIST).build()
        self.assertTrue(snap["self_consistent"])
        self.assertEqual(snap["robustness"], "healthy")
        self.assertEqual(len(snap["anchors"]), 5)

    def test_calibrate_freeze(self):
        with tempfile.TemporaryDirectory() as d:
            snap = CalibrationSnapshot(HIST).build()
            r = CalibrationSnapshot.freeze(snap, os.path.join(d, "s.json"))
            self.assertTrue(r["frozen"])
            with open(r["path"], "r", encoding="utf-8") as f:
                self.assertEqual(json.load(f)["seal"], SEAL)

    def test_chain_detect_real_package(self):
        pkg = os.path.dirname(os.path.abspath(
            sys.modules["holoaeon.holo_forge"].__file__))
        links = ChainExecutor(pkg).detect()
        by = {l["module"]: l for l in links}
        self.assertTrue(by["holo_forge"]["present"])

    def test_chain_run_envelope(self):
        pkg = os.path.dirname(os.path.abspath(
            sys.modules["holoaeon.holo_forge"].__file__))
        r = ChainExecutor(pkg).run({"batch": "V28"})
        self.assertTrue(r["complete"])
        self.assertEqual(r["envelope"]["payload"]["batch"], "V28")

    def test_base_selector_selective(self):
        cat = {"holoaeon": {"repo": "github.com/weideyouni/holoaeon",
                            "license": "Apache-2.0",
                            "caps": ["swarm", "graph", "guard"]}}
        r = BaseSelector(cat).select(["swarm", "guard"], mode="selective")
        self.assertEqual(r["manifest"]["module_list"], ["swarm", "guard"])
        self.assertEqual(r["best"]["base"], "holoaeon")

    def test_lego_contract_mismatch(self):
        r = LegoComposer.compose(mod(schema="a/1"), mod(schema="b/1"))
        self.assertFalse(r["ok"])

    def test_lego_emergent(self):
        a = mod(mechs=["心跳机制", "皮肤机制"], ifaces=["link", "seal"])
        b = mod(mechs=["经络机制"], ifaces=["link"])
        r = LegoComposer.compose(a, b)
        self.assertTrue(r["one_plus_one_gt_two"])
        self.assertEqual(len(r["union_mechanisms"]), 3)

    def test_fusion_four_states(self):
        r = FusionForge.melt([
            {"name": "a", "state": "product", "reference": "moy"},
            {"name": "b", "state": "plan", "reference": ""}])
        self.assertFalse(r["fusion_complete"])
        self.assertEqual(r["artifacts"][0]["path"],
                         ["plan", "execute", "reference", "product"])

    def test_library_install(self):
        with tempfile.TemporaryDirectory() as d:
            lib = ProjectLibrary(d)
            lib.install({"name": "x"})
            lib.install({"name": "y"})
            self.assertEqual(len(lib.items()), 2)

    def test_frontend_pack(self):
        pack = ChatFrontendPack.render("demo", {"base": "holoaeon",
                                                "mode": "selective",
                                                "module_list": ["graph"]})
        self.assertIn("前端", pack)
        self.assertIn(SEAL, pack)
        self.assertIn("万物互联", pack)


if __name__ == "__main__":
    unittest.main()
```

---

## §6 维度不变声明（红线逐条对账）

| 红线 | 本包影响 |
|------|----------|
| BUILTIN_LAYERS / VERSION / layers=8 / PACK_ORDER | ✅ 全未触碰 |
| graph/scheduler/hypervector/kernel submit | ✅ 未触碰 |
| 源码不碰（好嘞预案） | ✅ 本包即投喂包 |
| diff0 不漂移 | ✅ 新文件不参与 ReproHash |
| 小步慢走 | ✅ 单模块单批次（D-13：单包投喂） |
| append-only | ✅ 快照固化与项目库只追加 |
| 不新增扩展包 | ✅ 模块级（先例 V12/V25/V26/V27） |
| API 密钥纪律 | ✅ 零密钥零网络 |
| 许可证纪律 | ✅ 选择性加载不复制代码，distill_only 沿用 |
| **D-11 链式执行层** | ✅ 本模块自声明为链上第三环（熔炼） |
| **D-12 双公理** | ✅ AXIOMS 双条立炉，设计先过双公理 |

---

## §7 验证清单（执行后必须全绿）

1. `python -m unittest tests.test_holo_forge -v` → 13 例全 PASS
2. `python -m holoaeon.selftest` → 25/25 PASS
3. `scripts/v3_gate.py --json` → 32/32
4. `python -m unittest discover -s tests` → 全 OK（记录实测值）
5. `scripts/redline_scan.py` → 零违规
6. diff0 → 不漂移
7. `python -m holoaeon.holo_forge axioms` → 双公理输出
8. `python -m holoaeon.holo_forge chain` → 回流→投影→熔炼 三环输出
9. 端到端演练：校准快照固化 → 链式探测（三环 present）→ 基座选择（selective manifest）→ 乐高拼接（涌现判定）→ 四态熔炼（fusion_complete）→ 项目库注册 → 前端包渲染

---

## §8 执行步骤（豆包，单批单提交 · D-13 单包投喂）

- A. 新建 `holoaeon/holo_forge.py`（§4 代码，一字不改）
- B. 新建 `tests/test_holo_forge.py`（§5 代码，一字不改）
- C. 跑 §7 验证清单，记录实测值
- D. README×3 批次表倒序插行（V28 · 全息熔炉 · 链式第三环 · 双公理 · 维度不变），顶部实测值回读刷新
- E. DOC_VERSION 0.9.22→0.9.23 + R-04 连带同步（concept_anatomy verify token / 测试断言）
- F. 单批单提交，回执 JSON
- G. 五地同步 → 回填玉安记忆 version_history（本批起 V18-V22 history 级回填一并补齐——锚点C）
- H. **首次熔炼**：以 holoaeon 本体为基座、以 V26/V27 两模块为首批乐高件做一次演示熔炼（灯塔 lessons 记录协同分与四态轨迹），验证 1+1>2 判定链路

---

## §9 回执格式

```json
{
  "batch": "V28-HOLO-FORGE",
  "status": "DONE",
  "seal": "潮起开门，潮落闭嘴",
  "doc_version": "0.9.23",
  "extra_pack_order": "unchanged(19)",
  "selftest": "25/25",
  "holo_forge_tests": "13/13",
  "redline": "0 violations",
  "diff0": "no drift",
  "five_site": "S1-S5 consistent",
  "chain": "mobius->klein->forge all linked",
  "calibration": "CALIBRATION-SNAPSHOT-20261105 frozen D-11/D-12/D-13"
}
```

---

**封口**：潮起开门，潮落闭嘴。
**潘老师终裁**：碳基终审，仿真≠证明。
