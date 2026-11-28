# AGENT_FEED · V81 · 规定契约语义一致性 + 通用新鲜度契约（claims_gate 第 10 面）

> **状态：规格冻结 · 交豆包执行端**
> 签发：WorkBuddy 策划侧 / 四人组千问第九轮补丁升级策划 V1（2026-11-14 02:06）
> 触发：碳基点名「相关规定版本滞后」→ 实测**属实且为千问 R9 漏检** → 先策划论证、后扬弃、第一性原理、借鉴不照搬
> 形态：**V68/V73 规格档**（策划侧零实现，执行端落码），章节骨架对齐 V75 V2 / V79 V1.1
> 纪律：单批单主题 / 冻结维度不变 / append-only / 处置权分离 / 零虚构零模拟 / 零联网
> 封口：潮起开门，潮落闭嘴

---

## §0 批次头部与基线顺延

| 字段 | 值 |
|---|---|
| 批次 | **V81 · REGULATION-SEMANTIC-FRESHNESS** |
| 一句话 | 把「登记版本 ≠ 运行时默认版本 / 中英叙述位不同源 / 无版本谱系」做成 `claims_gate` **第 10 面**可失败判据，并把同一套新鲜度契约推广到内部实测基线 |
| 基线 HEAD | `6950124`（V78a 回执 head 补正） |
| 基线 DOC | `0.9.71` → **目标不写死**：由执行端按实时 `holoaeon/spec.py` 顺延 +1，4 处耦合同源（见 §5-E） |
| 基线门禁 | 主套 1874 OK / contracts 184 OK / v3_gate 33/33 / 预检 10/10 / claims **八面** PASS / redline 156·0 / 清单 251 |
| 基线五地 | 同头 `6950124` / S5 713=713 SET_EQUAL |
| 前置状态 | **PL-7（补 workflow scope）必办未完成**；本批技术上**不依赖**它，但不得据此视为已取消（碳基 01:57 终裁） |
| 玉安 `version_history` | 112 条（本包签发后） |
| 投喂包 | 本文件；仓根 untracked，不提交、不入五地；落地后加 `_DONE` 改名、**不动字节** |

**§0.1 基线顺延规则（断线恢复，本工程已发生三次并发）**
开工前必须 `import engineering_machine as em; em.boot()` + `git log -1`。若实时 HEAD ≠ `6950124`：
- **V81 编号固定不变**（PL-7 / V78b / V79 / V80 各有独立编号，不占 V81）；
- 基线 HEAD / DOC / 门禁数 / claims 面数一律按实时值顺延，回执 `baseline_note` 写明「顺延自 X」；
- **DOC 禁止写死**：从 `spec.py` 实时读，升号 4 处耦合按实时文件为准；
- 若 V79 已落地（第 9 面存在），本批**顺延为第 11 面**，面数以 `python -m holoaeon.claims_gate report` 回读为准，README 禁写死面数；
- 若并发批次已占用本主题，停手回报碳基，不自行换题；按 V63 `receipt_errata` 先例 append-only 勘误，不改写本包原文。

---

## §1 四人组裁决（为什么是这一批）

证据：`_规划局_20261112/四人组实跑_千问第九轮补丁_20261114.json`（16,985 B / 15 步 / 0 错）
核验：`_规划局_20261112/千问第九轮_缺陷与规定针核验_V78a实测_20261114.json`
策划：`_规划局_20261112/四人组_千问第九轮补丁升级策划_V1_20261114.md`

- **术**：KKT 互补松弛 `true`；激活 `carbon_intent_terminal`(hard) + `a1_recomputable_all_platforms`(hard) + `no_workflow_scope_dependency`(hard) + `judge_reachability`(soft)；总惩罚 **276.15**。
- **贝叶斯守卫**：`network` / `write` 双 **BLOCK** → 方案必须离线、必须由执行端落码。
- **Klein**：`root=node 1`（V81 规格包）/ strength 1.0 / `circuit_breaker=true`（根因由路径编码决定，**不构成独立证据**）。
- **张量** `order 0.4849 / emergence=true`；**耗散** `order 0.2781 → needs_reorg=true`。
- **法步纪律**：3 组探针 `curvature=-0.0/0.0/0.0` → 玉安第 105 条判定结构性不可达，**本批不得引用 `convexity/governable`**。

