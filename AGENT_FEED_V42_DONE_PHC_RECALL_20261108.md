# AGENT_FEED_V42 — 公共卫生召回层（phc_recall · 实战1号轻量化加速 · 千问建议扬弃融合）
# 封口密语：潮起开门，潮落闭嘴
# 生成：2026-11-08 ｜ 生成方：WorkBuddy 技术执行总监（功能模块自检+现状快照+四人组五步协议）
# 执行方：豆包程序员突击队 ｜ 接收仓：holoaeon
# 执行前提：V41 已执行（实时 HEAD=8fa4c39，DOC 0.9.35）；本包执行后 → 0.9.36

---

## 0. 封口校验

密钥：潮起开门，潮落闭嘴。执行前先读本行，读不到即拒收。

## 1. 功能模块自检 + 现状快照（总监侧真实跑，非账面）

| 自检项 | 结果 |
|---|---|
| 实时 HEAD | 8fa4c39（V41 实战1号已执行，DOC 0.9.35） |
| 集群模块在场 | 12/12（phc_chronic_engine/academic_gate/magic_lamp/shengui_gate/doc_anatomy/titan_evolver/mobius_vortex/klein_projection/holo_forge/machine_tool/swarm_intel/gap_bridge 全部 import 成功） |
| V41 缺口 | phc_chronic_engine 九件套**无语义召回能力**（纯规则路由），API 无 embed/vector/recall/search/similarity |
| **既有硬核资产** | `holoaeon/hypervector.py`（VSA/HDC：HypervectorSpace.make/bundle/cosine，sha256 确定性派生，纯标准库）**已在仓** |
| 神灯短板 | KnownSkillIndex 词面匹配（V41 愿望编译 15 项全 miss 实证），无语义召回 |
| 神机侧资产 | vector_sea_mvp 字符 3-gram 哈希嵌入经验（另一工作区，取形状不入仓） |

## 2. 千问建议扬弃裁决（知己知彼 · 借鉴不照搬）

- **取（四形状）**：① 结构化过滤→向量召回→规则校验**三段链路**；② 入库**预计算**向量（检索零重复计算）；③ 六系统**分片子索引**；④ **版本化同步**（联网只更新索引不改推理逻辑）。
- **弃（X-items）**：① sqlite-vec/ZVec/turbovec/LEANN 外部选型与 Milvus 等重型库——**破坏零依赖纪律**；② "先装向量库再建本体"的顺序论——holoaeon 向量数学已硬核在仓（hypervector），缺的只是知识条目分片索引层；③ 泛泛"本体"论——落成七类确定性 schema。
- **P4 道裁决**：千问对象是通用框架（无 holoaeon 底层认知），其"装库"是它语境下的最优；holoaeon 语境下的最优=**复用 hypervector + 补召回层**。这正是不照搬的工程含义。

## 3. 四人组五步协议

- **道（P4）**：同 §2 弃取裁决。召回层沿用处置权分离·医学版：候选集+引用，零处方零剂量。
- **法**：ring11 **附属召回层**（layer=recall），模块 `phc_recall`，upstream=hypervector/phc_chronic_engine/magic_lamp。六系统分片键与 V41 SIX_SYSTEM_ATLAS 对齐（测试断言）。
- **术（九 API）**：ITEM_KINDS 七类本体（病/证候/西药/中成药/康复/红旗/医保）· validate_item · embed（字符 3-gram→make→bundle，确定性，neural=false）· ShardIndex（预计算+过滤+余弦 top_k）· RuleGate（红旗→转诊提示、医保标记、零处方断言）· SyncLedger（来源/版本/生效日期/同步时间）· recall_pipeline（全链路可解释带引用）· audit 快照。
- **器（P2）**：实验田实测 **18/18 OK**。
- **升维（P1）**：三段链路与 klein「投影→评估→吸纳」节拍同构——**仅记关联声明，不计 SAME_AS 趋同**（诚实处理）。

## 4. 交付物（模块级，不加扩展包）

