# AGENT_FEED · V79 · 跨账口径一致性闸（claims_gate 第 9 面）· V1.1【修正版】

> **状态：规格冻结 · 交豆包执行端 · 排在 PL-7 与 V78b 之后**
> 签发：WorkBuddy 策划侧 / 四人组 **V3.1 修正版**回执（2026-11-14 01:57）
> 修正：撤销 01:50 初版「碳基决议不加 workflow scope / V78b 物理阻断」的错误前提。碳基终裁：**必须补 workflow scope，当时只是同步报错才搁置**。
> 形态：**V68/V73 规格档**（策划侧零实现，执行端落码），章节骨架对齐 V75 V2
> 纪律：单批单主题 / 冻结维度不变 / append-only / 处置权分离 / 零虚构零模拟
> 封口：潮起开门，潮落闭嘴

---

## §0 批次头部与基线顺延

| 字段 | 值 |
|---|---|
| 批次 | **V79 · CROSS-LEDGER-CONSISTENCY-GATE** |
| 一句话 | 把「同一事实在七本账里的不同写法」做成 `claims_gate` **第 9 面**可失败判据；**新增 `intent_vs_blocker`，专治把技术阻塞误记成碳基意图** |
| 基线 HEAD | `6950124`（V78a 回执 head 补正） |
| 基线 DOC | `0.9.71` → 目标 `0.9.72`（4 处耦合，见 §5-E） |
| 基线门禁 | 主套 1874 OK / contracts 184 OK / v3_gate 33/33 / 预检 10/10 / claims 八面 PASS / redline 156·0 / 清单 251 |
| 基线五地 | 同头 `6950124` / S5 713=713 SET_EQUAL / 云端 CI 两 run success |
| **前置状态** | **PL-7（补 workflow scope）必办未完成**；`x_oauth_scopes=public_repo` 缺 `workflow`。本批技术上不依赖它，但**不得据此把它当已取消** |
| 玉安 `version_history` | 111 条（本回执签发后） |
| 投喂包 | 本文件；仓根 untracked，不提交、不入五地；落地后加 `_DONE` 改名、**不动字节** |

**§0.1 基线顺延规则（断线恢复）**
执行端开工前必须重跑 `import engineering_machine as em; em.boot()` + `git log -1`。若实时 HEAD ≠ `6950124`：
- **V79 编号固定不变**，不因中间批次改号（PL-7 / V78b 各有独立编号，不占 V79）；
- 基线 HEAD / DOC / 门禁数按实时值顺延，回执 `baseline_note` 写明「顺延自 X」；
- 若并发批次已占用 V79 主题，立即停手回报碳基，**不自行换题**；
- 该情形已发生两次（V74 并发于 V75 包、V76 并发于四人组 V1 裁决），按先例 append-only 勘误，不改写本包原文。

---

## §1 四人组裁决（修正版）

证据：`_规划局_20261112/四人组实跑_下一步决策_V79前置_20261114.json`（**修正版 18,225 B / 15 步 / 0 错**）
回执：`_规划局_20261112/四人组_下一步决策回执_V79前置_20261114.md`（V3.1）

- **术步**：KKT 互补松弛 `true`；激活 `workflow_scope_mandatory`(hard) + `intent_vs_blocker_registrable`(hard) + `cross_ledger_consistency`(hard) + `no_external_action_without_carbon`(hard) + `judge_reachability`(soft)；总惩罚 **366.9**（错误版 276.15，差额 90.75 = 被错误搁置的任务重量）。
- **Klein**：`root=node 1`（PL-7 恢复）/ strength **1.0** / `circuit_breaker=true`。
- **贝叶斯守卫**：`write` / `network` 双 **BLOCK** —— token 写入与远端动作都不自动放行。
- **耗散**：`order 0.2781 < 0.3` → `needs_reorg=true`。
- **法步纪律**：可达性探针 `curvature` 为 `-0.0/0.0/0.0`，`convexity` 在 concave/flat/convex 间跳 —— 玉安第 105 条判定结构性不可达，**本批不得引用 `convexity/governable` 作任何设计依据**。