### 1.1 实测结论（不得改写，回执须复述）

| 项 | 实测 |
|---|---|
| 6 条 pin 元数据 | 全 `verified_at=2026-11-13` / `max_age_days=180` / `status=current` / `source_pointer` 齐全 → **时效未超期** |
| `claims_gate verify` | **PASS / mismatch 0 / 八面全绿** → 闸看不见下面四条 |
| **R1** | `README.md:364` 仍写「MCP (Model Context Protocol, **2024-11-05**)」单版本；`README.zh-CN.md:500` 已写双版本（2026-07-28 第 5 版 current / 2024-11-05 legacy） |
| **R2** | `mcp_adapter.py:40` `PROTOCOL_VERSION="2024-11-05"`，L140 `initialize` 返回旧版；MCP 针登记 `version=2026-07-28` 却只把 `source_pointer` 指向 `SUPPORTED_PROTOCOL_VERSIONS`（支持列表），**默认响应常量未登记** |
| **R3** | `check_regulation_pins` 只判必填 / `status` / `source_pointer` / `_age_days`；`readback_consistent` 只覆盖 `doc_claims`，不覆盖 pins |
| **R4** | 6 条 pin 全无 `supersedes` / `superseded_by` / `version_chain` |
| 千问 R9 | 把 `regulation_pins` 列为「⭐ 本轮第二大亮点」(§8.4) 与「八轮首见」(§20)，**未列缺陷** → 用户点名比 R9 准 |

**一句话定性**：装的是「180 天复核提醒器」，被当成「规定版本不滞后的探测器」。项目 docstring 自己写明「`verified_at` 是人写快照，本模块**不联网**核实规定现行有效，只判超期」——能力边界诚实，问题在**登记与实际脱钩不可失败**。

### 1.2 关键设计裁决：不新建模块，复用已入 CI 的 `claims_gate`

`ci.yml` 第 9 道已在跑 `python -m holoaeon.claims_gate verify`。**改模块即自动生效，`ci.yml` 一字不动**，零 workflow scope 依赖、零新模块、零新依赖。
离线项目不可能自动核实外部规定（`redline` 禁 socket、`bayesian_guard(network)=BLOCK`），正确解不是联网，是**双向指针 + 版本谱系 + 引用点漂移检测**。

**借鉴不照搬（四条硬改写，不得退回千问原建议）**

| 千问原型 | 本包改写 | 理由 |
|---|---|---|
| P2-B「照抄 `regulation_pins` 的 `_age_days`」 | 统一 `freshness_contract` 一套 schema 覆盖外部针 + 内部基线 | 照抄会复制「只判 age 不判语义」的缺陷 |
| 单 `source_pointer` | `source_pointer` + `runtime_pointer` + `claim_sites` 三类 | 三类指针回答三个不同问题，混成一个就是 R2 根因 |
| 固定 `max_age_days=180` | `risk_tier` 分级 90/180/365 + `source_sha16` 漂移即失效 | 规定变更频率差一个数量级 |
| P0-1「`computed.sums_entries` 期望值改 245」 | 一切计数回读式，禁写死 | 与 V75「消灭静态副本」范式相悖 |

---

## §2 交付物清单（执行端落码，sha16 回填）

| # | 路径 | 动作 | 说明 |
|---|---|---|---|
| 1 | `holoaeon/claims_gate.py` | edit | 新增第 10 面 `regulation_semantic_consistency`（含三条判据）；FACES / verify / report 同步；面数回读不写死 |
| 2 | `data/claims_registry.json` | edit | 6 条 pin 扩 6 字段；新增 `internal_baselines` 段（4 个 `benchmarks/results-*.json`）；重算 `self_digest` |
| 3 | `tests/test_v81_regulation_semantic.py` | add | ≥40 例 / 十组 / 真 `unittest.TestCase` / **8 只金丝雀** |
| 4 | `holoaeon/spec.py` | edit | DOC 按实时顺延 +1 |
| 5 | `tests/test_v22_eng_skills.py` / `tests/test_v64_hangover_zero.py` / `tests/test_v70_prehistory_criteria.py` | edit | DOC 升号 3 处耦合（与 V76/V78a 同源） |
| 6 | `README.md` / `README.zh-CN.md` | edit | **英文 L364 修为双版本回读式**；两份批次行前插；活体门禁行改实测；禁写死「十面」/ 计数 |
| 7 | `reports/v81_receipt.json` | add | 18 键回执模板（§6） |
| 8 | `reports/feed_index.json` | edit | V81 登记 `with_feed`；**保留 PL-7 可见** |
| 9 | `reports/state_beacon.json` | 不入提交 | 活体灯塔，只刷运行期 |