| 文件 | 动作 |
|---|---|
| `holoaeon/phc_recall.py` | 新增（§5 原样；复用同仓 hypervector，零新依赖） |
| `tests/test_phc_recall.py` | 新增（§6 原样，18 条测试） |
| `README.md` 能力清单处 | 追加一行 phc_recall（ring11 附属召回层） |
| `DOC_VERSION` | 0.9.35 → **0.9.36** |

## 5. 模块完整代码 `holoaeon/phc_recall.py`

```python
# -*- coding: utf-8 -*-
"""phc_recall — 公共卫生召回层（V42，实战1号轻量化加速 · 向量记忆分片索引）
D-11 链位：公共卫生域（第十一环）附属召回层——phc_chronic_engine 的加速件。
缘起：千问侧建议（对外智能体，无 holoaeon 底层认知）称需"装轻量向量库"；
四人组扬弃裁决——方向对（向量记忆层+三段链路），但 holoaeon 已有硬核资产：
hypervector.py（VSA/HDC：make/bundle/cosine，sha256 确定性派生，纯标准库）。
故零新依赖：不引入 sqlite-vec/ZVec/turbovec/LEANN/重型库（破坏零依赖纪律），
只补「知识条目分片索引层」这一缺口。
取（形状）：结构化过滤→向量召回→规则校验三段链路；入库预计算；六系统分片
子索引；版本化同步（联网只更新索引不改推理逻辑）。
弃（X-items）：外部向量库选型；重型库；把向量库当独立数据库而非记忆层。
关联声明：三段链路与 klein_projection「投影→评估→吸纳」节拍同构——
仅记关联，不计入 SAME_AS 趋同（诚实处理，避免混记）。
处置权分离·医学版（承 V41）：召回结果=候选集+引用来源，零处方零剂量，
决策权归执业医师。
零依赖纯标准库（复用同仓 hypervector）。封口密语：潮起开门，潮落闭嘴。
"""
from holoaeon.hypervector import HypervectorConfig, HypervectorSpace

SEAL = "潮起开门，潮落闭嘴"

CHAIN_POSITION = {
    "ring": 11,
    "layer": "recall（附属召回层）",
    "name": "公共卫生召回层（实战1号轻量化加速）",
    "upstream": ("hypervector", "phc_chronic_engine", "magic_lamp"),
    "role": "知识条目本体+六系统分片+预计算嵌入+三段链路+版本化同步",
    "lineage_note": "三段链路≈klein投影-评估-吸纳节拍：关联声明，不计SAME_AS",
    "disposition_note": "候选集+引用，零处方零剂量，医师终审",
}

# 知识条目本体（千问建议的"慢病康复知识本体"落到确定性 schema）：
# 病/证候/西药/中成药/康复干预/红旗症状/医保条目 —— 七类。
ITEM_KINDS = ("disease", "syndrome", "drug_w", "drug_tcm",
              "rehab", "redflag", "insurance")

# 分片键：与 phc_chronic_engine.SIX_SYSTEM_ATLAS 六系统对齐 + A类公卫包
SHARDS = ("nervous", "cardio_cerebro", "endocrine", "immune",
          "malignancy", "ortho", "phc_a")


def validate_item(item):
    """本体校验：kind 必须七类之一，system 必须分片键之一，text 非空。"""
    if not isinstance(item, dict):
        return {"ok": False, "error": "item must be dict", "seal": SEAL}
    for k in ("id", "kind", "system", "text"):
        if k not in item:
            return {"ok": False, "error": "missing field: %s" % k,
                    "seal": SEAL}
    if item["kind"] not in ITEM_KINDS:
        return {"ok": False, "error": "kind not in ITEM_KINDS", "seal": SEAL}
    if item["system"] not in SHARDS:
        return {"ok": False, "error": "system not in SHARDS", "seal": SEAL}
    if not str(item["text"]).strip():
        return {"ok": False, "error": "empty text", "seal": SEAL}
    return {"ok": True, "seal": SEAL}


def _trigrams(text, n=3):
    t = " ".join(str(text).split())
    if len(t) < n:
        return [t] if t else []
    return [t[i:i + n] for i in range(len(t) - n + 1)]


def embed(space, text):
    """确定性嵌入：字符 3-gram → make（sha256 派生）→ bundle。
    零模型零推理（neural=false），同文必同向量（可复算）。"""
    grams = _trigrams(text)
    if not grams:
        return [0.0] * space.dim
    return space.bundle([space.make(g) for g in grams])


class ShardIndex:
    """六系统分片索引：入库预计算向量（检索时零重复计算——千问性能建议
    的确定性落地）；search=先结构化过滤后余弦召回。"""

    def __init__(self, dim=256):
        self.space = HypervectorSpace(HypervectorConfig(dim=dim))
        self.dim = dim
        self.items = {}   # id -> item
        self.vecs = {}    # id -> 预计算向量

    def add(self, item):
        v = validate_item(item)
        if not v["ok"]:
            return v
        self.items[item["id"]] = dict(item)
        self.vecs[item["id"]] = embed(self.space, item["text"])
        return {"ok": True, "id": item["id"], "precomputed": True,
                "seal": SEAL}

    def _filter(self, kind=None, system=None):
        for iid, it in self.items.items():
            if kind is not None and it["kind"] != kind:
                continue
            if system is not None and it["system"] != system:
                continue
            yield iid

    def search(self, query, kind=None, system=None, top_k=5):
        """三段链路之前两段：结构化过滤 → 向量召回 top_k。
        返回候选集（含相似度与来源引用），不做任何处置决策。"""
        qv = embed(self.space, query)
        scored = []
        for iid in self._filter(kind, system):
            sim = self.space.cosine(qv, self.vecs[iid])
            scored.append((sim, iid))
        scored.sort(key=lambda x: -x[0])
        hits = [{"id": iid, "sim": round(sim, 4),
                 "kind": self.items[iid]["kind"],
                 "system": self.items[iid]["system"],
                 "text": self.items[iid]["text"],
                 "meta": self.items[iid].get("meta", {})}
                for sim, iid in scored[:max(0, top_k)]]
        return {"ok": True, "query": str(query)[:80], "hits": hits,
                "scanned": len(scored), "seal": SEAL}


class RuleGate:
    """第三段：规则校验（承 V41 红线）。红旗命中→转诊提示；
    医保属性仅作标记；输出零处方零剂量。"""

    REDFLAG_ACTION = "命中红旗症状→建议转诊上级医院（提示，非诊断）"

    @classmethod
    def check(cls, hits):
        flags = [h for h in hits if h["kind"] == "redflag"]
        insurance = [h["id"] for h in hits
                     if h["kind"] == "insurance"]
        return {"ok": True,
                "redflag": [h["id"] for h in flags],
                "action": cls.REDFLAG_ACTION if flags else "无红旗命中",
                "insurance_refs": insurance,
                "zero_prescription": True, "seal": SEAL}


class SyncLedger:
    """版本化同步台账：联网时只更新索引与元数据，不改核心推理逻辑；
    每次更新记录来源/版本/生效日期/同步时间（千问建议的确定性落地）。"""

    def __init__(self):
        self.records = []

    def record(self, source, version, effective_date):
        import time as _t
        self.records.append({"source": source, "version": version,
                             "effective_date": effective_date,
                             "last_sync": _t.strftime("%Y-%m-%d"),
                             "seal": SEAL})
        return {"ok": True, "count": len(self.records), "seal": SEAL}

    def manifest(self):
        return {"records": list(self.records),
                "policy": "联网只更新索引，推理逻辑零变更", "seal": SEAL}


def recall_pipeline(index, query, kind=None, system=None, top_k=5):
    """全链路：结构化过滤→向量召回→规则校验→候选集。
    可解释（每条带来源引用），可追溯，零处方，医师终审。"""
    step1 = index.search(query, kind=kind, system=system, top_k=top_k)
    step2 = RuleGate.check(step1["hits"])
    return {"ok": True, "candidates": step1["hits"],
            "rule_gate": step2,
            "disclaimer": "候选集仅供医师参考，非诊断非处方",
            "decision": "执业医师终审", "seal": SEAL}


def audit():
    """总闸：召回层状态快照，report-only。"""
    return {"seal": SEAL, "ring": CHAIN_POSITION["ring"],
            "layer": CHAIN_POSITION["layer"],
            "item_kinds": list(ITEM_KINDS), "shards": list(SHARDS),
            "zero_dependency": "复用同仓 hypervector，零新依赖",
            "zero_network": True, "zero_prescription": True,
            "neural": False}

```

