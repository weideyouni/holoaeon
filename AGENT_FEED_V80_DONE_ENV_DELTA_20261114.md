# AGENT_FEED · V80 · 云端环境差异可失败化（ENV_DELTA 注册簿）· V1.0

> 四人组策划 · 交执行端（豆包）执行。单批单主题：把「本地全绿、云端少跑」从口径运气变成机器判据。
> 封口密语：潮起开门，潮落闭嘴。

---

## §0 批次头部与基线顺延

| 项 | 基线（V79 收口实测） | 本批动作 |
|---|---|---|
| HEAD | `e391157`（509d20e 主体 + f8db323 收口 + e391157 回执校准） | 顺延至本批收口头 |
| DOC_VERSION | `0.9.74`（spec.py:DOC_VERSION + 3 处耦合测试） | → `0.9.75`，四处同批 |
| claims_gate | **10 面** PASS / mismatch 0 / digest d9ca483a454f85aa | 长第 11 面 `env_delta_consistency` |
| SHA256SUMS | 334 条 / 0 mismatch（LF 口径） | 改元文件后批次重建 |
| ci.yml | 12 步 / `sha16=a5fe41fd60f9c7cc` / **字节不变** | **本批继续一字不动**（复用已入 CI 的第 9 道 Claims gate） |
| 主套 | 本机 `Ran 1981 OK (skipped=3)` | **双口径登记**（见 §1 实测） |
| 契约套 | 本机 `Ran 184 OK (skipped=0)` | **双口径登记** |
| 五地 | S1/S2/S3=`e391157` / S4 PASS / S5 718=718 | 收口后同批同步 |

**开工前置**：`python scripts/check_dimension_lock.py` + `python -m holoaeon.claims_gate verify` 双绿；HEAD 实测 = `e391157`，若已漂移先对账再开工。

---

## §1 四人组裁决（实测先行，四视角）

### 本批的病根：第一次有了数字

V78a `ci_preflight.py` docstring 点名过四项环境差异（F 盘素材 / 客仓 / 交付包 / CRLF），V78b 治掉了 CRLF（LF 归一化口径），V81 治掉了时区（`_today_cst`）。但**剩下的差异从未被计量**。2026-11-14 四人组实测（CI run `43528852884` on 509d20e，py3.12 job 日志回读 vs 本机）：

| 套 | 本机 | 云端 py3.12 | 差 |
|---|---|---|---|
| 主套 | `Ran 1981 / skipped=3` | `Ran 1976 / skipped=33` | **发现数 -5，执行数 -35** |
| 契约套 | `Ran 184 / skipped=0` | `Ran 184 / skipped=11` | **执行数 -11** |

**云端合计少执行 46 个测试，两个 job 一样显示绿。** 本机 3 处 skip 均为 `memory_of_yuan 未安装（V17 未执行）`（仓外模块，本机这个解释器没装）；云端 33+11 处 skip 的构成只能静态推（CI 不带 `-v`，日志里没有理由行）。静态普查（tests/ + tests_contract/ 装饰器级守卫）共 9 处：F 盘类 5（v68:362 / v70:320 HAVE_SITE / v71:377,391,398）+ 客仓/包类 4（test_dual_sync:62 IVSA_ROOT / test_plugin_runtime:34,42 / test_v43:49 PKG）。**9 处装饰器解释不了 44 处 skip**——其余必然来自模块内条件定义（`Ran` 差 5 也指向它），这是本批要钉死的第一块空白。

### 四人组视角

- **P2 筑基（工程）**：不新建独立模块跑新通道。`claims_gate` 已在 CI 第 9 道连续三批字节级免改 `ci.yml`（V75→V79），第 11 面复用同一通道，零成本最优解。注册簿是数据件（`data/env_delta_registry.json`），面是校验器——与 V75/V79 的「注册簿 + 面」同构。
- **P3 构弦（判据）**：三条可失败判据（§5C）：`unregistered_guard`（守卫必须归属注册条目）/ `parity_disclosed`（双端计数差必须逐条可解释）/ `digest_drift`（注册簿自摘要 + 探测源漂移即红）。先证红再转绿：未登记时 `unregistered_guard` 必须实测 9 处红（现存量守卫全部未登记），登记后转绿。
- **P4 持衡（诚实）**：README 验收行从「本机实跑口径」升级为**双口径回读**：主套 `本机 1981 / 云端 1976（py3.12）`，两者都是回读值不许写死。绿的定义第一次包含「少跑了多少、为什么」。
- **P1 探微（第一性）**：环境差异不是缺陷，是口径的输入变量；「本地绿=云端绿」在 V78b 之后的正确含义不是「两边跑同一批测试」，而是「两边执行数的差值每一条都有名有姓」。可失败化 = 把差值从人肉解释变成机器对账。