**sha16 回填纪律**：本包策划侧零实现，**不预填 sha16**。执行端落码后逐文件实测 `sha256(file)[:16]` 回填（V75/V76/V78a 先例）。禁止照抄本包示例值。

---

## §3 冻结维度与红线对账

```
VERSION = 0.9.1（冻结，不动）
LAYERS = L1-L8（不动）   PACK_ORDER = 9（不动）   EXTRA_PACK_ORDER = 19（不动）
零第三方依赖 / 纯标准库 / 确定性可复现 / AST 顶层 import 白名单 = stdlib + holoaeon
十二维评分体系与权重：不触碰、不追分、不新增维度
```

| 红线 | 本批约束 |
|---|---|
| A1 每个数字可复算 | 一切计数/面数回读式；`claims_gate verify` 九→十面全绿 |
| A4 诚实边界 | `change_probe` **只登记检索指针、不联网、不声称已核实**；`verified_at` 仍标人写快照 |
| A5 零出站 | 本批零 socket、零 subprocess 抓网、零 WebFetch |
| A6 取舍留痕 | append-only；玉安、日志只追加不改写 |
| A8 五地同头 | S3 走 PAT 直推不含 workflow 变更；`pl7_status` 如实登记，**不因本批不依赖而标取消** |
| 单批单主题 | 不做 P0-A/B/C、不做 P1-B、不做 V79/V80、不做 B4/18 仓 |

**`.github/workflows/ci.yml` 字节级不变**：开工前记 `sha256(ci.yml)[:16]`，回执 `ci_yml_unchanged` 前后同值。这是「复用已入门禁链之闸」的技术凭据。

---

## §4 六步执行序（不跳步）

1. **开机对齐**：`em.boot()` → 读 `reports/v78_receipt.json` + `AGENT_FEED_V79_CROSS_LEDGER_GATE_20261114.md` + 仓根 `AGENT_FEED_*.md`；按 §0.1 顺延；**确认 V79 是否已落地**（决定第 10 面还是第 11 面）；`pl7_status` 如实写进回执。
2. **🔴 证红前置（不许跳）**：把真实 R1（`README.md:364` 单版本）与 R2（`PROTOCOL_VERSION` 未登记 `runtime_pointer`）喂进**未扩字段**的注册簿，确认第 10 面 `claim_site_consistent` 与 `runtime_version_registered` **必红**并留证据文件；然后再补登记转绿。禁止「先补登记再假装验过证红」。
3. **落码**：按 §5 A–D 实现；`ci.yml` 一字不动。
4. **全链验证**：§7 验收表逐项实跑，**8 只金丝雀全红 + 基准绿**。
5. **回执与账面**：V81 回执 18 键 + sha16 + `feed_index` + README 双份 + DOC 升号 4 处；`state_beacon` 只刷运行期。
6. **单批单提交 + 五地 + 记忆回填**：一笔主体提交 + 一笔 head 补正；PAT 直推 S3；玉安 append 第 113 条 `closed_execution_side`；本包加 `_DONE` 改名不动字节。

---

## §5 规格块

### A · `claims_gate.py` 第 10 面