### 🔴 撤销清单（初版三处硬错，不得再出现在回执或 README）

| 错误结论 | 处置 |
|---|---|
| 「碳基决议先不加工作流权限」 | **撤销** —— 那是同步报错期的绕行措辞 |
| 「V2 补 scope 第一步已被否决」 | **撤销** —— 仍是必办第一步 |
| 「V78b 改 ci.yml 物理阻断，现在不能开工」 | **撤销** —— 阻断来自待补权限，补了就通 |

**四步序**：① PL-7 补 scope（碳基网页动作，必办）→ ② V78b 把 `check_sums`/`v3_gate`/`preflight` 接进 `ci.yml` → ③ **V79（本包）** → ④ V80 ENV_DELTA。

### 关键设计裁决：不新建独立模块，复用已入 CI 的 `claims_gate`

闸的效力来自**它在门禁链里**，不来自名字。新建 `cross_ledger_gate.py` 却不进 `ci.yml` = 摆设闸；新增 `ci.yml` 步骤会触发 A13 双向契约要求同步改 `ci_preflight.STEPS`。
**故 V79 唯一正确落点：把第 9 面挂进 `claims_gate.py`** —— `ci.yml` 第 9 道已在跑 `python -m holoaeon.claims_gate verify`，改模块即自动生效，`ci.yml` **一字不动**。
这条裁决的理由是**「复用已入门禁链的闸是零成本最优解」**，与 workflow scope 是否补齐无关。初版把它绑在「scope 物理阻断」上是错的，已改。

---

## §1.1 PL-7 恢复卡（必办，非本批范围，但不得再被搁置）

> 归属：碳基网页动作 + 执行端第 7 步验证。**不塞进 V79 单批**（单批单主题），但开工前必须在机床 `STATE.pending` 里保持可见。

| 项 | 内容 |
|---|---|
| 事实 | `holoaeon_lathe/gh_token_scope.json`（11-09）：`x_oauth_scopes = "public_repo"`，缺 `workflow` |
| 搁置原因 | 推送含 `.github/workflows/*` 变更被 GitHub 硬拒 → 改走 cron 内容镜像 + `check_s3_content_mirror.py` 对账器。**技术阻塞，不是任务取消** |
| 执行路径 | `NOTE_20261113_HOLOAEON_S3_MIRROR_MODE.md` 第七节**路径 A 七步**（推荐）：<br>1. `https://github.com/settings/tokens` → Regenerate（不是 Delete）<br>2. Expiration 选 `Custom` 填宽裕日期（勿再只给 3 天）<br>3. 勾 **`workflow`** + **`repo`**（或最小档 `workflow`+`public_repo`）<br>4. Generate → 新 token 只显示一次，立刻复制<br>5. 写 `C:\Users\Administrator\.github_token`，**必须无 BOM**（用 `[IO.File]::WriteAllText` + `UTF8Encoding($false)`，别用记事本）<br>6. 自检字节 `40 103,...`；出现 `239,187,191` 即 BOM，重写<br>7. **执行端验证**：推一次含 `.github/workflows/ci.yml` 改动的提交，成功即闸开 |
| 备选 | 路径 B fine-grained token（可原地改权限）；路径 C 改 `keep github workflows` 语义（根治，但本身也撞权限墙，属 PL-7 之后） |
| 客观验收 | 回读 `x_oauth_scopes` 含 `workflow`；含 workflow 变更的 push 成功；云端 `ci.yml` 不再滞后 |
| 边界 | **agent 不代填 token、不代点 GitHub 设置页、不代签**。碳基执行 1–6，执行端只做 7 |
| 同步清理 | 补权限后由执行端清理 D0 三处污染措辞：NOTE 标题/L3、`v77_decision_defer_workflow.py` 的 `kind`/`absorbed`/`why`、机床 `STATE.pending` 第 3 条。策划侧不代改 |

**一句话**：搁置 ≠ 取消。任何把「做不到」写成「决议不做」的登记，V79 第 9 面必须判红（见 §5-C `intent_vs_blocker`）。

