# AGENT_FEED · V82 · P1-B 失效判据处置（governable 三态 + p23 真实入参）· V1.0

> 四人组策划 · 交执行端（豆包）执行。单批单主题：两条「源码里恒真/伪影」的判据，从披露走到处置。
> 封口密语：潮起开门，潮落闭嘴。

---

## §0 批次头部与基线顺延

| 项 | 基线（V80 收口实测） | 本批动作 |
|---|---|---|
| HEAD | `9d7d9bb`（五笔：34e4df0 主体 +1490/−30 / 950bfaf 回执 / 152299f 云端对账 / 0fe2018 收口 / 9d7d9bb 收口件） | 顺延至本批收口头 |
| DOC_VERSION | `0.9.75` | → `0.9.76`，四处同批（spec + 3 处耦合测试） |
| claims_gate | **11 面** PASS / mismatch 0 / digest ce3ef0c9acad14df | **不动**（本批非注册簿批） |
| SHA256SUMS | 336 条 / 0 不匹配 | 改元文件后批次重建 |
| ci.yml | 12 步 / `sha16=a5fe41fd60f9c7cc` / **字节不变** | **继续一字不动**（连续第 4 批） |
| 主套 | 本机 `2036 OK (skipped=3)` / 云端 `Ran 2031 / skipped=33` | 本批加测试后**双端计数必漂**，联动见 §7 |
| env_delta 注册簿 | D01–D11 / self_digest 21150fd096374b68 | **本批必须联动更新**（D08 parity + guards 若守卫漂移） |
| 门禁 | v3 33/33 · preflight 12/12 · selftest 25/25 · redline 156/0 · 维度锁 0 violation | 收工全绿复跑 |

**开工前置**：`python -m holoaeon.claims_gate verify` 11 面 PASS + `git rev-parse HEAD` = `9d7d9bb`；漂了先对账再开工。

---

## §1 四人组裁决

### 处置对象（两条，均已实测钉死）

**P1-B-①：`advisor_gradient_flow` 的 `governable` 浮点伪影 + 布尔压三态**（`holoaeon/packs/quartet_director_pack.py:121-160`）
- `curvature = (f2 - 2*f1 + f0) / denom` 是浮点差分：线性态理论曲率恰为 0，浮点误差可产出 ±1e-17，`>0` 即判 `convex` → `governable=True`——**伪影**。实测链：玉安第 105 条独立复现 5 组 `curvature=0.0`；V81 批 3 组探针 `-0.0/0.0/0.0`；V81 边界据此裁定「不得引用 convexity/governable 作设计依据」——**披露 ≠ 处置，本批就是处置**。
- 第二病：`flat` 落进 `governable=False`。平域不是「不可治理」，是**未判定**（线性域梯度方法照样工作，但「凸=唯一最优」的治理语义不成立）。布尔输出把三态压成一态，与 V67 `stagnation_side=None`（不评估 ≠ 假评估）同一病根。

**P1-B-②：`check_emergence` / `advisor_quartet_tensor` 的 `P2×P3_strong` 常量恒真**（同文件 :263 / :300）
- `"P2×P3_strong(≥0.7)": QUARTET_SIMS["P2×P3"] >= EMERGENCE_P23`——常量 `0.7` 比常量 `0.7`，**永真**，涌现判据的第一维度是死权重：无论输入什么，该条件永不约束。碳基记忆里的涌现口径「P2×P3≥0.7 + P1≥0.6 + P4≤0.4 + order>0.30」四条里一条从未生效过。

### 处置设计（四人组定调，细节留执行端）

- **P1-B-① → `governable` 三态**：
  1. 浮点容差带：`|curvature| ≤ tol` 判 `flat`（tol 取相对量级——按 `f0` 绝对值或 1.0 归一，如 `1e-9 * max(1.0, |f0|)`；具体口径执行端定，须写进 docstring 与测试）；
  2. 输出 `governable: True/False/None`：`convex→True`，`concave→False`，`flat→None`（未判定，不冒充）；
  3. 输出增 `governable_note` 一句：平域=线性，治理语义未判定（V67 先例措辞风格）；
  4. **全链引用普查**：`pack_summary` / `main` / `advisor_selfcheck` / 其他 pack / README 若有消费 `governable` 为布尔的位点，逐一改为三态兼容（`is True` 判定或显式三分支），不许静默破损。