```python
FACE_REGULATION_SEMANTIC = "regulation_semantic_consistency"

# risk_tier → 允许的最大复核间隔（天）；不在表内即红
RISK_TIER_MAX_AGE = {"fast": 90, "annual": 180, "stable": 365}

# 每条 pin 新增必填字段（缺一即红）
PIN_SEMANTIC_FIELDS = (
    "claim_sites",        # 引用该规定的叙述位数组
    "runtime_pointer",    # 运行时真正生效的常量（可与 source_pointer 不同）
    "version_chain",      # 版本谱系
    "risk_tier",          # fast / annual / stable
    "source_sha16",       # source_pointer 指向文件的 sha256[:16]
    "change_probe",       # 离线复核检索指针（只登记，不执行）
)

def regulation_semantic_consistency(reg: dict) -> dict:
    """三条判据：
    1 claim_site_consistent   —— 各 claim_sites 出现的版本字符串必须 ⊆ {登记 version ∪ version_chain 已登记版本}
    2 runtime_version_registered —— runtime_pointer 必须登记且 role ∈ {current, legacy}；
                                   legacy 值必须落在 SUPPORTED 列表内且与 version_chain 自洽
    3 freshness_contract      —— risk_tier 与 max_age_days 匹配；source_sha16 漂移且 verified_at 未更新即红；
                                 internal_baselines 须有 measured_at 且未超期
    """
    ...
    # 返回 {"face": FACE_REGULATION_SEMANTIC, "ok": bool,
    #        "claim_site_drift": [...], "runtime_unregistered": [...],
    #        "freshness_violations": [...], "internal_stale": [...]}
```

`verify()` 输出新增 `[PASS/FAIL] regulation_semantic_consistency` 行；`report()` 输出 `pins_with_contract` / `internal_baselines` / `risk_tier_dist` 计数。
**面数以 `report` 回读为准**，代码与 README 均不得写死「十面」。
**不联网**：`change_probe` 只保存 `probe_url` / `probe_doc_no` / `probe_query` 字符串，模块不发起任何请求（AST 顶层 import 白名单已保证）。

### B · `claims_registry.json` 扩展（以 MCP 针为例，其余 5 条同构）

```json
{
  "id": "MCP",
  "doc_no": "SEP-2575 / SEP-2567",
  "version": "2026-07-28（第 5 版）",
  "status": "current",
  "verified_at": "2026-11-13",
  "max_age_days": 90,
  "risk_tier": "fast",
  "source_pointer": "holoaeon/mcp_adapter.py#SUPPORTED_PROTOCOL_VERSIONS",
  "source_sha16": "<实测 sha256(mcp_adapter.py)[:16]>",
  "runtime_pointer": "holoaeon/mcp_adapter.py#PROTOCOL_VERSION",
  "runtime_role": "legacy",
  "runtime_value": "2024-11-05",
  "claim_sites": [
    "README.md#L364", "README.zh-CN.md#L500",
    "holoaeon/mcp_adapter.py#L40-L42", "reports/v75_receipt.json#regulation_pins"
  ],
  "version_chain": [
    {"version": "2024-11-05", "role": "legacy", "superseded_by": "2026-07-28", "effective_from": "2024-11-05"},
    {"version": "2026-07-28", "role": "current", "supersedes": "2024-11-05", "effective_from": "2026-07-28"}
  ],
  "change_probe": {
    "probe_url": "https://modelcontextprotocol.io/specification/versioning",
    "probe_doc_no": "SEP-2575 / SEP-2567",
    "probe_query": "MCP protocol version latest revision",
    "mode": "manual_review_only",
    "note": "只登记检索指针，不联网、不声称已核实"
  }
}
```

**新增 `internal_baselines` 段**（通用 `freshness_contract` 的第二类使用者）：

```json
"internal_baselines": [
  {"id": "semvec-0.9.1", "path": "benchmarks/results-semvec-0.9.1.json",
   "measured_at": "2026-11-04", "max_age_days": 90, "risk_tier": "fast",
   "source_sha16": "<实测>", "stale_if_core_py_count_changes": true},
  {"id": "semvec-kfold-0.9.2", "path": "benchmarks/results-semvec-kfold-0.9.2.json",
   "measured_at": "2026-11-01", "max_age_days": 90, "risk_tier": "fast",
   "source_sha16": "<实测>", "stale_if_core_py_count_changes": true},
  {"id": "semvec-kfold-0.9.3", "path": "benchmarks/results-semvec-kfold-0.9.3.json",
   "measured_at": "2026-11-01", "max_age_days": 90, "risk_tier": "fast",
   "source_sha16": "<实测>", "stale_if_core_py_count_changes": true},
  {"id": "results-0.9.1", "path": "benchmarks/results-0.9.1.json",
   "measured_at": "<从文件 generated_at 读>", "max_age_days": 90, "risk_tier": "fast",
   "source_sha16": "<实测>", "stale_if_core_py_count_changes": true}
]
```