---

## §2 交付物清单（执行端落码，sha16 回填）

| # | 路径 | 动作 | 说明 |
|---|---|---|---|
| 1 | `holoaeon/claims_gate.py` | edit | 新增第 9 面 `cross_ledger_consistency`（含 `intent_vs_blocker`）；FACES/verify/report 同步 |
| 2 | `data/claims_registry.json` | edit | 新增 `ledger_sources` + `ledger_conflicts`（**含 D0**）两段；重算 `self_digest` |
| 3 | `tests/test_v79_cross_ledger_gate.py` | add | ≥40 例 / 十组 / 真 `unittest.TestCase` / **8 只金丝雀** |
| 4 | `holoaeon/spec.py` | edit | DOC 0.9.71 → 0.9.72 |
| 5 | `tests/test_v22_eng_skills.py` / `tests/test_v64_hangover_zero.py` / `tests/test_v70_prehistory_criteria.py` | edit | DOC 升号 3 处耦合（与 V76/V78a 同源） |
| 6 | `README.md` / `README.zh-CN.md` | edit | 批次行前插 + 活体门禁行改实测 + 第 9 面登记（**回读式，禁写死**）；**不得出现「碳基决议不加权限」类措辞** |
| 7 | `reports/v79_receipt.json` | add | 17 键回执模板（§6）+ `pl7_status` 字段 |
| 8 | `reports/feed_index.json` | edit | V79 登记 `with_feed`；**撤销 `pending_note` 中「下一批 V78」过期挂账**；保留 PL-7 可见 |
| 9 | `reports/state_beacon.json` | 不入提交 | 活体灯塔，**不手改两枚历史键** |

**sha16 回填纪律**：本包策划侧零实现，一律**不预填 sha16**。执行端落码后逐文件实测 `sha256(file)[:16]` 回填回执 `patches[*].sha16`（V75/V76/V78a 先例）。禁止照抄本包示例值。

---

## §3 冻结维度与红线对账（开工前先跑，收工后复跑）

```
VERSION = 0.9.1（冻结，不动）
LAYERS = L1-L8（不动）   PACK_ORDER = 9（不动）   EXTRA_PACK_ORDER = 19（不动）
零第三方依赖 / 纯标准库 / 确定性可复现 / AST 顶层 import 白名单 = stdlib + holoaeon
```

| 红线 | 本批约束 |
|---|---|
| A1 叙述位不许写死 | 第 9 面自身也受第 8 面 `registry_coverage` 管；新登记位必须进 `coverage` |
| A8 五地同头 | 推 S3 用 PAT 直推（不含 workflow 变更）；**PL-7 是必办前置，本批不依赖它 ≠ 它已取消**；回执须如实记 `pl7_status` |
| append-only | 玉安第 111 条、工作日志 11-14 均追加，不改写历史条目 |
| 处置权分离 | 策划侧不出实现；实现/测试/回执/提交/五地全归执行端 |
| 单批单主题 | 不做 V78b、不做 V80、不做 B4、不做 18 仓、**不在本批代补 scope** |

**`.github/workflows/ci.yml` 字节级不变**：开工前记 `sha256(ci.yml)[:16]`，回执 `ci_yml_unchanged` 回填前后同值。这是本批「复用已入 CI 之闸」的技术凭据，**不是**「scope 未解锁所以不能改」的借口。

---

## §4 六步执行序（不跳步）

1. **开机对齐**：`em.boot()` → 读 `reports/v78_receipt.json` + `ANCHOR_20261113_HOLOAEON_V78A.md` + 仓根 `AGENT_FEED_*.md`；按 §0.1 处理基线顺延；**确认 PL-7 当前状态并写进回执 `pl7_status`，不得默认已完成或已取消**。
2. **证红前置**：先把 **D0–D4** 五个真实冲突喂进第 9 面的空字典，确认 `unregistered_conflict` 与 `intent_vs_blocker` **必红**，再补登记。禁止「先补登记再假装验过证红」。
3. **落码**：按 §5 A–D 实现；`ci.yml` 一字不动。
4. **全链验证**：§7 验收表逐项实跑，**8 只金丝雀全红 + 基准绿**。
5. **回执与账面**：V79 回执 17 键 + `pl7_status` + sha16 回填 + `feed_index` 改 + README 双份 + DOC 升号 4 处；`state_beacon` 只刷运行期。
6. **单批单提交 + 五地同步 + 记忆回填**：一笔主体提交 + 一笔 head 补正；PAT 直推 S3；玉安 append 第 112 条 `closed_execution_side`；本包加 `_DONE` 改名不动字节。