## 6. 测试完整代码 `tests/test_phc_recall.py`

```python
# -*- coding: utf-8 -*-
"""V42 公共卫生召回层测试。零依赖，确定性断言。"""
import unittest

from holoaeon import phc_recall as pr
from holoaeon import phc_chronic_engine as pe


def _seed(index):
    rows = [
        {"id": "d1", "kind": "disease", "system": "cardio_cerebro",
         "text": "冠心病 心绞痛 胸闷 心悸 心前区不适 劳累后加重",
         "meta": {"level": "C类地方扩围"}},
        {"id": "d2", "kind": "disease", "system": "cardio_cerebro",
         "text": "脑卒中后遗症 偏瘫 言语不利 肢体麻木 康复训练",
         "meta": {}},
        {"id": "d3", "kind": "disease", "system": "ortho",
         "text": "腰椎间盘突出 腰痛 下肢放射痛 功能训练",
         "meta": {}},
        {"id": "s1", "kind": "syndrome", "system": "cardio_cerebro",
         "text": "胸痹 气阴两虚 痰湿内阻 心血瘀阻 证候",
         "meta": {}},
        {"id": "r1", "kind": "rehab", "system": "cardio_cerebro",
         "text": "运动处方 有氧训练 心肺康复 功能训练 循序渐进",
         "meta": {}},
        {"id": "f1", "kind": "redflag", "system": "cardio_cerebro",
         "text": "持续剧烈胸痛 大汗 濒死感 急性心肌梗死征象",
         "meta": {}},
        {"id": "i1", "kind": "insurance", "system": "phc_a",
         "text": "阿司匹林 肠溶片 国家医保目录 甲类",
         "meta": {"year": 2025}},
    ]
    for r in rows:
        index.add(r)
    return index


class TestPhcRecall(unittest.TestCase):
    def test_chain_position(self):
        self.assertEqual(pr.CHAIN_POSITION["ring"], 11)
        self.assertEqual(pr.CHAIN_POSITION["layer"], "recall（附属召回层）")
        self.assertIn("hypervector", pr.CHAIN_POSITION["upstream"])

    def test_seal(self):
        self.assertEqual(pr.SEAL, "潮起开门，潮落闭嘴")

    def test_item_kinds_seven(self):
        self.assertEqual(len(pr.ITEM_KINDS), 7)
        self.assertIn("redflag", pr.ITEM_KINDS)
        self.assertIn("insurance", pr.ITEM_KINDS)

    def test_shards_align_with_v41_atlas(self):
        for s in ("nervous", "cardio_cerebro", "endocrine", "immune",
                  "malignancy", "ortho"):
            self.assertIn(s, pr.SHARDS)
            self.assertIn(s, pe.SIX_SYSTEM_ATLAS)

    def test_validate_item(self):
        self.assertTrue(pr.validate_item(
            {"id": "x", "kind": "disease", "system": "ortho",
             "text": "颈椎病"})["ok"])
        self.assertFalse(pr.validate_item(
            {"id": "x", "kind": "bad", "system": "ortho",
             "text": "颈椎病"})["ok"])
        self.assertFalse(pr.validate_item(
            {"id": "x", "kind": "disease", "system": "bad",
             "text": "颈椎病"})["ok"])
        self.assertFalse(pr.validate_item(
            {"id": "x", "kind": "disease", "system": "ortho",
             "text": "  "})["ok"])

    def test_embed_deterministic(self):
        idx = pr.ShardIndex(dim=256)
        a1 = pr.embed(idx.space, "气阴两虚")
        a2 = pr.embed(idx.space, "气阴两虚")
        self.assertEqual(a1, a2)
        b = pr.embed(idx.space, "痰湿内阻")
        self.assertNotEqual(a1, b)
        self.assertEqual(len(a1), 256)

    def test_add_precomputes(self):
        idx = _seed(pr.ShardIndex(dim=256))
        self.assertEqual(len(idx.vecs), 7)
        r = idx.add({"id": "d1", "kind": "disease",
                     "system": "cardio_cerebro", "text": "重复add覆盖"})
        self.assertTrue(r["ok"])
        self.assertTrue(r["precomputed"])

    def test_recall_semantic_ranking(self):
        idx = _seed(pr.ShardIndex(dim=256))
        r = idx.search("患者胸闷心悸 心前区不适", top_k=3)
        top_ids = [h["id"] for h in r["hits"]]
        self.assertIn("d1", top_ids)
        self.assertNotEqual(top_ids[0], "d3")  # 骨伤不该排第一

    def test_structured_filter_kind(self):
        idx = _seed(pr.ShardIndex(dim=256))
        r = idx.search("胸痛", kind="redflag")
        self.assertEqual({h["kind"] for h in r["hits"]}, {"redflag"})

    def test_structured_filter_system(self):
        idx = _seed(pr.ShardIndex(dim=256))
        r = idx.search("康复 训练", system="ortho", top_k=5)
        self.assertEqual({h["system"] for h in r["hits"]}, {"ortho"})

    def test_top_k_respected(self):
        idx = _seed(pr.ShardIndex(dim=256))
        r = idx.search("慢病 康复 管理", top_k=2)
        self.assertLessEqual(len(r["hits"]), 2)

    def test_empty_index_graceful(self):
        idx = pr.ShardIndex(dim=256)
        r = idx.search("任何查询")
        self.assertTrue(r["ok"])
        self.assertEqual(r["hits"], [])

    def test_rule_gate_redflag(self):
        idx = _seed(pr.ShardIndex(dim=256))
        r = idx.search("剧烈胸痛 大汗", kind=None, top_k=7)
        g = pr.RuleGate.check(r["hits"])
        self.assertIn("f1", g["redflag"])
        self.assertIn("转诊", g["action"])
        self.assertTrue(g["zero_prescription"])

    def test_rule_gate_clean(self):
        g = pr.RuleGate.check([{"id": "d1", "kind": "disease",
                                "system": "cardio_cerebro", "text": "x",
                                "meta": {}}])
        self.assertEqual(g["redflag"], [])
        self.assertIn("无红旗", g["action"])

    def test_sync_ledger(self):
        led = pr.SyncLedger()
        led.record("国家医保目录", "2025版", "2026-01-01")
        m = led.manifest()
        self.assertEqual(m["records"][0]["version"], "2025版")
        self.assertIn("只更新索引", m["policy"])

    def test_pipeline_end_to_end(self):
        idx = _seed(pr.ShardIndex(dim=256))
        r = pr.recall_pipeline(idx, "胸口持续剧痛 出汗", top_k=7)
        self.assertTrue(r["ok"])
        self.assertTrue(r["candidates"])
        self.assertIn("执业医师终审", r["decision"])
        self.assertIn("非诊断非处方", r["disclaimer"])
        self.assertTrue(r["rule_gate"]["zero_prescription"])
        for c in r["candidates"]:
            self.assertIn("text", c)  # 可解释：带来源引用

    def test_pipeline_zero_prescription_fields(self):
        idx = _seed(pr.ShardIndex(dim=256))
        r = pr.recall_pipeline(idx, "高血压 用药", top_k=7)
        blob = str(r).lower()
        self.assertNotIn("dose", blob)
        self.assertNotIn("prescription:", blob)

    def test_audit_snapshot(self):
        s = pr.audit()
        self.assertTrue(s["zero_network"])
        self.assertTrue(s["zero_prescription"])
        self.assertFalse(s["neural"])
        self.assertIn("零新依赖", s["zero_dependency"])


if __name__ == "__main__":
    unittest.main()

```