### 与 V79 的边界（不越界）

V79 的 `ledger_sources`（7 键权威源字典）管**账与账的一致**；本批的 `env_delta` 注册簿管**环境与环境之间的差异**。两者不相交：`cross_ledger_consistency` 已登记的 `caliber_note`（如「仓外账在云端读不到，故不比数值」）是本批注册簿条目的素材来源之一，但不改 V79 面的任何判据与语义。

---

## §2 交付物清单（执行端落码，sha16 回填）

| # | 交付物 | 形态 |
|---|---|---|
| 1 | `holoaeon/claims_gate.py` 第 11 面 `env_delta_consistency` | 源码追加（不改前 10 面） |
| 2 | `data/env_delta_registry.json` | 新数据件（schema 见 §5B） |
| 3 | `tests/test_v80_env_delta.py` | 新测试（约 50 例 / 10 组 / 8 金丝雀，执行端按实测定） |
| 4 | `holoaeon/spec.py` + 3 处耦合测试 | DOC `0.9.74 → 0.9.75` |
| 5 | `README.zh-CN.md` / `README.md` | 验收行双口径回读 + 门禁行 + 批次行前插 V80 |
| 6 | `reports/v80_receipt.json` | 回执（§6 模板） |
| 7 | `reports/feed_index.json` | V80 登记 |
| 8 | `SHA256SUMS` | 批次重建（改元文件后） |

---

## §3 冻结维度与红线对账（开工前先跑，收工后复跑）

- 25/47/9 维度锁 `PASS` 0 violation；`diff0_hash` / `tamper` 不变。
- `pyproject.toml` `dependencies = []` 零依赖未破（A12.1）。
- `ci.yml` **字节级不变**：收工后 `sha16 = a5fe41fd60f9c7cc`（LF 口径，照 V79/V78b 复算法）。
- 红线扫描 156 文件 0 违规。
- 前 10 面 claims_gate 语义不变：`python -m holoaeon.claims_gate report` 面序回读 = 11。

---

## §4 六步执行序（不跳步）

1. **证红**：写完第 11 面、注册簿为空时跑 `verify`——`unregistered_guard` 必须红出 ≥9 处（静态守卫普查口径），`parity_disclosed` 必须红（差值无解释），存证据 JSON；
2. **登记**：写 `data/env_delta_registry.json`（先静态条目，再双端实测条目）；
3. **转绿**：本机 `verify` PASS / mismatch 0；
4. **全链**：主套（预期 1981 → 本批新增后 +新例数）/ 契约 184 / selftest 25 / v3 33 / redline / 维度锁 / ci_preflight 12/12 / check_sums（重建后）；
5. **推送**：**先 Gitee 后 GitHub**（sync-from-gitee 以 Gitee 为真源 force 对齐，先推 GitHub 必制造回退竞态——V78b sync_incident 已留痕）；SSH over 443 通道；
6. **云端对账**：三版本 CI success 后，拉 py3.12 job 日志回读 `Ran/skipped`，与注册簿 `parity` 条目**逐条对账**（本批实测锚点：主套 `Ran 1976 / skipped=33`、契约 `184/11`——若执行端复测数字变了，以新实测为准并登记变化原因），写入回执后收口。

---

## §5 规格块

### A · `claims_gate.py` 第 11 面（追加到 FACES，面名固定）

```
FACE_ENV_DELTA = "env_delta_consistency"
```

- 只读三源：`data/env_delta_registry.json`、`tests/**/*.py` + `tests_contract/**/*.py` 的守卫条件（AST 级：`unittest.skipUnless` / `skipIf` 装饰器 + 模块级条件定义的探测因子）、README 双份验收行；
- **不联网、不读 CI 日志**（云端值由执行端回执时人工对账登记，闸只判登记完备与自洽，不冒充已自动核实——离线纪律同 V81 `change_probe.mode=manual_review_only`）；
- 面判据见 §5C；`report` 输出第 11 面计数；`verify` 聚合 11 面。