---

## §5 规格块

### A · `claims_gate.py` 第 9 面

```python
# 追加到既有 FACES；面名固定，不改前八面语义
FACE_CROSS_LEDGER = "cross_ledger_consistency"

AUTHORITATIVE_SOURCES = {
    "head":            "git_rev_parse_HEAD",
    "doc_version":     "holoaeon/spec.py:DOC_VERSION",
    "batch_stage":     "memory_of_yuan.version_history[-1].stage",
    "five_site_head":  "git_ls_remote_origin_main",
    "main_suite":      "unittest_discover_measured",
    "redline":         "redline_scan_measured",
    "carbon_intent":   "carbon_utterance_terminal",   # 碳基口述终裁为最高权威
}
# 明确不算证据：本地 remote-tracking 引用 / 运行期快照 / 历史 timeboxed 副本
NON_EVIDENCE = ("git_remote_tracking_ref", "runtime_snapshot", "timeboxed_historical")

# 意图误记特征词：命中即要求显式登记 intent_vs_blocker，否则红
BLOCKER_AS_INTENT_MARKERS = ("决议不", "选择不", "不干", "永不", "以后条件允许再做", "暂缓即取消")

def cross_ledger_consistency(reg: dict) -> dict:
    """跨账冲突：未登记即红；登记后事实漂移也红；陈旧指针即红；
    技术阻塞被写成碳基意图即红（intent_vs_blocker）。"""
    ...
    # 返回 {"face": FACE_CROSS_LEDGER, "ok": bool,
    #        "unregistered": [...], "drifted": [...], "stale_pointers": [...],
    #        "intent_vs_blocker": [...], "registered_boundaries": [...]}
```

`verify()` 输出必须新增 `[PASS/FAIL] cross_ledger_consistency` 行；`report()` 输出 `ledger_sources` 计数与 `ledger_conflicts` 分类计数。**不联网**——`git_ls_remote` 由执行端提交后只读取一次写入回执，闸自身只读本地已登记值并判超期/漂移。
**权威顺序硬编码进判据**：`carbon_intent` > 任何派生账本记录；记录与碳基口述冲突时，**判记录红，不判碳基红**。

### B · `claims_registry.json` 新增两段（Schema）

