# AGENT_FEED_V44 — 双轨核对引擎（twin_verify · REA×Craft Anything 有机融合）
# 封口密语：潮起开门，潮落闭嘴
# 生成：2026-11-08 ｜ 生成方：WorkBuddy 技术执行总监（玉安记忆+实时核对+四人组五步协议）
# 执行方：豆包程序员突击队 ｜ 接收仓：holoaeon
# 执行前提：V42（phc_recall）与 V43（craft_gate）均已执行、DOC=0.9.37
#   （生成时点实况：V42 文件已落仓执行中、V43 待执行——本包必须在两者收口后执行）；
#   本包执行后 → 0.9.38

---

## 0. 封口校验

密钥：潮起开门，潮落闭嘴。执行前先读本行，读不到即拒收。

## 1. 缘起：对偶图的第一性原理

对偶图揭示两种核对的**正交维度**：

| 轨 | 核对的是什么 | 口径 |
|---|---|---|
| 底层轨（REA 式） | **底层算得对不对** | 3205 组结果 · 63 字节：确定性复算，字节级 |
| 表层轨（Craft Anything 式） | **表面长得像不像** | 截图 ≈ 截图：感知/结构相似 |

**P4 第一性原理裁决**：
- 对而不像 = **走样**（correct but unlike）——底层对但表层失真；
- 像而不对 = **伪合**（faithful but wrong）——形似而神非，最危险；
- 既对且像 = **全息通过**（holographic pass）——验证的完备态。
- **正交维度不得加权压缩成单一分数**（blended_score 显式置 None）——verdict 用规则合成（exact AND like≥θ），两指标并列输出、各带处置建议。

## 2. 自检与扬弃（知己知彼 · 借鉴不照搬）

- **在仓资产（真实 import 验证）**：
  - 底层复算精神已在仓：`check_sums`（V38）/ `EvidenceLedger`（V43）/ `risk_score` rule_refs 可复算（V41）；
  - 表层相似已在仓：`phc_recall.embed`（字符 3-gram 确定性嵌入，neural=false）+ `craft_gate.similarity_score`（逐项命中率）。
- **故本环不重写两轨引擎，只做合成与裁决**——organic fusion = 装配既有器官 + 补裁决件。
- **指针纪律（诚实化）**：「截图≈截图」在 holoaeon 语境 =「**特征≈特征**」——表层轨只收文本/清单特征，**零像素**；bytes 输入直接拒绝并提示"委托外部比对，回填结构化特征"（与 V41 影像指针纪律同构）。
- **弃**：像素级图像比对（破坏零像素+零依赖）；加权融合分数（伪科学压缩）；REA 外部资产照搬。
- **升维（P1）**：两轨合成=全息公理在验证域的落地（底层全息+表层全息）；复算精神与医学母版同源——关联声明，不计 SAME_AS。

## 3. 四人组五步协议

- **道（P4）**：见 §1 四态裁决与正交不压缩。
- **法**：ring12 附属 **layer=verify（双轨核对层）**，模块 `twin_verify`，upstream=craft_gate/phc_recall/hypervector。
- **术（七 API）**：`fingerprint`（组数·字节数·SHA 指纹，形状对齐对偶图口径）· `exact_track`（逐字段 diff）· `resemblance_track`（sim+coverage 并列，零像素拒绝）· `twin_verdict`（四态规则裁决+处置建议）· `AuditTrail`（核对过程 SHA 链）· `verify_twin`（总闸）· `audit`。
- **器（P2）**：实验田实测 **21/21 OK（一次性全绿）**。
- **升维（P1）**：见 §2。

## 4. 交付物（模块级，不加扩展包）

| 文件 | 动作 |
|---|---|
| `holoaeon/twin_verify.py` | 新增（§5 原样） |
| `tests/test_twin_verify.py` | 新增（§6 原样，21 条测试） |
| `README.md` 能力清单处 | 追加一行 twin_verify（ring12 附属双轨核对层） |
| `DOC_VERSION` | 0.9.37 → **0.9.38** |

