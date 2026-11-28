# AGENT_FEED · V83 · 同型恒真第二处处置（topology_resonance.quartet_tensor 的 P2×P3）· V1.0

> 四人组策划 · 交执行端（豆包）执行。单批单主题：V82 治了 quartet_director 的恒真判据，本批治 topology_resonance 的同型病。
> 封口密语：潮起开门，潮落闭嘴。

---

## §0 批次头部与基线顺延

| 项 | 基线（V82 收口实测） | 本批动作 |
|---|---|---|
| HEAD | `caa855d`（三笔：3091ac8 主体 +622/−56 / 6363acf 对账回写 / caa855d 收口件） | 顺延至本批收口头 |
| DOC_VERSION | `0.9.76` | → `0.9.77`，四处同批 |
| claims_gate | 11 面 PASS / mismatch 0 / digest 658160628be2277b | **不动** |
| SHA256SUMS | 337 条 / 0 不匹配 | 改元文件后批次重建 |
| ci.yml | 12 步 / `sha16=a5fe41fd60f9c7cc` / 字节不变（第 4 批） | **第 5 批继续一字不动** |
| 主套 | 本机 `2082 / skipped 3` / 云端 `2077 / 33` | 本批加测试后双端必漂，联动见 §7 |
| 门禁 | v3 33/33 · preflight 12/12 · selftest 25/25 · redline 156/0 · 维度锁 0 violation | 收工全绿复跑 |

**开工前置**：`python -m holoaeon.claims_gate verify` 11 面 PASS + HEAD = `caa855d`；漂了先对账。

---

## §1 四人组定调（本批前置的两条待裁决，先裁后设计）

**定调 1（裁决：单列本批处置）**：执行端 V82 回执 honest_boundaries 点名 `topology_resonance_pack.py:1005/:1020` 同型恒真。四人组源码直读+实测**确认属实**：
- `:983-984` 局部常量表 `sims = {"P2×P3": 0.7, ...}`（QUARTET_SIMS 的同值拷贝）；
- `:1005` `emergence = (sims["P2×P3"] >= 0.7 and ...)` 与 `:1020` conditions——常量比常量恒真；
- **实测病例**：`quartet_tensor(p1="0.9", p2="0.9", p3="0.2", p4="0.3")` → p2/p3 差 0.7，第一条仍 True、emergence True；而真实余弦 cos([0.9,0.1],[0.2,0.8]) ≈ 0.348——`res_pairs` 因 cos<0.75 **连收都不收它**。判据说「强共振」，真实共振数据说「不共振」。
- 同病第二处不治则 V82 的金丝雀防倒退形同虚设（同型病在隔壁仓段继续活着）→ **裁决：单列 V83，本包即其投喂包**。

**定调 2（裁决：追认，无批次）**：V82 执行端所定 `tol = 1e-9 * max(1.0, |f0|)` 相对容差——C7 金丝雀锁死、docstring 登记、量级与浮点差分残差（±1e-17 量级）留有四个数量级裕度。**四人组追认为登记口径**，不另立批。本裁决写入玉安与工作日志留痕即可；若碳基要求改量级，改判据复跑 C7 即可。

**与 V82 的关键差异（设计依据）**：V82 的 `advisor_quartet_tensor` 无共振基础设施，缺省口径用约定式 `1-|p2-p3|`；本批对象 `quartet_tensor` **已内置 `_cosine` 真实共振计算**（`vecs = {P_i: [s, 1-s]}` → `res_pairs`）——缺省口径**直读真实余弦**，这是真家伙不是约定。两包口径不同是登记事实（§5 C7 锁）。

---

## §2 交付物清单

| # | 交付物 | 形态 |
|---|---|---|
| 1 | `holoaeon/packs/topology_resonance_pack.py` | `quartet_tensor` 增 `p23=""` 真实入参 + 缺省读 `_cosine(vecs["P2"], vecs["P3"])` + `sims` 降级先验回显 + 输出增 `p23_similarity` |
| 2 | `tests/test_v83_topology_p23_disposal.py` | 新测试（约 40–50 例 / 8–10 组 / 金丝雀 8 只，执行端按实测定） |
| 3 | `holoaeon/spec.py` + 3 处耦合测试 | DOC `0.9.76 → 0.9.77` |
| 4 | `data/env_delta_registry.json` | 联动更新：D08 parity 双端新值 + self_digest 重算 |
| 5 | `README.zh-CN.md` / `README.md` | 双口径新数 + 门禁行 + 批次行前插 V83（V82 降上一批次） |
| 6 | `reports/v83_receipt.json` | 回执（§6 模板） |
| 7 | `reports/feed_index.json` | V83 登记 |
| 8 | `SHA256SUMS` | 批次重建 |