```json
{
  "schema": "CLAIMS-GATE-v1",
  "ledger_sources": {
    "head":            {"authority": "git_rev_parse_HEAD", "non_evidence": ["git_remote_tracking_ref"]},
    "doc_version":     {"authority": "holoaeon/spec.py", "non_evidence": ["runtime_snapshot"]},
    "batch_stage":     {"authority": "memory_of_yuan.version_history", "caliber_note": "receipt.status=LOCAL_READY 与 stage=closed_execution_side 是口径差，不是冲突"},
    "five_site_head":  {"authority": "git_ls_remote_origin_main", "non_evidence": ["git_remote_tracking_ref"]},
    "main_suite":      {"authority": "measured", "non_evidence": ["runtime_snapshot", "timeboxed_historical"]},
    "carbon_intent":   {"authority": "carbon_utterance_terminal", "precedence": "above_all_derived_ledgers"}
  },
  "ledger_conflicts": [
    {"id": "D0", "kind": "intent_vs_blocker",
     "where": "NOTE_20261113_HOLOAEON_S3_MIRROR_MODE.md L1/L3 + v77_decision_defer_workflow.py L2/L48/L50/L51 + engineering_machine.STATE.pending",
     "was": "碳基决议：先不加工作流权限，等以后条件允许再做",
     "truth": "碳基 11-14 01:57 终裁：必须加 workflow scope，当时同步报错才搁置，任务从未取消",
     "root_cause": "技术阻塞（推送含 workflow 变更被硬拒 → 改走 cron 内容镜像）被误记成碳基意图",
     "disposition": "登记为 blocker_not_intent；补权限后由执行端清理三处污染措辞，本批不代改"},
    {"id": "D1", "kind": "stale_pointer", "where": "reports/feed_index.json#pending_note",
     "was": "下一批 V78 = CI 门禁补齐", "truth": "V78/V78a 已落地", "disposition": "撤销并改为回读式"},
    {"id": "D2", "kind": "caliber_difference", "where": "v78_receipt.status vs engineering_machine.STATE",
     "note": "LOCAL_READY 特指云端 CI 未挂接本地预检闸，非批次未收口", "disposition": "登记为合法口径"},
    {"id": "D3", "kind": "non_evidence", "where": "origin/main remote-tracking",
     "note": "本地缓存停 9423ff7，真实远端 6950124；缓存不得当 S3 落后证据", "disposition": "登记为 NON_EVIDENCE"},
    {"id": "D4", "kind": "runtime_snapshot", "where": "state_beacon.unittest_main_1703 / redline_153_zero",
     "note": "V76 已声明运行期快照不随批次手改", "disposition": "登记为合法历史键，不删不手改"},
    {"id": "D5", "kind": "known_boundary", "where": "ci.yml 十步 vs ci_preflight 本地回放",
     "note": "local green ≠ cloud green；V78a honest_boundary 已披露", "disposition": "登记为能力边界，不判红、不伪装已解决"}
  ]
}
```

`self_digest` 必须按既有算法**剔自身后重算**，写进 patches 与回执。

### C · 三条可失败判据 + 八只金丝雀

| 判据 | 触发红的条件 |
|---|---|
| `unregistered_conflict` | 两本及以上账对同一事实给出不同值，且 `ledger_conflicts` 未登记该组合 |
| `stale_pointer` | 账面字段（`pending_note` / `next_batch`）指向**已落地**批次 |
| **`intent_vs_blocker`** | 记录把「做不到 / 暂缓 / 同步报错」写成「碳基决议不做 / 永不 / 不干」，且未登记为 `blocker_not_intent`；或登记与碳基口述终裁相悖 |
| 附带 `drift_after_register` | 已登记为 caliber_difference / runtime_snapshot 的条目，事实值变化但登记未更新 |

| 金丝雀 | 变异 | 期望 |
|---|---|---|
| **C0** | 把 `workflow_scope_deferred` 写成「碳基决议不补」且删 D0 登记 | **`intent_vs_blocker` 红**（最高优先） |
| C1 | 制造一处未登记的跨账冲突 | 第 9 面红，其余八面不受影响 |
| C2 | 删掉 D2 的口径登记但两值仍不同 | 红 |
| C3 | 把 `pending_note` 改成指向已落地的 V79 | `stale_pointer` 红 |
| C4 | 把 `git_remote_tracking_ref` 冒充 `five_site_head` 证据 | 红 |
| C5 | D4 历史键值变了但登记没更新 | `drift_after_register` 红 |
| C6 | 改 `self_digest` 不重算 | `determinism_self_digest` 红（沿用既有面） |
| C7 | 把 D5 `known_boundary` 改成 `resolved` 伪装成已解决 | 红 |

**验收：8/8 红 + 基准绿**（基准 = 当前仓库真实状态，D0–D5 登记补齐后 `verify` 九面全绿）。

### D · `tests/test_v79_cross_ledger_gate.py`

≥40 例 / 十组真 `unittest.TestCase`：① 权威源字典结构（含 `carbon_intent` 优先级）② `NON_EVIDENCE` 白名单 ③ `unregistered_conflict` 正向 ④ 反向 ⑤ `stale_pointer` ⑥ `drift_after_register` ⑦ **`intent_vs_blocker` 特征词与优先级** ⑧ 口径差合法登记不误红 ⑨ 八只金丝雀逐只 `assertFalse` ⑩ `self_digest` 自洽 + AST 零第三方依赖扫描。
**测试内不得写死真实 HEAD / DOC 数值**，用自造 tmp 上下文（沿用 `test_v75_claims_gate.py` L42/L53/L154/L156 先例）。