### B · `data/env_delta_registry.json`（schema）

```json
{
  "schema": "ENV-DELTA-REGISTRY-v1",
  "as_of": "2026-11-14",
  "entries": [
    {
      "id": "D01",
      "dimension": "f_drive_assets",
      "title": "F 盘素材与现场证据（doubaowork 根 / 三处证据文件）",
      "local": {"value": "present", "evidence": "os.path.isdir(F:\\doubaowork)=True 本机实测"},
      "cloud": {"value": "absent", "evidence": "ubuntu runner 无 F 盘；skip 行为实测 33 处（见 parity）"},
      "guards": ["tests/test_v68_prehistory_ledger.py:362", "tests/test_v70_prehistory_criteria.py:320",
                 "tests/test_v71_prehistory_family.py:377,391,398"],
      "measured_at": "2026-11-14",
      "risk_tier": "stable",
      "caliber_note": "守卫装饰器 5 处 + 模块内条件定义（执行端 AST 精确定位后补全清单）"
    },
    {
      "id": "D02",
      "dimension": "ivsa_guest_repo",
      "title": "客仓 integrative-rehab-vsa（F:\\doubaowork\\开源发布_...）",
      "guards": ["tests_contract/test_dual_sync.py:62", "tests_contract/test_plugin_runtime.py:34,42"],
      ...
    },
    {
      "id": "D03", "dimension": "delivery_package", "title": "交付包（PKG）", "guards": ["tests_contract/test_v43.py:49"], ...
    },
    {
      "id": "D04", "dimension": "memory_of_yuan_module",
      "title": "仓外记忆模块未安装（本解释器）",
      "local": {"value": "absent-this-interp", "evidence": "本机 skipped=3 全为此由（-v 实测）"},
      "cloud": {"value": "absent", "evidence": "仓库不含该模块，导入必失败→守卫跳过"},
      ...
    },
    {
      "id": "D05", "dimension": "crlf_caliber", "status": "resolved_by_V78b",
      "title": "CRLF 工作区 vs LF checkout（已治）", ...
    },
    {
      "id": "D06", "dimension": "timezone_utc8", "status": "resolved_by_V81",
      "title": "本机 UTC+8 vs runner UTC（已治：_today_cst）", ...
    },
    {
      "id": "D07", "dimension": "python_matrix",
      "title": "本机 3.13.14 vs CI 3.8/3.10/3.12",
      "local": {"value": "3.13.14"}, "cloud": {"value": "3.8/3.10/3.12"}, ...
    },
    {
      "id": "D08", "dimension": "parity_main_suite",
      "title": "主套双端计数对账",
      "local": {"ran": 1981, "skipped": 3, "executed": 1978},
      "cloud": {"ran": 1976, "skipped": 33, "executed": 1943, "evidence": "CI run 43528852884 py3.12 job log"},
      "gap": {"ran_diff": -5, "executed_diff": -35, "explained_by": ["D01", "D04", "（执行端补：模块内条件定义定位后归属 D01/D04 或新条目）"]},
      ...
    },
    {
      "id": "D09", "dimension": "parity_contract_suite",
      "local": {"ran": 184, "skipped": 0}, "cloud": {"ran": 184, "skipped": 11},
      "gap": {"executed_diff": -11, "explained_by": ["D02", "D03"]}, ...
    }
  ],
  "self_digest": "<canonical digest，同 claims_registry 口径>"
}
```

**要求**：`guards` 清单必须与静态普查逐条对上（9 处装饰器是下界）；`gap.explained_by` 必须覆盖全部差值——**解释不了的差值宁可登记 `KNOWN_VACUUM` 也不许假装解释**（V69 先例）；`resolved_by_*` 条目保留作谱系，不算在差值解释里。

### C · 三条可失败判据 + 八只金丝雀