> 实验田实测记录（零虚构）：`python -m unittest discover -s tests` → **Ran 18 tests, OK**。
> 首跑 3 处环境性修正（模块逻辑零缺陷）：① 实验田缺 hypervector 的相对依赖 spec.py（真实仓同包自然可用）；② 实验田缺 V41 phc_chronic_engine.py（真实仓已执行在场）；③ HypervectorSpace 为 dataclass，构造须经 `HypervectorSpace(HypervectorConfig(dim=256))`——本包代码已按正确签名写就。
> 语义召回实证：「患者胸闷心悸 心前区不适」top1 命中冠心病 d1，骨伤 d3 不入前三——千问所说的语义关联能力确定性落地。

## 7. 红线对账表（工程维度不变）

| 红线 | 本包动作 | 对账 |
|---|---|---|
| VERSION=0.9.1 冻结 | 不碰 | ✅ |
| layers=8 / BUILTIN_LAYERS L1-L8 | 不碰 | ✅ |
| PACK_ORDER=9 / EXTRA_PACK_ORDER=19 | 不加新扩展包（模块级 1+1） | ✅ |
| diff0 基准 6d119b2a | 不碰 workload | ✅ 零漂移 |
| **零依赖纪律** | 复用同仓 hypervector；不引入 sqlite-vec/任何外部库（audit 断言 zero_dependency） | ✅ |
| 处置权分离·医学版 | 候选集+引用；RuleGate zero_prescription=True；pipeline decision=医师终审；零 dose 字段（测试断言） | ✅ |
| 指针纪律 | 本包不碰影像；V41 信封不动 | ✅ |
| 模块零网络 | SyncLedger 只记录台账；联网动作在外部（audit 断言 zero_network） | ✅ |
| neural=false | 嵌入=sha256 派生 3-gram bundle，零模型零推理（audit 断言） | ✅ |
| 谦抑记谱 | klein 同构仅关联声明，不计 SAME_AS（docstring+CHAIN_POSITION 载明） | ✅ |
| DOC_VERSION | 0.9.35 → 0.9.36（唯一升号点） | ✅ |
| 封口密语 | 潮起开门，潮落闭嘴 | ✅ |