## 5. 模块完整代码 `holoaeon/twin_verify.py`

```python
# -*- coding: utf-8 -*-
"""twin_verify — 双轨核对引擎（V44，REA×Craft Anything 融合 · 验证完备性）
D-11 链位：工艺域（第十二环）附属双轨核对层（layer=verify）——
craft_gate（同环流水线）与 phc_recall（ring11 召回层）的验证合成件。
缘起：对偶图揭示两种核对——
  REA 核对的是【底层算得对不对】（3205 组结果·63 字节：确定性复算，字节级）；
  Craft Anything 核对的是【表面长得像不像】（截图≈截图：感知/结构相似）。
P4 第一性原理裁决：对与像是验证的两个正交维度——
  对而不像 = 走样（correct but unlike）；
  像而不对 = 伪合（faithful but wrong）；
  既对且像 = 全息通过（holographic pass）。
正交维度不得加权压缩成单一分数——verdict 用规则合成（exact AND like≥θ），
两指标并列输出、各带处置建议（走样→craft refine 修表层；伪合→复算定位底层）。
指针纪律（诚实化）：「截图≈截图」在 holoaeon 语境=「特征≈特征」——
表层轨只收文本特征/清单特征（零像素）；像素比对委托外部，回填结构化特征
（与 V41 影像指针纪律同构）。
真实复用（不重写）：phc_recall.embed（字符3-gram确定性嵌入，neural=false）
做结构相似；craft_gate.similarity_score 做逐项命中——两轨引擎均已在仓，
本环只做合成与裁决。
关联声明：底层复算精神已在仓（check_sums/EvidenceLedger/risk_score
rule_refs 可复算）——本环=两轨合成的完备性验证，不计 SAME_AS。
零依赖纯标准库（复用同仓 phc_recall/craft_gate/hypervector）。
封口密语：潮起开门，潮落闭嘴。
"""
import hashlib
import time

SEAL = "潮起开门，潮落闭嘴"

CHAIN_POSITION = {
    "ring": 12,
    "layer": "verify（双轨核对层）",
    "name": "双轨核对引擎（REA×Craft Anything 融合）",
    "upstream": ("craft_gate", "phc_recall", "hypervector"),
    "role": "底层复算轨+表层相似轨+四态规则裁决+处置建议+证据链",
    "lineage_note": "复算精神已在仓：两轨合成为完备验证，关联声明不计SAME_AS",
    "disposition_note": "零像素：像素比对委托外部，回填结构化特征",
}

TWIN_AXIOM = ("对而不像=走样；像而不对=伪合；既对且像=全息通过；"
              "对/像正交，不加权压缩")

VERDICTS = {
    "PASS": "全息通过（既对且像）",
    "CORRECT_BUT_UNLIKE": "走样：对而不像——表层 refine（craft refine 循环）",
    "FAITHFUL_BUT_WRONG": "伪合：像而不对——底层复算定位（check_sums 惯例）",
    "FAIL": "双轨皆失——回炉重造",
}


def fingerprint(results_count, byte_size, digest):
    """底层轨（REA 式）指纹：组数·字节数·摘要——确定性，可复算。
    形状对齐对偶图口径「N 组结果 · M 字节」。"""
    for v in (results_count, byte_size):
        if not isinstance(v, int) or v < 0:
            return {"ok": False, "error": "count/size must be non-negative int",
                    "seal": SEAL}
    if not isinstance(digest, str) or len(digest) != 64:
        return {"ok": False, "error": "digest must be sha256 hex",
                "seal": SEAL}
    return {"ok": True, "results": results_count, "bytes": byte_size,
            "digest": digest, "seal": SEAL}


def exact_track(expected, actual):
    """底层轨：指纹相等校验。逐字段 diff（可复算到字段级）。"""
    if not (expected.get("ok") and actual.get("ok")):
        return {"ok": False, "error": "invalid fingerprint input", "seal": SEAL}
    fields = ("results", "bytes", "digest")
    diffs = [f for f in fields if expected[f] != actual[f]]
    return {"ok": not diffs, "track": "exact",
            "matched": not diffs, "diffs": diffs, "seal": SEAL}


def _cosine(a, b):
    num = sum(x * y for x, y in zip(a, b))
    da = sum(x * x for x in a) ** 0.5
    db = sum(x * x for x in b) ** 0.5
    if da == 0 or db == 0:
        return 0.0
    return num / (da * db)


def resemblance_track(space, expected_features, actual_features,
                      checklist=None, matched=None):
    """表层轨（Craft 式）：特征≈特征。两项并列、不加权合并：
      · sim：结构文本相似（phc_recall.embed 确定性嵌入 + 余弦）
      · coverage：清单逐项命中率（craft_gate.similarity_score）
    零像素：特征必须是 str 或 list[str]；bytes 输入拒绝（像素委托外部）。"""
    for name, feats in (("expected", expected_features),
                        ("actual", actual_features)):
        if isinstance(feats, (bytes, bytearray)):
            return {"ok": False, "error": "%s 含像素数据——零像素纪律："
                    "委托外部比对，回填结构化特征" % name, "seal": SEAL}
    fe = " ".join(expected_features) if isinstance(expected_features, list) \
        else str(expected_features)
    fa = " ".join(actual_features) if isinstance(actual_features, list) \
        else str(actual_features)
    from holoaeon.phc_recall import embed
    sim = round(_cosine(embed(space, fe), embed(space, fa)), 4)
    coverage = None
    if checklist is not None:
        from holoaeon.craft_gate import similarity_score
        r = similarity_score(checklist, matched or [])
        coverage = r["score"] if r["ok"] else None
    return {"ok": True, "track": "resemblance", "sim": sim,
            "coverage": coverage, "seal": SEAL}


def twin_verdict(exact, resemblance, like_threshold=0.85):
    """四态规则裁决（正交合成，非加权）：verdict + 处置建议。
    like 取 sim；若 coverage 并存，取两者较小值（短板决定像）。"""
    like = resemblance.get("sim", 0.0)
    cov = resemblance.get("coverage")
    if cov is not None:
        like = min(like, cov)
    like_ok = like >= like_threshold
    if exact.get("matched") and like_ok:
        v = "PASS"
    elif exact.get("matched"):
        v = "CORRECT_BUT_UNLIKE"
    elif like_ok:
        v = "FAITHFUL_BUT_WRONG"
    else:
        v = "FAIL"
    return {"ok": True, "verdict": v, "meaning": VERDICTS[v],
            "exact_matched": bool(exact.get("matched")),
            "like": like, "like_threshold": like_threshold,
            "dispositions": {"CORRECT_BUT_UNLIKE":
                             "craft refine 循环修表层",
                             "FAITHFUL_BUT_WRONG":
                             "底层复算逐字段定位（exact.diffs）"},
            "blended_score": None,  # 正交不标量压缩：显式置空
            "seal": SEAL}


class AuditTrail:
    """核对过程证据链（同构 EvidenceLedger/MLPS3）：append-only + SHA 链。"""

    def __init__(self):
        self.entries = []
        self._prev = ""

    def add(self, event, detail):
        digest = hashlib.sha256(
            (self._prev + event + detail).encode("utf-8")).hexdigest()
        self.entries.append({"event": event, "detail": detail,
                             "sha": digest, "ts": time.strftime("%H:%M:%S")})
        self._prev = digest
        return {"ok": True, "count": len(self.entries), "seal": SEAL}

    def verify(self):
        prev = ""
        for i, e in enumerate(self.entries):
            expect = hashlib.sha256(
                (prev + e["event"] + e["detail"]).encode("utf-8")).hexdigest()
            if e["sha"] != expect:
                return {"ok": False, "broken_at": i, "seal": SEAL}
            prev = e["sha"]
        return {"ok": True, "entries": len(self.entries), "seal": SEAL}


def verify_twin(space, expected_fp, actual_fp, expected_features,
                actual_features, checklist=None, matched=None,
                like_threshold=0.85, trail=None):
    """总闸：双轨全跑 + 四态裁决 + 证据链登记。"""
    exact = exact_track(expected_fp, actual_fp)
    rese = resemblance_track(space, expected_features, actual_features,
                             checklist, matched)
    v = twin_verdict(exact, rese, like_threshold)
    out = {"ok": True, "exact": exact, "resemblance": rese,
           "verdict": v["verdict"], "meaning": v["meaning"],
           "disposition": v["dispositions"].get(v["verdict"], "无"),
           "like": v["like"], "blended_score": None, "seal": SEAL}
    if trail is not None:
        trail.add("twin_verdict", out["verdict"])
        out["trail"] = trail.verify()
    return out


def audit():
    """总闸快照：report-only。"""
    return {"seal": SEAL, "ring": CHAIN_POSITION["ring"],
            "layer": CHAIN_POSITION["layer"], "axiom": TWIN_AXIOM,
            "verdicts": sorted(VERDICTS),
            "reused": ("phc_recall.embed", "craft_gate.similarity_score"),
            "zero_pixel": True, "no_blended_score": True, "neural": False}

```