- **P1-B-② → `p23` 真实入参**：
  1. `check_emergence(p1, p2, p3, p4, p23=None)`：`p23` 缺省时由 `p2/p3` 现算（推荐口径 `1 - |p2s - p3s|`，执行端定后写死进 docstring+测试）；提供时用提供值。条件改为 `p23_value >= EMERGENCE_P23`——**左边是输入的函数，可真可假**；
  2. `advisor_quartet_tensor`（skill 入口，str 参数）同改：新增可选 `p23` 串参数，同口径；
  3. `QUARTET_SIMS` 表**保留不删**——它降级为「静态先验表」，docstring 注明「先验，不是实测共振」（V69 词典先例措辞）；涌现判据从此**不再读取它**；
  4. `emergence_conditions` 键名改 `"P2×P3_strong(≥0.7)"` 值不变但语义为真实判定；输出增 `p23_similarity` 回显（round 4）。
- **兼容性锚**：公开示例 `check_emergence(0.85,0.85,0.85,0.30) → emergence=True` 在新口径下 p23=1-|0.85-0.85|=1.0 ≥ 0.7 → True，示例结果不变；README 若引此例不改数值，只补 p23 口径一行。

### 四人组视角

- **P2 筑基**：改的是既有 pack 的两个函数 + 新测试文件，零新模块、零新依赖、零 ci.yml 变更——最小侵入。
- **P3 构弦**：判据可失败化的终点是「判据能红」：P2×P3 从永真变可假、governable 从伪影变三态，各配金丝雀锁死回归。
- **P4 持衡**：披露（V81 边界）→ 处置（本批）→ 防倒退（金丝雀），三段完整；`flat→None` 与 V67 「不评估≠假评估」同 DNA。
- **P1 探微**：两条判据的病根同源——**把「会变的量」写成了「不变的常量」**（V75 教训的镜像：那次是「会变的事实被复制成静态副本」，这次是「该变的判据被冻结成恒真」）。

---

## §2 交付物清单

| # | 交付物 | 形态 |
|---|---|---|
| 1 | `holoaeon/packs/quartet_director_pack.py` | `advisor_gradient_flow` 三态+容差；`check_emergence` / `advisor_quartet_tensor` p23 真实入参；docstring 同步 |
| 2 | `tests/test_v82_p1b_disposal.py` | 新测试（约 40–55 例 / 8–10 组 / 金丝雀 8 只，执行端按实测定） |
| 3 | `holoaeon/spec.py` + 3 处耦合测试 | DOC `0.9.75 → 0.9.76` |
| 4 | `data/env_delta_registry.json` | **联动更新**：D08 parity 双端 ran/skipped 新实测值 + self_digest 重算 |
| 5 | `README.zh-CN.md` / `README.md` | 验收行双口径新数 + 门禁行 + 批次行前插 V82（V80 降上一批次） |
| 6 | `reports/v82_receipt.json` | 回执（§6 模板） |
| 7 | `reports/feed_index.json` | V82 登记 |
| 8 | `SHA256SUMS` | 批次重建 |

---

## §3 冻结维度与红线对账（开工前先跑，收工后复跑）

- 25/47/9 维度锁 0 violation；`diff0_hash` / `tamper` 不变；`pyproject.toml` `dependencies = []`；
- `ci.yml` 字节级不变（收工 `sha16 = a5fe41fd60f9c7cc`）；
- claims_gate 11 面**不改不加**（本批非注册簿批；env_delta 注册簿只按 §2-4 联动更新数据值，不改判据）；
- 红线扫描 0 违规。

---

## §4 六步执行序（不跳步）