1. **`unregistered_guard`**：`tests/` + `tests_contract/` 的每个环境守卫（装饰器级 + 模块级条件定义的探测因子：`os.path.isdir` 带 `F:` / `IVSA_ROOT` / `HAVE_SITE` 类标志 / `try: import 仓外模块` 名单）必须命中注册簿至少一条 entry 的 `guards` 或 `explains`；出现未归属守卫即红，报出文件:行号。
2. **`parity_disclosed`**：注册簿必须含 `parity_main_suite` / `parity_contract_suite` 两条，`local`/`cloud` 各有 `ran`/`skipped` 实测值与证据指针；`gap.explained_by` 每条须指向存在的 entry id；README 验收行必须是双口径回读（回读器新增 `readme.zh.env_parity` 类判据：验收行同时含本机数与云端数，数字与注册簿一致——写死即红）。
3. **`digest_drift`**：`self_digest` 规范摘要（同 V75 口径）；改任何 entry 不重算 digest 即红；`guards` 指向的文件行号漂移（行级锚）即红——行锚只判行号在探测因子容差内（±10 行），防插行误伤（V81 `#~text` 子串锚先例可作补充锚）。

**金丝雀（8 只，全部要红）**：
- C1 新造一个 `skipUnless(os.path.isdir(r"F:\\nonexistent"))` 守卫不登记 → `unregistered_guard` 红；
- C2 删 `D01.evidence` 字段 → 登记不完备红；
- C3 `parity_main_suite.gap.explained_by` 指向不存在的 id → 红；
- C4 把 `executed_diff` 从 -35 改成 -30（少解释 5 个）→ `parity_disclosed` 红；
- C5 改注册簿一字节不重算 `self_digest` → `digest_drift` 红；
- C6 守卫行号锚漂移超容差 → 红；
- C7 README 验收行只写本机数删云端数 → `parity_disclosed` 红（双口径必须同屏）；
- C8 `resolved_by_V78b` 条目被挪去解释现行差值 → 红（已治项不充数）。

### D · `tests/test_v80_env_delta.py`

- 10 组约 50 例：结构/schema/守卫归属/对账闭环/digest/README 回读/金丝雀 8 只/先红后绿证据位；
- 全部用自造 tmp 上下文（`cg._ctx(root=..., texts=...)`），不碰真仓文件；
- 与 V75/V79 测试同风格（编号 case，注释写判据）。

### E · README 双份改法（回读式，禁写死）

- zh 验收行：主套 `**1931→1981 OK**` 处加双口径：`本机 **1981** / 云端 py3.12 **1976**（环境差注册簿回读：云端少执行 46 例，逐条见 data/env_delta_registry.json）`；
- en 同理（`local 1981 / cloud 1976`）；
- 门禁行：`env_delta` 第 11 面 PASS；
- 批次行前插 V80（V79 降上一批次）；**面数不写死**（以 `report` 回读为准——V79 已立此例）。

### F · 明确不改的东西（写进回执 `untouched`）

- `ci.yml` 字节不变（不加第 13 步；第 11 面走第 9 道 Claims gate 内的扩容——同 V79 理由：复用已入门禁链的闸是零成本最优解）；
- `ci_preflight.py` STEPS 仍 12 面（A13 契约不动）；
- 前 10 面 claims_gate 判据与语义一字不动；
- V79 的 `ledger_sources` / `ledger_conflicts` / D0–D5 不动（D0 措辞治理归 PL-7 批，本批不碰）；
- 主套现有守卫的跳过行为不删不塞（登记 ≠ 消除差异；治差异是另一批的事）。

---

## §6 回执模板（`reports/v80_receipt.json`）

```json
{
  "batch": "V80",
  "name": "云端环境差异可失败化（ENV_DELTA 注册簿 · claims_gate 第 11 面）",
  "status": "<LOCAL_READY → PUSHED_CI_GREEN>",
  "date": "2026-11-14",
  "head": "<收口头>",
  "doc_version": "0.9.75",
  "face_number_note": "实测 report 回读 = 11（V79 第 10 面 cross_ledger_consistency 之后）",
  "baseline_note": "开工基线 e391157 / 0.9.74 / 10 面 / 334 条 / ci.yml a5fe41fd60f9c7cc 字节不变",
  "patches": ["<逐文件，含行号与增删量>"],
  "verification": {
    "unittest_main": "<本机新数>",
    "unittest_cloud": "<CI py3.12 job 回读 ran/skipped>",
    "contract_local_cloud": "<双口径>",
    "claims_gate": "11/11 PASS mismatch 0",
    "registry_entries": "<D01–D0N 实测条数>",
    "guards_attributed": "<9+模块级条件定义定位数>",
    "ci_yml_sha16_after": "a5fe41fd60f9c7cc（字节不变）"
  },
  "falsifiable": {
    "red_before_register": "<unregistered_guard 红 N 处 + parity 红，证据 JSON>",
    "canaries": "8/8 全红",
    "green_after_register": "PASS / mismatch 0"
  },
  "honest_boundaries": [
    "闸不联网不读 CI 日志：云端值是执行端回执时人工对账登记，闸只判登记完备与自洽",
    "模块内条件定义的定位以 AST 实测为准，注册簿 guards 是下界不是全集",
    "已治项（CRLF/时区）只作谱系，不解释现行差值",
    "治差异（让云端也能跑那些测试）不在本批：登记可失败化先行"
  ],
  "next_batch": "<V82 候选（P1-B 失效判据处置）或碳基另定>",
  "seal": "潮起开门，潮落闭嘴"
}
```