## 6. 测试完整代码 `tests/test_twin_verify.py`

```python
# -*- coding: utf-8 -*-
"""V44 双轨核对引擎测试。零依赖，确定性断言。"""
import unittest

from holoaeon import twin_verify as tv
from holoaeon.hypervector import HypervectorConfig, HypervectorSpace
from holoaeon.phc_recall import embed


def _space():
    return HypervectorSpace(HypervectorConfig(dim=256))


def _fp(results, nbytes, digest):
    return tv.fingerprint(results, nbytes, digest)


SHA1 = "a" * 64
SHA2 = "b" * 64


class TestTwinVerify(unittest.TestCase):
    def test_chain_position(self):
        self.assertEqual(tv.CHAIN_POSITION["ring"], 12)
        self.assertEqual(tv.CHAIN_POSITION["layer"], "verify（双轨核对层）")

    def test_seal(self):
        self.assertEqual(tv.SEAL, "潮起开门，潮落闭嘴")

    def test_axiom(self):
        self.assertIn("正交", tv.TWIN_AXIOM)
        self.assertIn("全息通过", tv.TWIN_AXIOM)

    def test_fingerprint_deterministic(self):
        a = _fp(3205, 63, SHA1)
        b = _fp(3205, 63, SHA1)
        self.assertEqual(a, b)
        self.assertEqual(a["results"], 3205)
        self.assertEqual(a["bytes"], 63)

    def test_fingerprint_rejects_bad(self):
        self.assertFalse(_fp(-1, 63, SHA1)["ok"])
        self.assertFalse(_fp(10, 63, "short")["ok"])

    def test_exact_track_match_and_diff(self):
        ok = tv.exact_track(_fp(3205, 63, SHA1), _fp(3205, 63, SHA1))
        self.assertTrue(ok["matched"])
        bad = tv.exact_track(_fp(3205, 63, SHA1), _fp(3204, 63, SHA2))
        self.assertFalse(bad["matched"])
        self.assertIn("results", bad["diffs"])
        self.assertIn("digest", bad["diffs"])

    def test_resemblance_identical_text(self):
        r = tv.resemblance_track(_space(), "贪吃蛇网页游戏 玩法 配色",
                                 "贪吃蛇网页游戏 玩法 配色")
        self.assertEqual(r["sim"], 1.0)

    def test_resemblance_similar_beats_unrelated(self):
        sp = _space()
        close = tv.resemblance_track(sp, "冠心病 胸闷 心悸",
                                     "患者胸闷 心前区不适 心悸")
        far = tv.resemblance_track(sp, "冠心病 胸闷 心悸",
                                   "腰椎间盘突出 下肢放射痛")
        self.assertGreater(close["sim"], far["sim"])

    def test_resemblance_rejects_pixels(self):
        r = tv.resemblance_track(_space(), b"\x89PNG", "特征")
        self.assertFalse(r["ok"])
        self.assertIn("零像素", r["error"])

    def test_resemblance_coverage(self):
        r = tv.resemblance_track(_space(), "特征集", "特征集",
                                 checklist=["玩法", "计分", "配色"],
                                 matched=["玩法", "配色"])
        self.assertAlmostEqual(r["coverage"], 0.6667, places=3)

    def test_verdict_pass(self):
        v = tv.twin_verdict({"matched": True}, {"sim": 0.95})
        self.assertEqual(v["verdict"], "PASS")

    def test_verdict_correct_but_unlike(self):
        v = tv.twin_verdict({"matched": True}, {"sim": 0.5})
        self.assertEqual(v["verdict"], "CORRECT_BUT_UNLIKE")
        self.assertIn("refine", v["dispositions"]["CORRECT_BUT_UNLIKE"])

    def test_verdict_faithful_but_wrong(self):
        v = tv.twin_verdict({"matched": False}, {"sim": 0.95})
        self.assertEqual(v["verdict"], "FAITHFUL_BUT_WRONG")
        self.assertIn("复算", v["dispositions"]["FAITHFUL_BUT_WRONG"])

    def test_verdict_fail(self):
        v = tv.twin_verdict({"matched": False}, {"sim": 0.3})
        self.assertEqual(v["verdict"], "FAIL")

    def test_no_blended_score(self):
        v = tv.twin_verdict({"matched": True}, {"sim": 0.9})
        self.assertIsNone(v["blended_score"])  # 正交不标量压缩

    def test_coverage_shortboard_rule(self):
        # sim 高但 coverage 低 → 短板决定 like → 走样
        v = tv.twin_verdict({"matched": True},
                            {"sim": 0.99, "coverage": 0.5})
        self.assertEqual(v["verdict"], "CORRECT_BUT_UNLIKE")

    def test_audit_trail_chain_and_tamper(self):
        t = tv.AuditTrail()
        t.add("check1", "exact")
        t.add("check2", "resemblance")
        self.assertTrue(t.verify()["ok"])
        t.entries[0]["event"] = "TAMPERED"
        self.assertFalse(t.verify()["ok"])

    def test_verify_twin_end_to_end_pass(self):
        r = tv.verify_twin(_space(),
                           _fp(3205, 63, SHA1), _fp(3205, 63, SHA1),
                           "贪吃蛇网页游戏 玩法 配色",
                           "贪吃蛇网页游戏 玩法 配色",
                           checklist=["玩法", "配色"], matched=["玩法", "配色"])
        self.assertEqual(r["verdict"], "PASS")
        self.assertIsNone(r["blended_score"])

    def test_verify_twin_end_to_end_wrong(self):
        r = tv.verify_twin(_space(),
                           _fp(3205, 63, SHA1), _fp(3204, 63, SHA1),
                           "特征A 特征B", "特征A 特征B")
        self.assertEqual(r["verdict"], "FAITHFUL_BUT_WRONG")
        self.assertIn("复算", r["disposition"])

    def test_verify_twin_with_trail(self):
        t = tv.AuditTrail()
        tv.verify_twin(_space(), _fp(1, 1, SHA1), _fp(1, 1, SHA1),
                       "x", "x", trail=t)
        self.assertTrue(t.verify()["ok"])

    def test_audit_snapshot(self):
        s = tv.audit()
        self.assertTrue(s["zero_pixel"])
        self.assertTrue(s["no_blended_score"])
        self.assertFalse(s["neural"])
        self.assertIn("phc_recall.embed", s["reused"])
        self.assertIn("craft_gate.similarity_score", s["reused"])


if __name__ == "__main__":
    unittest.main()

```