### E · README 双份改法（回读式，禁写死）

- 批次行前插「V79 跨账口径一致性闸（`claims_gate` 第 9 面）」，旧 V78a 降为上一批次；面数以 `python -m holoaeon.claims_gate report` 回读为准。
- 活体门禁行改实测（主套 / redline / 清单条数），并在 `claims_registry.coverage` 登记窗口，确保第 8 面不误红。
- **禁止**把「九面」「33/33」「1874」写死成永久常量；**禁止**出现「碳基决议不加 workflow scope」类措辞。
- `README.zh-CN.md:158` 已修为回读式，**本批不得回退**。

### F · 明确不改的东西（写进回执 `untouched`）

```
.github/workflows/ci.yml          —— 字节不变（sha16 前后留痕）
scripts/ci_preflight.py / STEPS    —— 不动，A13 双向契约保持 aligned=true
scripts/v3_gate.py                —— 不新增第 34 面，保持 33/33
forge_bureau.py / dual_caliber.py —— 主路一字不动
concept_anatomy.py R-04 token     —— 仍冻结 0.9.33（V23 快照）
VERSION / L1-L8 / PACK_ORDER 9 / EXTRA 19 —— 全不动
NOTE / v77_decision_defer_workflow.py / 机床 STATE —— D0 污染措辞由 PL-7 批清，本批只在注册簿登记，不代改
```

---

## §6 回执模板（`reports/v79_receipt.json`，17 键 + `pl7_status`）

```json
{
  "batch": "V79-CROSS-LEDGER-CONSISTENCY-GATE",
  "status": "closed_execution_side",
  "date": "2026-11-14",
  "head": "<提交后真实 sha，补正提交写回>",
  "head_full": "<40 位>",
  "prev_head": "6950124",
  "doc_version": "0.9.72",
  "baseline_note": "顺延自 6950124 / DOC 0.9.71（若并发则按 §0.1 说明）",
  "pl7_status": "PENDING_CARBON_WEB_ACTION 或 DONE_WITH_SCOPE_READBACK",
  "patches": [{"path": "...", "action": "add|edit", "sha16": "<实测>", "bytes": 0}],
  "ci_yml_unchanged": {"before_sha16": "...", "after_sha16": "..."},
  "verification": {"claims_gate_faces": 9, "canary": "8/8 red + 基准绿",
                   "intent_vs_blocker_red_before_register": true,
                   "unittest_main": 0, "contract_suite": 0, "v3_gate": "33/33",
                   "ci_preflight": "10/10 / A13 aligned=true", "redline": "0 违规", "check_sums": "ok / mismatches=[]"},
  "ledger_conflicts_registered": ["D0","D1","D2","D3","D4","D5"],
  "stale_pointers_cleared": ["feed_index#pending_note"],
  "five_site": "<逐地以仓外 five_site_confirm_V79_20261114.json 为准，仓内不写最终 head>",
  "honest_boundaries": ["第9面只读已登记本地值，不联网核实","local green 仍不等于 cloud green","state_beacon 两枚历史键按 D4 合法登记，不删不手改","PL-7 必办未完成，本批不依赖它不等于它已取消"],
  "untouched": "<见 §5-F>",
  "next_batch": "V80 = 云端环境差异可失败化（ENV_DELTA 注册簿），须新投喂包才开工",
  "seal": "潮起开门，潮落闭嘴"
}
```

---

## §7 验收表（逐项实跑，不接受「应该没问题」）