---

## §7 验收表（逐项实跑，不接受「应该没问题」）

| # | 项 | 判据 |
|---|---|---|
| 1 | 先证红 | 未登记时 `unregistered_guard` ≥9 处红 + `parity_disclosed` 红，证据存 `F:\doubaowork\holoaeon_lathe\` |
| 2 | 登记 | 注册簿 D01–D0N 全字段，9 装饰器守卫逐条归属 + 模块级条件定义 AST 定位 |
| 3 | 转绿 | `claims_gate verify` 11 面 PASS / mismatch 0 |
| 4 | 主套/契约 | 本机双绿 + 本批新例计数如实 |
| 5 | ci_preflight | 12/12 PASS `aligned=true`（ci.yml 字节不变） |
| 6 | check_sums | 重建后 `<N> 条 0 不匹配` |
| 7 | 维度锁/红线/selftest/v3 | 全绿（25/25 · 33/33 · 156/0 · 0 violation） |
| 8 | 推送 | **先 Gitee 后 GitHub**，三版本 CI success |
| 9 | 云端对账 | py3.12 job 日志 ran/skipped 与注册簿 parity 逐条对账一致（数字若变以新实测为准并登记原因） |
| 10 | README | 双口径回读同屏，面数不写死 |
| 11 | 回执/记忆 | v80_receipt + 玉安 version_history append + 机床 STATE + 工作日志 |

---

## §8 不做什么（硬边界，越界即判批失败）

- 不做 V82 / B4 九项 / 18 仓远端重推 / 路径 C；
- 不删不改现有守卫的跳过行为（治差异 ≠ 登记差异）；
- 不给 `ci.yml` 加第 13 步；
- 不改前 10 面 claims_gate；
- 不碰 D0 三处措辞（归 PL-7 批）；
- 不联网核实、不读 CI 日志进闸（人工对账登记，闸判自洽）；
- 不把已治项（CRLF/时区）拿来解释现行差值。

---

## §9 放行记录与版本演进

| 项 | 值 |
|---|---|
| 投喂包 | 本文件（V1.0） |
| 策划 | 四人组（P1 探微 / P2 筑基 / P3 构弦 / P4 持衡）· 2026-11-14 |
| 实测锚 | 本机 `1981/3、184/0`；云端 py3.12 `1976/33、184/11`（CI run `43528852884`，job `132241243161` 日志） |
| 静态普查 | 守卫 9 处（F盘 5 + 客仓/包 4）；`Ran` 差 5 指向模块级条件定义待 AST 定位 |
| DOC | `0.9.74 → 0.9.75`（spec + 3 处耦合测试） |
| 执行端 | 豆包（单批单主题，六步执行序） |

---

## §10 边界总声明

1. 本批只把环境差异**登记并可失败化**，不消除差异本身；
2. 云端计数是回执时人工对账的登记值，闸不冒充自动核实（离线纪律同 V81）；
3. 解释不了的差值登记 `KNOWN_VACUUM`，不许假装解释（V69 先例）；
4. 差值数字随批次漂移属正常：注册簿登记的是**当时的实测 + 解释链**，README 回读不写死；
5. 面数、条数、守卫数全部以回读为准（`report` / 注册簿 / AST 普查），投喂包里的数字是 2026-11-14 锚点，执行端复测漂了就以新实测覆盖并留痕。

> 封口密语：潮起开门，潮落闭嘴。