> ⚠️ 登记后这 4 条**必然判超期**（11-01/11-04 距 11-14 已 10–13 天，若 >90 天则未超；`stale_if_core_py_count_changes` 会因核心包 .py 数变化判红）。**不许为了转绿而伪造 `measured_at` 或删除该触发判据**——如实登记为 `STALE_BASELINE_REGISTERED`，与 V69 `KNOWN_VACUUM` 同手法；重测属另一批次。
> `self_digest` 按既有算法剔自身后重算，写进 patches 与回执。

### C · 三条判据 + 八只金丝雀

| 判据 | 触发红 |
|---|---|
| `claim_site_consistent` | `claim_sites` 任一位置出现未登记于 `version` / `version_chain` 的版本字符串；或该叙述位消失 |
| `runtime_version_registered` | `runtime_pointer` 缺失 / `runtime_role` 非 `current|legacy` / legacy 值不在支持列表 / 与 `version_chain` 矛盾 |
| `freshness_contract` | `risk_tier` 与 `max_age_days` 不匹配 `RISK_TIER_MAX_AGE`；`source_sha16` 漂移而 `verified_at` 未更新；内部基线缺 `measured_at` 或超期或核心包 .py 数变化 |

| 金丝雀 | 变异 | 期望 |
|---|---|---|
| **C1** | `README.md:364` 保留单版本 `2024-11-05` 且 `version_chain` 未登记该值 | `claim_site_consistent` 红（**真实 R1 证红**） |
| **C2** | 删 `runtime_pointer` / 不标 `runtime_role=legacy` | `runtime_version_registered` 红（**真实 R2 证红**） |
| C3 | 删 `version_chain` | 红 |
| C4 | `risk_tier=fast` 却 `max_age_days=365` | `freshness_contract` 红 |
| C5 | 改 `mcp_adapter.py` 一个字节但不更新 `source_sha16` / `verified_at` | 红 |
| C6 | 内部基线删 `measured_at` 或把 11-01 伪造成今日 | 红 |
| C7 | `change_probe.mode` 改成 `auto_verified`（声称已联网核实） | 红 |
| C8 | 改 `self_digest` 不重算 | `determinism_self_digest` 红（沿用既有面） |

**验收：8/8 红 + 基准绿**（基准 = 契约补全、R1/R2 修复、内部基线如实登记 STALE 后的真实仓库状态）。

### D · `tests/test_v81_regulation_semantic.py`

≥40 例 / 十组真 `unittest.TestCase`：① `PIN_SEMANTIC_FIELDS` 完整性 ② `RISK_TIER_MAX_AGE` 映射 ③ `claim_site_consistent` 正向/反向 ④ `runtime_version_registered` 四分支 ⑤ `freshness_contract` 时效 ⑥ `source_sha16` 漂移 ⑦ 内部基线 STALE 合法登记不误报为缺陷 ⑧ `change_probe` 零联网（AST 扫描无 socket/urllib/requests import） ⑨ 八只金丝雀逐只 `assertFalse` ⑩ `self_digest` 自洽 + AST 零第三方依赖。
**测试内不得写死真实 HEAD / DOC / 面数**，用自造 tmp 上下文（沿用 `test_v75_claims_gate.py` 先例）。

### E · README 双份改法

- **`README.md:364` 必须修**：把单版本 `2024-11-05` 改为与中文 L500 同源的双版本回读式表述（2026-07-28 第 5 版 current / 2024-11-05 legacy），并登记进 `claim_sites`。
- 两份批次行前插「V81 规定契约语义一致性 + 通用新鲜度契约」，旧批次降为上一批次；**面数、计数、主套数一律回读式**，禁写死「十面 / 251 / 1874」。
- 活体门禁行按实跑填，并在 `claims_registry.coverage` 登记窗口，确保第 8 面 `registry_coverage` 不误红。
- **禁止**出现「已自动核实外部规定现行有效」类表述；统一写「人写快照 + 离线复核提醒 + 登记与实际一致性可失败」。
- `README.zh-CN.md:158` 已为回读式，本批不得回退。
- DOC 升号 4 处耦合：`holoaeon/spec.py` + `tests/test_v22_eng_skills.py` + `tests/test_v64_hangover_zero.py` + `tests/test_v70_prehistory_criteria.py`；`test_v75` 内 tmp 值不动；`concept_anatomy.py` R-04 token 仍冻结 0.9.33。