| # | 判据 | 门槛 |
|---|---|---|
| 1 | `python -m holoaeon.claims_gate verify` | **九面全绿 / mismatch=0** |
| 2 | 八只金丝雀 | **8/8 红 + 基准绿**，C0 必须红 |
| 3 | 证红前置留痕 | D0–D4 空字典态 `unregistered_conflict` + `intent_vs_blocker` 红，有证据文件 |
| 4 | `unittest discover -s tests` | ≥ 1874 + 本批新增，0 fail |
| 5 | `tests_contract` | 184 OK（不回归） |
| 6 | `python -m holoaeon.ci_preflight` | 10/10 PASS / `A13 aligned=true` / `missing=[] unused=[]` |
| 7 | `v3_gate` | 33/33（**不加面**） |
| 8 | redline / check_sums | 0 违规 / mismatches=[] / 清单条数实测 |
| 9 | `sha256(ci.yml)[:16]` | **前后同值** |
| 10 | 维度锁 | 12 维度 0 violation；VERSION/PACK_ORDER/EXTRA/L1-L8 全未动 |
| 11 | DOC 升号 | 0.9.72，4 处耦合同源，`test_v75` tmp 值不动 |
| 12 | 五地 | 同头；S3 走 PAT 直推不含 workflow 变更；`pl7_status` 如实登记 |
| 13 | 账面 | `feed_index` V79=`with_feed`；过期 `pending_note` 已撤销；PL-7 保持可见；玉安 append 第 112 条 |
| 14 | 措辞 | README / 回执中**不得**再出现「碳基决议不加权限」类错误结论 |

---

## §8 不做什么（硬边界，越界即判批失败）

- ❌ **不把 PL-7 当已取消**：补 workflow scope 是必办任务，只是本批不依赖它。初版这个判断已作废。
- ❌ 不代填 token、不代点 GitHub 设置页、不代签碳基网页动作。
- ❌ 不改 `ci.yml`、不新增 `ci_preflight.STEPS`、不加 `v3_gate` 第 34 面。
- ❌ 不新建独立 `cross_ledger_gate.py`（会变成不入门禁链的摆设闸）。
- ❌ 不删 `state_beacon` 两枚历史键，不把 D5 能力边界伪装成已解决。
- ❌ 不做 V78b / V80 / B4 九项点单 / 18 仓远端重推 / 路径 C；全部按四步序排队或停在碳基点单。
- ❌ 不把 `origin/main` 本地缓存当远端证据，不据此宣称 S3 落后；S3 同头也不等于 scope 已解锁。
- ❌ 不引用四人组 `convexity/governable` 作设计依据（玉安第 105 条）。
- ❌ 策划侧不写实现、不提交、不推送；不改写玉安历史条目与本包原文。

---

## §9 放行记录与版本演进

| 时间 | 事件 |
|---|---|
| 11-13 17:03 | 四人组 V2 裁决「先 S3 补推 / V77 / V78」 |
| 11-13 17:25 → 23:03 | 执行端落地 V77 / CI 修复批 / V78a；S3 同头 `6950124` |
| 11-13（技术绕行） | 推送含 workflow 变更被硬拒 → 改走 cron 内容镜像；**记录措辞误写成「碳基决议不补权限」= D0 污染源** |
| 11-14 01:50 | 四人组 V3 初版：读了被污染的账，误判「碳基决议翻转」，把 V79 定为唯一可开工项 |
| **11-14 01:57** | **碳基终裁修正**：必须加 workflow scope，当时同步报错才搁置，任务从未取消 |
| 01:57 | 四人组 V3.1 修正版重跑（15 步零错误 / 惩罚 366.9 / Klein 熔断 true）→ PL-7 恢复第一步；玉安第 111 条 |
| 本包签发 | **V1.1 修正版**规格冻结，交豆包执行端；策划侧零实现 |

---

## §10 边界总声明

本包是**策划侧规格冻结稿**，不含可执行实现、不含预填 sha16、不含实测门禁数承诺。数字基线取自 11-14 01:50 实时对齐，执行端须按 §0.1 自行复核顺延。
真实性优先于好看：证红前置必须先红、金丝雀必须全红、本地绿不等于云端绿、能力边界不得化妆成已解决、**搁置不等于取消**。
**碳基口述终裁高于一切派生账本。仿真≠证明，碳基终裁。**

> 封口密语：潮起开门，潮落闭嘴。