> 实验田实测记录（零虚构）：`python -m unittest discover -s tests` → **Ran 21 tests, OK（一次性全绿，零修正）**。
> 依赖链实测：实验田复刻拷 spec/envelope/graph/guard/bus/hypervector/craft_gate/phc_recall；craft_gate 从 V43 投喂包代码块提取（仓内 V43 尚未执行时点的自洽验证）。
> 语义实证：「冠心病 胸闷 心悸」vs「患者胸闷 心前区不适」相似度 > vs「腰椎间盘突出」——表层轨语义分辨生效；「3205 组结果·63 字节」指纹口径入 fingerprint 测试——底层轨对偶图对齐。

## 7. 红线对账表（工程维度不变）

| 红线 | 本包动作 | 对账 |
|---|---|---|
| VERSION=0.9.1 冻结 | 不碰 | ✅ |
| layers=8 / BUILTIN_LAYERS L1-L8 | 不碰 | ✅ |
| PACK_ORDER=9 / EXTRA_PACK_ORDER=19 | 不加新扩展包（模块级 1+1） | ✅ |
| diff0 基准 6d119b2a | 不碰 workload | ✅ 零漂移 |
| 零依赖纪律 | 纯标准库+同仓 phc_recall/craft_gate/hypervector（audit 断言 reused） | ✅ |
| 零像素纪律 | resemblance_track 拒绝 bytes 输入（测试断言），像素比对委托外部 | ✅ |
| 真实性/零虚构 | AuditTrail SHA 链+篡改检测（测试覆盖）；exact 轨逐字段可复算 | ✅ |
| 正交不压缩 | blended_score 显式 None（测试断言）；短板规则 like=min(sim,coverage) | ✅ |
| 处置权分离 | 四态各带处置建议；裁决 report-only 不自动返工 | ✅ |
| 谦抑记谱 | 复算精神同源：关联声明不计 SAME_AS（docstring+CHAIN_POSITION） | ✅ |
| 真实复用不重写 | 引擎件=phc_recall.embed+craft_gate.similarity_score（audit 断言） | ✅ |
| DOC_VERSION | 0.9.37 → 0.9.38（唯一升号点） | ✅ |
| 封口密语 | 潮起开门，潮落闭嘴 | ✅ |