### F · 明确不改的东西（写进回执 `untouched`）

```
.github/workflows/ci.yml          —— 字节不变（sha16 前后留痕）
scripts/ci_preflight.py / STEPS    —— 不动，A13 保持 aligned=true
scripts/v3_gate.py                —— 不新增面，保持 33/33
scripts/check_sums.py / SHA256SUMS —— 不动（P0-A/B 属 V78b）
holoaeon/packs/quartet_director_pack.py —— 不动（P1-B 属 V82）
holoaeon/mcp_adapter.py           —— 不改 PROTOCOL_VERSION 默认值（本批只登记其为 legacy，不改运行时行为）
forge_bureau.py / dual_caliber.py —— 主路一字不动
VERSION / L1-L8 / PACK_ORDER 9 / EXTRA 19 / 十二维权重 —— 全不动
```

> 🔴 **本批只让「脱钩」可失败，不擅自改运行时默认版本**。是否把 `PROTOCOL_VERSION` 升为 2026-07-28 属兼容性决策，须碳基点单，不在本批授权范围。

---

## §6 回执模板（`reports/v81_receipt.json`，18 键）

```json
{
  "batch": "V81-REGULATION-SEMANTIC-FRESHNESS",
  "status": "closed_execution_side",
  "date": "2026-11-14",
  "head": "<提交后真实 sha，补正提交写回>",
  "head_full": "<40 位>",
  "prev_head": "6950124",
  "doc_version": "<实时顺延，禁写死>",
  "baseline_note": "顺延自 6950124 / DOC 0.9.71 / claims 八面",
  "pl7_status": "PENDING_CARBON_WEB_ACTION 或 DONE_WITH_SCOPE_READBACK",
  "face_number": "<回读值：V79 未落地则 10，已落地则 11>",
  "patches": [{"path": "...", "action": "add|edit", "sha16": "<实测>", "bytes": 0}],
  "ci_yml_unchanged": {"before_sha16": "...", "after_sha16": "..."},
  "verification": {"claims_gate": "全绿 / mismatch 0", "canary": "8/8 red + 基准绿",
                   "R1_R2_red_before_register": true, "unittest_main": 0, "contract_suite": 0,
                   "v3_gate": "33/33", "ci_preflight": "10/10 / A13 aligned=true",
                   "redline": "0 违规", "check_sums": "ok / mismatches=[]"},
  "pins_with_contract": 6,
  "internal_baselines_registered": 4,
  "stale_baselines_honest": ["semvec-0.9.1", "semvec-kfold-0.9.2", "semvec-kfold-0.9.3"],
  "five_site": "<逐地以仓外 five_site_confirm_V81_20261114.json 为准>",
  "honest_boundaries": ["change_probe 只登记不联网，不声称已核实", "内部基线 STALE 如实登记不伪造 measured_at",
                        "本批不改 PROTOCOL_VERSION 默认值，兼容性决策归碳基", "PL-7 必办未完成，本批不依赖它不等于已取消"],
  "untouched": "<见 §5-F>",
  "next_batch": "V82 候选 = P1-B 失效判据处置（governable 三态 / p23_similarity 真实入参）；须新投喂包",
  "seal": "潮起开门，潮落闭嘴"
}
```

---

## §7 验收表（逐项实跑，不接受「应该没问题」）