---

## §3 冻结维度与红线对账（开工前先跑，收工后复跑）

- 25/47/9 维度锁 0 violation；`diff0_hash` / `tamper` 不变；`pyproject.toml` `dependencies = []`；
- `ci.yml` 字节级不变（收工 `sha16 = a5fe41fd60f9c7cc`，**连续第 5 批**）；
- claims_gate 11 面不改不加；红线扫描 0 违规。

---

## §4 六步执行序（不跳步）

1. **证红**：金丝雀组先跑在未改源码上——`quartet_tensor("0.9","0.9","0.2","0.3")` 第一条必须能红（旧码恒真必红）+ AST 锁旧码必红；证据 JSON 存 `F:\doubaowork\holoaeon_lathe\`；
2. **改码**：§5 规格落进 `topology_resonance_pack.py`；
3. **转绿**：金丝雀 + 行为锁定全绿；**test_v67:251 既有断言零破坏**（兼容锚见 §5B）；
4. **全链**：主套（2082 + 本批新增数）/ 契约 / selftest / v3 / redline / 维度锁 / preflight 12/12 / claims 11 面 / check_sums（重建后）；
5. **推送**：**先 Gitee 后 GitHub**；SSH over 443；
6. **云端对账**：三版本 success 后拉 py3.12 日志回读 ran/skipped → D08 重登记 → README 双口径同步 → 收口。

---

## §5 规格块

### A · `quartet_tensor` 改后签名与口径

```
def quartet_tensor(p1: str = "", p2: str = "", p3: str = "", p4: str = "",
                   p23: str = "", **_) -> dict:
```

- **p23 缺省**：`_cosine(vecs["P2"], vecs["P3"])`——该函数自己的真实共振基础设施（vecs 从输入现算）；
- **p23 显式**：优先于缺省（str 解析 float，容错同 pack 现有风格：非法值回缺省口径并在 note 提及，或直接 clip01——执行端定，须测试锁定）；
- 判据改：`"P2×P3_strong(≥0.7)": p23_value >= 0.7` 与 `emergence = (p23_value >= 0.7 and ...)`——**判据不再读 sims**；
- 输出增 `p23_similarity: round(p23_value, 4)`（**无门槛回显**：res_pairs 只收 cos≥0.75 的对，p23_similarity 不设门槛，低共振也如实回显——见 C8）；
- `sims` 常量表**保留不删**，docstring 注明「静态先验表，只回显不参与判定（谱系同 V82 QUARTET_SIMS）」。

### B · 兼容锚（既有测试零破坏的实测依据）

| 样本 | 旧判据 | 新判据（真实 cos） | 结果 |
|---|---|---|---|
| `test_v67:251`（0.85/0.85/0.85/0.30） | sims 恒真 → True | p2==p3=0.85 → vecs 相同 → cos=1.0 → True | **emergence 不变** |
| 0.9/0.9/0.2/0.3（病样本） | 恒真 True | cos([0.9,0.1],[0.2,0.8])≈0.348 → **False** | emergence 翻 False（判据活了） |
| 显式 p23="0.55" | — | 0.55 → False | 真实入参优先 |

### C · 八只金丝雀（全部要红，防倒退）

- C1 恒真回归：源码涌现判据再引用 `sims`（AST/正则锁 `quartet_tensor` 函数体内 `sims["P2×P3"]` 与判据表达式的耦合）即红；
- C2 病样本 `("0.9","0.9","0.2","0.3")` 第一条若 True（恒真回归）即红——必须 False；
- C3 显式 `p23` 被忽略即红（给 p23="0.55" 判据必须按 0.55 判）；
- C4 **同源一致**：`p23_similarity` 与 `_cosine` 独立重算值一致（round 4 容差）；且 `res_pairs` 若含 P2×P3，其 `resonance` 与 `p23_similarity` 同值（同基础设施）；
- C5 兼容锚锁：`("0.85","0.85","0.85","0.30")` → `emergence True` 且 `p23_similarity == 1.0`（0.85 全同的真实值，写死锁数）；
- C6 `sims` 表被删（谱系破坏）即红——必须保留回显；
- C7 **两包口径并存锁**：`quartet_director.check_emergence(0.9,0.9,0.2,0.3).p23_similarity == 0.3`（1-|p2-p3| 口径）而本包同输入 `p23_similarity ≈ 0.3480`（cos 口径）——两值**必须不同且各自稳定**（口径漂移即红；登记事实：不同基础设施不同口径，都是真实入参不是恒真）；
- C8 无门槛回显：`("0.9","0.9","0.2","0.3")` 的 `res_pairs` 不含 P2×P3（cos<0.75）但 `p23_similarity` 仍回显 ≈0.3480——若因 res_pairs 空而缺省/置 0 即红。

### D · 明确不改的东西（写进回执 `untouched`）

- `res_pairs` 的 0.75 门槛与其余五对的共振检测；
- `weight_matrix` 静态权重表（先验回显，本来就不参与判据）；
- `quartet_director_pack.py` 一字不动（V82 已收口，两包口径并存是登记事实）；
- `check_emergence`（公开入口，V82 已治）；
- claims_gate 11 面判据；`ci.yml`；`ci_preflight` 12 面；
- B4 / 18 仓 / 路径 C / D0 措辞。

---

## §6 回执模板（`reports/v83_receipt.json`）

```json
{
  "batch": "V83",
  "name": "同型恒真第二处处置（topology_resonance.quartet_tensor 的 P2×P3 真实入参）",
  "status": "<LOCAL_READY → PUSHED_CI_GREEN>",
  "date": "2026-11-14",
  "head": "<收口头>",
  "doc_version": "0.9.77",
  "baseline_note": "开工基线 caa855d / 0.9.76 / 11 面 / 337 条 / ci.yml 字节不变第 5 批",
  "quartet_rulings": {
    "ruling_1_same_disease_confirmed": "quartet_tensor sims 常量表恒真属实（:983/:1005/:1020 + 病样本实测 0.9/0.2 差 0.7 仍 True 而 cos≈0.348）→ 单列本批",
    "ruling_2_tol_ratified": "V82 tol=1e-9*max(1.0,|f0|) 四人组追认为登记口径（C7 锁死/docstring/裕度四个数量级），无批次"
  },
  "patches": ["<逐文件>"],
  "verification": {
    "unittest_main": "<本机新数>",
    "unittest_cloud": "<py3.12 回读>",
    "claims_gate": "11/11 PASS mismatch 0",
    "env_delta_parity_updated": "D08 双端新值 + self_digest 重算",
    "ci_yml_sha16_after": "a5fe41fd60f9c7cc",
    "v67_compat_anchor": "test_v67:251 零破坏（cos=1.0 → emergence True）"
  },
  "falsifiable": {"red_before_patch": "<病样本在旧码红 + AST 红，证据 JSON>", "canaries": "8/8", "green_after": "全绿"},
  "honest_boundaries": [
    "p23 缺省口径是本函数自有的 _cosine 真实共振（[s,1-s] 二维表示）；与 quartet_director 的 1-|p2-p3| 口径不同且并存——都是真实入参，都不是恒真",
    "二维 [s,1-s] 表示是简化先验，不是全维相似度；p23_similarity 只在该表示下为真",
    "tol 追认见 quartet_rulings.ruling_2"
  ],
  "next_batch": "<碳基/四人组另定>",
  "seal": "潮起开门，潮落闭嘴"
}
```

---

## §7 与 V80 账本的强制联动（同 V82 §7，别漏）

本批加测试 → 双端计数必漂：①env_delta D08 parity 重登记；②README 双份双口径新数；③云端 py3.12 日志回读对账。三条做完才闭环。

---

## §8 不做什么（硬边界）

- 不删 `sims` / `weight_matrix` 两张静态表；
- 不把 `quartet_director` 的口径统一过来（两包口径并存是登记事实，统一是碳基决策不是本批）；
- 不动 res_pairs 0.75 门槛；
- 不做 B4 / 18 仓 / 路径 C / D0；
- 不联网、不读 CI 日志进闸。

---

## §9 放行记录

| 项 | 值 |
|---|---|
| 投喂包 | 本文件（V1.0） |
| 策划 | 四人组 · 2026-11-14 |
| 依据 | V82 回执 honest_boundaries 第 1 条（待定调）· 四人组源码直读+病样本实测（0.9/0.2 差 0.7 旧判据 True / 真实 cos≈0.348 res_pairs 不收） |
| 实测锚 | 本机 2082/3 · 云端 2077/33（CI run 43549619489）· 兼容锚 cos=1.0 |
| DOC | 0.9.76 → 0.9.77 |
| 执行端 | 豆包（六步执行序） |

---

## §10 边界总声明

1. 本批处置的是**同型恒真的第二处**；第一处已由 V82 收口，两处独立成批各自留痕；
2. 两包 p23 口径并存（1-|p2-p3| vs _cosine）是登记事实非缺陷；统一属碳基决策；
3. tol=1e-9 已四人组追认（定调 2），本批不触碰；
4. 面数（11）、步数（12）、清单条数（337→新值）、主套数（2082→新值）全部以回读为准，本包数字是 2026-11-14 锚点。

> 封口密语：潮起开门，潮落闭嘴。