## 8. 执行步骤（A-H）

- A. 校验封口密语（§0）；确认 V42、V43 均已执行（phc_recall+craft_gate 可 import、DOC=0.9.37），实时 git log 为准。**不满足即停**。
- B. 写入 `holoaeon/twin_verify.py`（§5 原样，一字不改）。
- C. 写入 `tests/test_twin_verify.py`（§6 原样）。
- D. `python -m unittest tests.test_twin_verify -v` → 必须 21/21 OK。
- E. 全量回归：主测试套（含 V41 25 条+V42 18 条+V43 19 条）+ check_dimension_lock.py + check_sums.py → 全绿且 SHA256SUMS 零漂移。
- F. README 能力清单追加一行；`DOC_VERSION` → 0.9.38。
- G. git commit（信息含 "V44 双轨核对引擎 twin_verify · REA×Craft Anything 融合 · 底层复算轨+表层相似轨+四态裁决(走样/伪合/全息通过/双失) · 正交不压缩blended=None · 零像素特征≈特征 · 真实复用phc_recall.embed+craft_gate.similarity_score · 维度不变 · DOC 0.9.37->0.9.38"），推送五地。
- H. 回执（§9）原样返回 WorkBuddy 总监侧。

## 9. 回执格式（豆包执行后返回）

```json
{
  "feed": "V44_TWIN_VERIFY",
  "seal": "潮起开门，潮落闭嘴",
  "executed": true,
  "head": "<执行后 SHA>",
  "doc_version": "0.9.38",
  "tests_twin_verify": "21/21 OK",
  "regression": "<主套结果>",
  "dimension_lock": "PASS",
  "sums_drift": 0,
  "lineage_entry": "复算精神同源：关联声明，不计SAME_AS",
  "notes": "<异常或偏差说明，无则空>"
}
```

## 10. 本包不做什么（显式边界）

1. 不做像素级比对（零像素：委托外部，回填结构化特征）。
2. 不做加权融合分数（正交维度不标量压缩）。
3. 裁决后不自动返工——处置建议 report-only，refine/复算由人类或上游链路决策。
4. 不重写两轨引擎件（phc_recall.embed / craft_gate.similarity_score 原样复用）。
5. 不加扩展包、不碰 BUILTIN_LAYERS、不碰源码纪律层。

—— 投喂包完。潮起开门，潮落闭嘴。