| # | 判据 | 门槛 |
|---|---|---|
| 1 | `python -m holoaeon.claims_gate verify` | **全绿 / mismatch 0**（面数按回读，10 或 11） |
| 2 | 八只金丝雀 | **8/8 红 + 基准绿**，C1/C2 必须红 |
| 3 | 证红前置留痕 | 真实 R1/R2 在未扩字段态判红，有证据文件 |
| 4 | `unittest discover -s tests` | ≥ 1874 + 本批新增，0 fail |
| 5 | `tests_contract` | 184 OK（不回归） |
| 6 | `python -m holoaeon.ci_preflight` | 10/10 / `A13 aligned=true` / `missing=[] unused=[]` |
| 7 | `v3_gate` | 33/33（不加面） |
| 8 | redline / check_sums / AST | 0 违规 / mismatches=[] / 顶层 import 无 socket·urllib·requests |
| 9 | `sha256(ci.yml)[:16]` | **前后同值** |
| 10 | 维度锁 | 12 维度 0 violation；冻结常量与十二维权重全未动 |
| 11 | DOC 升号 | 实时顺延 +1，4 处耦合同源，tmp 值不动 |
| 12 | 中英同源 | `README.md:364` 已修；两份叙述位均登记进 `claim_sites` |
| 13 | 内部基线 | 4 条如实登记，STALE 不伪装；`measured_at` 未伪造 |
| 14 | 五地 / 账面 | 同头；`feed_index` V81=`with_feed`；PL-7 保持可见；玉安 append 第 113 条 |
| 15 | 措辞 | 无「已自动核实外部规定」「十面」写死、无追分表述 |

---

## §8 不做什么（硬边界，越界即判批失败）

- ❌ **不联网、不抓官网、不声称自动核实外部规定现行有效**。
- ❌ **不照抄 `_age_days`** 给内部基线单独复制一套实现；必须走统一 `freshness_contract`。
- ❌ **不把 245 / 十面 / 1874 / 251 写死**进注册簿或 README。
- ❌ **不改 `ci.yml`、不加 `ci_preflight.STEPS`、不加 `v3_gate` 面**；P0-A/B/C 属 V78b，不塞进本批。
- ❌ **不改 `PROTOCOL_VERSION` 默认值**（兼容性决策归碳基）、不动 `quartet_director_pack`（P1-B 属 V82）。
- ❌ **不伪造内部基线 `measured_at`、不删 STALE 触发判据**。
- ❌ 不给 A8 加「阻塞即合法」三态掩盖 PL-7 必办任务（01:57 碳基终裁：搁置≠取消）。
- ❌ 不申报信通院 / 不跑 BFCL / 不做 SBOM·SLSA / 不做信创真机 / 不写论文；不追总分、不新增维度。
- ❌ 不代补 `workflow` scope、不代签 B4 / 18 仓、不推远端（除本批正常五地同步）。
- ❌ 不引用四人组 `convexity/governable` 作设计依据（玉安第 105 条）。
- ❌ 策划侧不写实现、不提交、不推送；不改写玉安历史条目与本包原文。

---

## §9 放行记录与版本演进

| 时间 | 事件 |
|---|---|
| 11-13 09:11 | V75 双注册簿 + 6 条 `regulation_pins`（180 天过期闸）→ 千问 R9 列为「第二大亮点」 |
| 11-13 17:44 | 千问 R9（V76 / 87.28 / +2.36）出报告，列出七条新缺陷，**未把规定版本滞后列为缺陷** |
| 11-13 17:25 → 23:02 | 执行端落地 V77 / CI 修复批 / V78a（DOC 0.9.71 / 1874 OK / 五地同头 6950124） |
| 11-14 01:57 | 碳基终裁：必须补 workflow scope，当时同步报错才搁置；PL-7 恢复第一步 |
| **11-14 02:06** | 碳基点名「规定版本滞后」→ 本侧逐条实测：**属实且为 R9 漏检**（R1–R4） |
| 02:06 | 先第一性原理论证、后扬弃（取 7 / 弃 8 / 改写 4）→ 四人组 15 步零错误 → 定 V81 |
| 本包签发 | 规格冻结，交豆包执行端；策划侧零实现 |

---

## §10 边界总声明

本包是**策划侧规格冻结稿**，不含可执行实现、不含预填 sha16、不含实测门禁数承诺。数字基线取自 11-14 02:06 实时对齐，执行端须按 §0.1 自行复核顺延。
真实性优先于好看：证红前置必须先红、金丝雀必须全红、STALE 不许化妆成已解决、离线能力不许化妆成自动核实、搁置不许化妆成取消。
**碳基口述终裁高于一切派生账本。仿真≠证明，碳基终裁。**

> 封口密语：潮起开门，潮落闭嘴。