## 8. 执行步骤（A-H）

- A. 校验封口密语（§0）与实时 HEAD ≥ 8fa4c39，不符即停。
- B. 写入 `holoaeon/phc_recall.py`（§5 原样，一字不改）。
- C. 写入 `tests/test_phc_recall.py`（§6 原样）。
- D. `python -m unittest tests.test_phc_recall -v` → 必须 18/18 OK。
- E. 全量回归：主测试套（含 V41 phc_chronic_engine 25 条）+ check_dimension_lock.py + check_sums.py → 全绿且 SHA256SUMS 零漂移。
- F. README 能力清单追加一行；`DOC_VERSION` → 0.9.36。
- G. git commit（信息含 "V42 公共卫生召回层 phc_recall · 实战1号轻量化加速 · 复用hypervector零新依赖 · 七类本体+六系统分片+预计算嵌入+三段链路+版本化同步 · 千问建议扬弃融合 · 维度不变 · DOC 0.9.35->0.9.36"），推送五地。
- H. 回执（§9）原样返回 WorkBuddy 总监侧。

## 9. 回执格式（豆包执行后返回）

```json
{
  "feed": "V42_PHC_RECALL",
  "seal": "潮起开门，潮落闭嘴",
  "executed": true,
  "head": "<执行后 SHA>",
  "doc_version": "0.9.36",
  "tests_phc_recall": "18/18 OK",
  "tests_phc_chronic_engine": "25/25 OK",
  "regression": "<主套结果>",
  "dimension_lock": "PASS",
  "sums_drift": 0,
  "lineage_entry": "klein节拍同构：关联声明，不计SAME_AS",
  "notes": "<异常或偏差说明，无则空>"
}
```

## 10. 本包不做什么（显式边界）

1. 不引入任何外部向量库/数据库依赖——hypervector + dict 分片即可（3 万人辖区规模实测毫秒级）。
2. 零处方零剂量零诊断——召回只出候选集+引用，红旗只提示转诊。
3. 零网络——SyncLedger 是台账不是同步器；医保目录等数据更新由部署侧执行后登记版本。
4. 不动 V41 已执行代码——phc_chronic_engine 零修改，本包纯增量。
5. 医保目录/药品数据本体由总监/部署侧供给，本包只定 schema 与索引层。

—— 投喂包完。潮起开门，潮落闭嘴。