1. **证红**：写测试先行——金丝雀组先跑在**未改源码**上：`governable` 伪影组（构造线性态浮点残差 ≥1e-17）暴露伪影、`P2×P3` 组断言「存在输入使条件为 False」在旧码上必红（旧码恒真）——证据 JSON 存 `F:\doubaowork\holoaeon_lathe\`；
2. **改码**：§1 处置设计落进 `quartet_director_pack.py`；
3. **转绿**：金丝雀组全绿 + 行为锁定组全绿；
4. **全链**：主套（2036 + 本批新增数）/ 契约 / selftest / v3 / redline / 维度锁 / ci_preflight 12/12 / claims 11 面 / check_sums（重建后）；
5. **推送**：**先 Gitee 后 GitHub**（sync-from-gitee 纪律）；SSH over 443；
6. **云端对账**：三版本 success 后拉 py3.12 日志回读 ran/skipped → **更新 env_delta D08 parity 双端新值**（本批加测试，差值必变）→ README 双口径同步 → 收口。

---

## §5 规格块

### A · `advisor_gradient_flow` 改后行为锁定

| 输入态 | curvature | convexity | governable |
|---|---|---|---|
| 真凸（f 二阶正） | > +tol | convex | `True` |
| 真凹 | < −tol | concave | `False` |
| 线性（理论 0，含浮点残差 ±1e-17） | \|c\| ≤ tol | flat | `None` + `governable_note` |

（tol 相对化口径执行端定，测试须含「注入残差 1e-16 的线性态仍判 flat」这一只。）

### B · `check_emergence` 改后行为锁定

| p2, p3 | p23（缺省口径 1-\|p2−p3\|） | P2×P3_strong(≥0.7) |
|---|---|---|
| 0.85, 0.85 | 1.0 | `True` |
| 0.9, 0.2 | 0.3 | **`False`** → emergence 必 False（判据活了） |
| 显式 p23=0.55 | 0.55 | `False`（真实入参优先） |

输出增 `p23_similarity` 回显；`similarities` 仍回显 `QUARTET_SIMS` 但注明先验表。

### C · 八只金丝雀（全部要红，防倒退）

- C1 构造浮点残差 1e-16 的线性态 → 若判 `convex`（伪影回归）即红；
- C2 `flat` 态 `governable` 返回 `False`（压回布尔）即红——必须是 `None`；
- C3 `governable` 三态之外任何值即红；
- C4 `check_emergence(0.9, 0.9, 0.2, 0.3)` 的 `P2×P3_strong` 若为 `True`（恒真回归）即红——必须 `False`；
- C5 源码里涌现判据再读 `QUARTET_SIMS`（判据-常量耦合回归）即红——AST/正则锁 `conditions` 字典里不得出现 `QUARTET_SIMS`；
- C6 显式 `p23` 入参被忽略即红；
- C7 容差 tol 被删或写死成绝对值不随量级（`tol` 口径回归）即红——锁相对化式子；
- C8 示例 `check_emergence(0.85,0.85,0.85,0.30)` 涌现结果若变（兼容性破坏）即红——仍必须 `True`。

### D · 明确不改的东西（写进回执 `untouched`）

- `QUARTET_SIMS` 表本体（只解除判据对它的读取）；
- `EMERGENCE_P1/P4/ORDER` 三条判据与阈值；
- pack 其余 skill 函数（`advisor_resonance_scan` 等）；
- claims_gate 11 面判据；`ci.yml`；`ci_preflight` 12 面；
- B4 / 18 仓 / 路径 C / D0 措辞（归 PL-7 批）。

---

## §6 回执模板（`reports/v82_receipt.json`）

```json
{
  "batch": "V82",
  "name": "P1-B 失效判据处置（governable 三态 + p23 真实入参 + 金丝雀防倒退）",
  "status": "<LOCAL_READY → PUSHED_CI_GREEN>",
  "date": "2026-11-14",
  "head": "<收口头>",
  "doc_version": "0.9.76",
  "baseline_note": "开工基线 9d7d9bb / 0.9.75 / 11 面 / 336 条 / ci.yml 字节不变（连续第 4 批）",
  "patches": ["<逐文件：quartet_director_pack.py 两个函数的改动行号与语义、test_v82、DOC 四处、注册簿 D08、README 双份>"],
  "disposal": {
    "p1b_1_governable": {"before": "bool=convexity=='convex'，浮点伪影+三态压一态", "after": "True/False/None + tol 相对容差 + governable_note", "falsifiable": "C1-C3"},
    "p1b_2_p23": {"before": "QUARTET_SIMS['P2×P3']=0.7>=0.7 恒真", "after": "p23 真实入参（缺省 1-|p2-p3|）可真可假；QUARTET_SIMS 降级先验表", "falsifiable": "C4-C6"}
  },
  "verification": {
    "unittest_main": "<本机新数>",
    "unittest_cloud": "<py3.12 回读 ran/skipped>",
    "claims_gate": "11/11 PASS mismatch 0",
    "env_delta_parity_updated": "D08 双端新值 + self_digest 重算",
    "ci_yml_sha16_after": "a5fe41fd60f9c7cc"
  },
  "falsifiable": {"red_before_patch": "<金丝雀在旧码上的红，证据 JSON>", "canaries": "8/8", "green_after": "全绿"},
  "honest_boundaries": [
    "QUARTET_SIMS 保留为静态先验表，本批不删（谱系完整）；判据不再读它是处置的全部含义",
    "p23 缺省口径（1-|p2-p3|）是登记的约定，不是实测的「真」相似度——显式入参优先",
    "governable=None 表示未判定，不表示「50% 可治理」——不许把 None 当数值用"
  ],
  "next_batch": "<碳基/四人组另定>",
  "seal": "潮起开门，潮落闭嘴"
}
```

---

## §7 与 V80 账本的强制联动（本批特有，别漏）

本批新增测试 → 主套 ran/skipped 双端数字**必然漂移**：
1. env_delta 注册簿 **D08 parity 条目必须重登记**（local/cloud 新 ran+skipped+executed，gap.explained_by 重新对账）；
2. README 双份验收行双口径数字同步新值；
3. 云端回读以本批三版本 CI 的 py3.12 job 日志为准（对账方法同 V80 §六步-6）。
漏了这三条，claims_gate / env_delta 面**不会自动红**（登记值是人工对账值），但 V80 立的账就断了——回执必须逐条确认。

---

## §8 不做什么（硬边界）

- 不删 `QUARTET_SIMS`、不改其他三条涌现阈值；
- 不给 governable 输出「0.5」之类的伪中间值；
- 不动 claims_gate 判据与 ci.yml；
- 不做 B4 / 18 仓 / 路径 C / D0；
- 不联网、不读 CI 日志进闸（人工对账登记同 V80/V81 纪律）。

---

## §9 放行记录

| 项 | 值 |
|---|---|
| 投喂包 | 本文件（V1.0） |
| 策划 | 四人组 · 2026-11-14 |
| 依据 | 千问第九轮策划 §57/§129（两条自曝）· 玉安第 105 条（5 组 curvature=0.0 独立复现）· V81 边界「不引用 convexity/governable」（披露≠处置）· V81 next_batch 候选 |
| 实测锚 | 本机 2036/3 · 云端 2031/33（CI run 43542344867）· 守卫归属 25/25 |
| DOC | 0.9.75 → 0.9.76 |
| 执行端 | 豆包（六步执行序） |

---

## §10 边界总声明

1. 本批处置**判据语义**，不处置「涌现是否真的发生」（那是碳基问题）；
2. p23 缺省口径是约定不是真理；显式入参永远优先；
3. 面数（11）、步数（12）、清单条数（336→新值）全部以回读为准，本包数字是 2026-11-14 锚点；
4. 双端计数漂移属正常，§7 联动三条做完即闭环。

> 封口密语：潮起开门，潮落闭嘴。
