# AGENT_FEED_V75 · 千问第八轮采纳批投喂包（CLAIMS-GATE · 双注册簿闸门）

> 潮起开门，潮落闭嘴
>
> **执行端：豆包** ｜ 产出侧：四人组策划侧 ｜ 生成时间：2026-11-13 08:49（**08:54 基线刷新**）
> **状态：碳基已放行，规格冻结，交执行端落码。本包是 V75 唯一执行依据。**
> **基线更新（断线恢复）**：执行端已于 08:51–08:53 并发落地 **V74 旧账清理**，实时 HEAD `224d2bd` → **`034f8ba`**。V74 为账面批（`git show --stat` 仅 `reports/feed_index.json` + `reports/v74_receipt.json`），**未改 README、未改源码、DOC 仍 0.9.67、主套 1743 / redline 154 全不变**，玉安记忆第 100 条明写「本批不升 DOC；V75 claims_gate 才升 0.9.68」。本包 §0 已按实时值刷新，§0.1 的 A 情形**已发生**。
> 版本：**正式执行版 V2**，覆盖同日 08:36 的「待签冻结版」（同一路径、单一真源，勿并行使用两版）。
> 触发：碳基 08:49 指令「按以前惯例 生成交由 豆包执行端 执行 的 升级策划 投喂包」——等价于对 V1 两件待签按默认照准并签发。

---

## 0. 批次头部

| 项 | 值 |
|---|---|
| 批次名 | `V75-CLAIMS-GATE`（千问第八轮采纳批 / 叙述位与外部规定版本双注册簿闸门） |
| 产出日期 | 2026-11-13 |
| 执行端 | **豆包执行端**（策划侧零实现，落码、门禁、提交、五地、回执、锚点均由执行端完成） |
| 素材源 | ①千问《HoloAeon V72 功能解析、标准对标与同类项目评测（第八轮核验）》983 行 / 128537 B ②上轮 V50 第七轮评测 ③执行端 V73 锚点/回执/`README_CLAIMS_CHECK.json` ④本侧 V73 实时逐条复现 ⑤四人组全链实跑 |
| 基线 HEAD | **`034f8ba`**（`034f8ba34e1f0871f1f7593113c442b1a2473bf5`，V74 回执补正；主体 `cea4ef8`；prev `224d2bd`） |
| 基线 DOC | `0.9.67`（**V74 账面批不升 DOC**）→ 本批 **`0.9.68`** |
| 基线主套 / redline | **1743 OK** / **154 文件 0 违规**（V74 未变） |
| V74 状态 | **已落地**（旧账清理单独成批，本包不掺、不重做、不回填） |
| 核心包 .py | 顶层 86 / 递归 154 → 本批 +1 = **155** |
| 冻结维度 | `VERSION 0.9.1` / L1–L8 / `PACK_ORDER 9` / `EXTRA_PACK_ORDER 19` / `diff0=6d119b2a9f2df687` **全未动** |
| 交付物 | 新 3 改 6+2+1：`holoaeon/claims_gate.py` / `data/claims_registry.json` / `tests/test_v75_claims_gate.py` 新增；6 个 ring 模块补常量、README 双份、CI 第 10 道修改；回执+锚点新增 |
| 实验田实测（策划侧已完成） | 九处缺陷 V73 复现 9/9、规定版本滞后 4 处定位、四人组八步全链零错误、`version_history` 回填至 101 条（第 99 条策划 V1 / 第 100 条 V74 执行侧 / 第 101 条 V2 签发） |
| 封口 | 潮起开门，潮落闭嘴。仿真≠证明，碳基终裁。 |

### 0.1 基线顺延规则（断线恢复纪律，**开工第一步必做**）

V74「旧账清理」由执行端 V73 锚点第七节定序，**已于 08:51–08:53 落地**（`cea4ef8` + `034f8ba`），故情形 A 已发生、本批编号固定 **V75**。仍保留本规则作为断线恢复纪律：**执行端第一步必须重新取基线，禁止直接抄 §0 数字**：

```bash
git -C F:/doubaowork/holoaeon log -1 --oneline
grep -n 'DOC_VERSION = ' F:/doubaowork/holoaeon/holoaeon/spec.py
python -m unittest discover -s F:/doubaowork/holoaeon/tests 2>&1 | tail -3
```

| 情形 | 条件 | 本批编号 | DOC | 主套 / redline |
|---|---|---|---|---|
| **A（已发生，照准执行）** | V74 旧账清理已落地 | **V75** | `0.9.67` → **`0.9.68`**（V74 不升 DOC） | `1743 → ≥1778` / `154 → 155` |
| B（不再适用，仅留档） | 本包先落地占 V74 | V74 | 0.9.67 → 0.9.68 | 同上 |

**实时 HEAD ≠ 账面 HEAD 时以实时 `git log` 为准并回填账面**（工程机床纪律）。碳基 08:49 未另指批序，按 **A** 走；V74 已落，编号不再浮动。

---

## 1. 四人组裁决（升级策划依据，执行端须知「为什么这么改」）

### 1.1 知己知彼：报告核验 V72，实时已到 V74（V73 主体 + V74 账面批）

千问报告基线 `56168ec / DOC 0.9.66 / 主套 1703 / redline 153`；本侧核验时为 `224d2bd / 0.9.67 / 1743 / 154`（V73 于 07:49 改过两份 README、07:51 对账 14 项 MATCH / mismatch 0）；**08:54 实时已为 `034f8ba / 0.9.67 / 1743 / 154`（V74 账面批）**。**投喂包内所有数字以 §0 与开工复核为准，禁止抄报告数字改 README。** V74 未改 README 与源码（已 `git show --stat` 核实），故 §1.2 的九处缺陷位**全部原样保留**。

V73 把随批活体数字（1743 / 1775 / 154 / 徽章）全部同步了，叙述位与注记块一处没动——这反向印证了千问的根因诊断。

### 1.2 「是否属实」裁决（证据：`_规划局_20261112/千问第八轮_缺陷核查_V73实测.json`）

**九处缺陷：8 条属实（3 条扩大）、1 条部分过期、0 条不实。**

| # | 缺陷 | V73 实测 | 裁决 |
|---|---|---|---|
| 1 | 十一环 vs ring24 | zh L126 / en L1037 仍在 | 属实，滞后 13 环 |
| 2 | 复算入口仓外绝对路径 | zh L329 `python F:\doubaowork\holoaeon_lathe\readme_claims_check.py`，脚本 17–18 行硬编码 `REPO`/`OUT` | 属实 |
| 3 | `tests-526` 残留 | zh L368 / en L177 仍在，徽章已 1743 | 属实且扩大 |
| 4 | `ls holoaeon/*.py` 口径错 | 实测顶层 **86** vs 递归 **154** | 属实且扩大 |
| 5 | V38 / V60 / 77 条三重滞后 | zh L158–159 仍在；`reports/five_site_manifest.json` 10 个 top key、**无 `history` 字段** | 属实 |
| 6 | 18 域仓 GitHub 侧落后 | README「Gitee（权威）」属五地总述，非集群章节显式口径声明 | 部分过期，口径未延伸仍属实 |
| 7 | ring20–24 六模块缺 `CHAIN_POSITION` | 常量模块 **22**；真实缺失 6 个 | 属实 |
| 8 | CI 无 `check_sums` | `ci.yml` 0 命中，`- name:` 9 处 | 属实 |
| 9 | 语义实测未进 README | `hybrid 0.9167` / `bitwise_equal` 两份 README **0 命中**；但 `mean 0.9957 / std 0.0085` **其实已在** zh L1009 / en L854 | **部分不实，须缩窄** |

**「相关规定版本滞后」属实，且报告未单列（本侧补充发现）**：

| 对象 | 现状 | 外部现行 | 缺口 |
|---|---|---|---|
| MCP | zh L495「MCP（**2024-11-05 规范**）」 | `mcp_adapter.py` L8/41–42 已 `SUPPORTED_PROTOCOL_VERSIONS = ("2024-11-05","2026-07-28")` | 代码已跟上，文档停两版前（**最硬**） |
| 公卫规范 | zh L531 只引〔2025〕7号 / 439号；`phc_chronic_engine.py` L4 不标版本 | 现行第三版（2017）**不含慢阻肺**；2024 由〔2024〕31号 / 336号试行纳入 | 未标版本口径 |
| 医保目录 | `pharma_gate.version_pin()` 有 `catalog_year=2025`，`source_doc` 是示例占位 | 医保发〔2025〕33号（2026-01-01 执行）；2025 版药典变更饮片名称 | 有年份，无文号/生效日/核实时间/`superseded` |
| 等保 | README 只提 MLPS3 | `docs/MLPS3_MAPPING.md` 用 GB/T 22239-2019（**现行，不滞后**） | 仅缺联动指针 |

> 路径口径辨析：README 中 `F:\doubaowork` 字样共 9 处，其中 7 处是历史批次小节的史前资产路径（历史叙述，不违反 A1）；**只有 L329 一处是「复算命令指向仓外脚本」**，判据锁这 1 处，不要扩大成 9 处。

### 1.3 第一性原理（本批为何不是「改数字」）

> **一个会随时间变化的事实，被复制成了静态文本副本，而副本没有单一真源、没有核实时间、没有过期判据。**

「README 写 526 而实测 1743」与「README 写 2024-11-05 而代码支持 2026-07-28」是**同一种病**。holoaeon 已有解是 V38 的 `check_sums`（元文件 → 单一清单 → 复算闸 → 任一 `mismatch` 即红，250 条连续 0 不匹配）。**本批只是把 A1 公理推广到叙述层与外部规定层，不是新增能力。**

升维句：把「代码跑在文档前面」反转为「**文档是代码的只读视图，外部规定是带核实时间戳的指针**」。

### 1.4 扬弃裁决（取 7 / 弃 9 / 化 3）

| 类 | 内容 |
|---|---|
| **取** | AST 精确解析、九处行号定位、「叙述层无闸」根因、复算入口可移植方向、规定版本口径、已有语义证据展示、千问自我更正的诚实态度 |
| **弃** | 写死「二十四环」、`526→1743`、`git log\|grep -c` 当批次数、搬 145 行仓外脚本（含 `subprocess` 跑全套测试）、5 类固定校验、P1 全组（信通院 / BFCL / SBOM / SLSA / `neural` 第三通道撞 `neural=false`）、十二维评分体系、补常量不加闸 |
| **化** | 固定 5 类校验 → **按 `kind` 分流的注册簿 + 七面判据**；规定版本标注 → **`REGULATION_PINS` 状态机 + 过期即红**；直接补 6 常量 → **闸先红、再补** |

**关键差异（与千问 P0-7）**：不把仓外脚本搬进仓内，而是做**仓内模块** `python -m holoaeon.claims_gate verify`——第三方 clone 后直接可跑，且判定逻辑一次写死、声明只改 JSON，下批新增叙述位不用改代码。

### 1.5 四人组实跑（证据：`_规划局_20261112/四人组实跑_千问第八轮补丁.json`）

按 `quartet_toolkit` 真实签名实跑，八步全链 **零错误**：法步主梯度 **+0.6509 落「叙述位副本数」**（convex / governable=true）；术步 5 条 hard 零违约 + 唯一 soft「外部规定版本针」违约 0.9、KKT 成立；共振 10 对；Klein **root node=3 / strength=1.0 / circuit_breaker=true**（四路径全汇聚单一真源）；张量 P1 .85 / P2 .88 / P3 .82 / P4 .30、order 0.5218、emergence=true；涌现链 emergence=true、`klein_root=3`。

### 1.6 策划侧附件（执行端可只读引用，不入仓）

- `F:/doubaowork/_规划局_20261112/四人组_千问第八轮补丁升级策划_V1_20261113.md`（策划案全文）
- `F:/doubaowork/_规划局_20261112/千问第八轮_缺陷核查_V73实测.json`
- `F:/doubaowork/_规划局_20261112/四人组实跑_千问第八轮补丁.json`

---

## 2. 交付物清单（**sha16 由执行端落盘后回填，本包不预填、不虚构**）

| # | 件 | 路径 | 动作 | sha16 |
|---|---|---|---|---|
| 1 | 闸门模块 | `holoaeon/claims_gate.py` | 新增（包内 .py +1 → redline 155） | 执行端回填 |
| 2 | 注册簿 | `data/claims_registry.json` | 新增 | 执行端回填 |
| 3 | 测试 | `tests/test_v75_claims_gate.py` | 新增 ≥35 例 | 执行端回填 |
| 4 | 6 个常量 | `holoaeon/continuity_gate.py` / `org_gate.py` / `tensor_gate.py` / `salvage_gate.py` / `meridian_link.py` / `forge_bureau.py` | 修改（只加 `CHAIN_POSITION`） | — |
| 5 | 文档双份 | `README.zh-CN.md` / `README.md` | 修改（见块 E） | — |
| 6 | CI | `.github/workflows/ci.yml` | 修改（+1 道，见块 F） | — |
| 7 | 回执 | `reports/v75_receipt.json` | 新增（17 键，见 §6） | — |
| 8 | 锚点 | `holoaeon_lathe/ANCHOR_20261113_HOLOAEON_V75.md` | 新增（只填 V75 新值） | — |

> **惯例说明（务必读）**：V62/V63 大包贴完整源码并预填 sha16，前提是策划侧已写完并实跑过代码。本批按碳基「先策划论证」指令，策划侧**零实现**，故采用 V68/V73 的「规格冻结 → 执行端落码」惯例：**本包出规格、Schema、判据、金丝雀与验收表，不出成品源码、不预填哈希**。执行端落盘后按上表逐件计算 `sha256(...)[:16]` 回填并写进回执 `patches`，本包不代填一个字节。

**终值预期**：DOC +0.01｜主套 `1743 → ≥1778`｜redline `154 → 155`｜`diff0` 黄金值不动｜`dependencies=[]` 不动｜单批单提交｜五地同步｜投喂包由执行端加 `_DONE` 改名（不动字节）。

---

## 3. 红线对账表（本批不做什么）

| # | 不做 | 理由 |
|---|---|---|
| 1 | 不联网核实规定是否现行有效 | `verified_at` 是人写快照，模块只判超期；零网络红线不动 |
| 2 | 不复制法规全文、不落地真实医保目录条目 | 指针纪律；`pharma_gate.SAMPLE_ENTRIES` 仍 `simulated` |
| 3 | 不申报信通院 / 不跑 BFCL / 不生成 SBOM·SLSA / 不做 A2A 服务端 / 不引 `neural` 第三通道 | 外部流程须法人主体；`neural=false` 红线 |
| 4 | 不搬仓外 `readme_claims_check.py` | 145 行、含 `subprocess` 跑全套测试；零实现复制；仓外脚本保持原位 |
| 5 | 不追补 S4 history 79 条、不动 `build_king.py`、不修 `ENGINE_LATHE_STATE.json` | **V74 旧账清理，不掺** |
| 6 | 不把 `check_sums` / `bench_public` 塞进本批 CI | 单独成批 |
| 7 | 不删历史注记、不把历史时点真值判红 | `historical` 是合法类别 |
| 8 | 不改十二维评分体系、不追总分、不写「已达国际领先」 | 维度不变 |
| 9 | 不写任何域仓远端 | 未授权 |
| 10 | 不新增维度、不改 `spec.VERSION` / `PACK_ORDER` / `EXTRA_PACK_ORDER` | 冻结 |

---

## 4. 执行步骤（六步，逐步打卡）

1. **开工复核**：按 §0.1 重取实时 HEAD / DOC / 主套 / redline，确认 V74 是否已落，定本批编号与终值；读 `ANCHOR_20261113_HOLOAEON_V73.md` 第七节。
2. **落盘**：块 A–D 三件新增 + 块 E README 双份 + 块 F CI + 块 G 6 常量 + 回执 + 锚点。
3. **先证可失败**：七只金丝雀逐一喂坏账，**7/7 全红** + 基准绿；未全红不得进第 4 步。
4. **全套门禁**：主套 ≥1778 / redline 155 / 维度锁 12 维 / `diff0` / v44 13/13 / check_sums 250 / `claims_gate verify` / 仓外 `readme_claims_check` PASS / selftest 25/25 / v3_gate 32/32。
5. **单批单提交 + 五地同步**：S1 本地 = S2 Gitee = S3 GitHub = 新 HEAD；S4 向量海、S5 HF 回读一致。
6. **收口**：回执 17 键 + 台账 + 灯塔 + 玉安 `version_history` + 机床回填 + 锚点（只填本批新值）+ 投喂包加 `_DONE`。

---

## 5. 规格代码块（**规格与判据，不是成品源码**）

### 块 A · `holoaeon/claims_gate.py` 接口契约

```python
# -*- coding: utf-8 -*-
"""CLAIMS-GATE-v1 叙述位与外部规定版本双注册簿闸门（只读，无搬运函数）。"""
SCHEMA = "CLAIMS-GATE-v1"
MAX_PIN_AGE_DAYS = 180          # 超期即 STALE；由注册簿 per-item max_age_days 覆盖
REQUIRED_PIN_FIELDS = ("doc_no", "version", "verified_at", "status")
VALID_PIN_STATUS = ("current", "superseded", "unknown")
VALID_CLAIM_KIND = ("current", "historical", "narrative")

def load_registry(path=None) -> dict: ...
def readback(claim: dict) -> object: ...          # 只走结构化回读，不走全文正则
def check_doc_claims(reg: dict) -> list: ...      # 面 1/2/3
def check_regulation_pins(reg: dict) -> list: ... # 面 4/5
def check_chain_position() -> list: ...           # 面 7，AST 提取，非文本
def self_digest(report: dict) -> str: ...
def verify(reg: dict = None) -> dict: ...         # 七面聚合 + verdict PASS|FAIL
def report(reg: dict = None) -> dict: ...         # 只读快照，供 README 回读
def main(argv=None) -> int: ...                   # CLI: verify | report；异常 rc=1
# __main__: python -m holoaeon.claims_gate verify
```

硬约束：**零第三方 import / 零网络 import / 不调用 `subprocess` / 不写任何文件 / 无搬运函数**；`verify()` 纯函数、两跑同 digest；`self_digest` 抓「建完改报告」。按 V72 `lessons` 第 1 条：**自扫描类判据必须走 AST，别走文本**。

### 块 B · `data/claims_registry.json` Schema

```json
{
  "schema": "CLAIMS-GATE-v1",
  "doc_claims": [
    {"id": "badge_main_suite", "kind": "current", "readback": "unittest_discover.tests",
     "expected_from": "reports/v75_receipt.json#verification.unittest_main",
     "sha16": "", "as_of_batch": "", "timeboxed": false,
     "note": "徽章与门禁行同源", "evidence_class": "measured"}
  ],
  "regulation_pins": [
    {"id": "MCP", "doc_no": "SEP-2575 / SEP-2567", "version": "2026-07-28",
     "effective_from": "2026-07-28", "verified_at": "2026-11-13",
     "status": "current", "source_pointer": "holoaeon/mcp_adapter.py#SUPPORTED_PROTOCOL_VERSIONS",
     "max_age_days": 180, "note": "legacy 2024-11-05 按官方 MAY 路径保留"}
  ],
  "totals": {"doc_claims": 0, "regulation_pins": 0, "historical": 0, "narrative": 0},
  "self_digest": ""
}
```

字段纪律：`doc_claims` 九字段、`regulation_pins` 九字段，**缺一即 `UNPINNED`/`INCOMPLETE` 红**；`status=unknown` 合法但必须显式登记（对齐 V69 `KNOWN_VACUUM`）；`source_pointer` 只存指针不复制法规全文。

**`DOC_CLAIMS` 首批至少覆盖**：徽章主套数、工程验收行、门禁行、清单条数、红线文件数（`current`）；V46-D `tests-526` 注记、各历史批次小节旧数字（`historical`，必带 `as_of_batch`）；领域编排环数、批次口径、功能叙述（`narrative`）。

**`REGULATION_PINS` 首批 6 条**（逐条 `verified_at="2026-11-13"`）：

| id | doc_no | version | source_pointer |
|---|---|---|---|
| `MCP` | SEP-2575 / SEP-2567 | 2026-07-28（第 5 版），legacy 2024-11-05 MAY 保留 | `mcp_adapter.py#SUPPORTED_PROTOCOL_VERSIONS` |
| `PHC-NORM` | 《国家基本公共卫生服务规范》 | 第三版（2017），**不含慢阻肺** | `phc_chronic_engine.py` L4 +〔2024〕31号 / 336号 |
| `PHC-2025` | 国卫基层发〔2025〕7号 /〔2025〕15号 / 国卫办基层函〔2025〕439号 | 2025 | `README.zh-CN.md` L531 |
| `NHSA-CATALOG` | 医保发〔2025〕33号 | 2025 版目录，2026-01-01 执行 | `pharma_gate.py#version_pin` |
| `PHARMACOPOEIA` | 2025 版药典 / 医保办函〔2026〕10号 | 2025 | `pharma_gate.py#version_pin` |
| `MLPS3` | GB/T 22239-2019 + 28448-2019 | 2019（现行） | `docs/MLPS3_MAPPING.md` |

**不登记** SLSA / CycloneDX / SPDX / AIIA/T / Q/KXY —— 本批不做这些，登记了等于「把未做的事化装成已跟踪」。

### 块 C · 七面判据与七只金丝雀

| # | 面 | 判据 | 金丝雀（必须单独红） |
|---|---|---|---|
| 1 | `claim_registered` | 活体时变声明逐条有注册项（结构化清单比对） | 删一条注册项 |
| 2 | `readback_consistent` | `current` 回读值 == `expected_from` | 篡改回读值 |
| 3 | `historical_timeboxed` | `historical` 必带 `as_of_batch` 且不得占活体位 | 去掉 `as_of_batch` |
| 4 | `regulation_pinned` | 四必填字段齐、`status` 合法 | 去掉 `verified_at` |
| 5 | `pin_freshness` | `verified_at` 未超 `max_age_days`；`unknown` 显式登记 | 把 `verified_at` 改旧 → `STALE` |
| 6 | `determinism_self_digest` | 两跑同 digest；`self_digest` 抓建后改 | 改 `totals` |
| 7 | `chain_position_coverage` | 模块头 docstring 显式声明 `ring\d+` 的包内模块，必须有模块级 `CHAIN_POSITION` 且 ring 值一致 | 临时删一个常量 |

**误报防护**：`resonance_supplement.py` 头部出现的 `82` 是编号不是 ring；第 7 面只解析模块头 docstring 的**显式 ring 声明 + AST 模块级赋值**，不得用全文正则扫 `ring\s*\d+`（本侧实测踩过该误报）。

### 块 D · `tests/test_v75_claims_gate.py` 分组（≥35 例 / 九组）

`正向与加载` / `current 回读一致` / `historical 时点盒` / `narrative 回读式` / `pin 四字段与状态` / `freshness 与 unknown` / `七面金丝雀 7 例` / `确定性与 self_digest` / `CLI verify|report 与异常路径 rc=1`。全部真 `unittest.TestCase`，**不得用独立实验脚本冒充测试**（V50 已把 `exp_v49` 移出 `tests/` 的先例）。

### 块 E · README 逐处改法（**一律回读式，禁止写死新数字**）

| 位 | 现状 | 改法 |
|---|---|---|
| zh L126 / en L1037 | 「领域编排闸门（十一环）」/「eleven rings」 | 改「领域编排闸门（**环数以 `python -m holoaeon.claims_gate report` 回读为准**）」；**补 ring12–ring24 一句话功能表**（素材=各批提交标题，不新写内容）。**禁止写「二十四环」** |
| zh L131 | `ls holoaeon/*.py \| wc -l`（86 vs 154） | 改 `find holoaeon -name '*.py' \| wc -l`（递归口径，与 `redline_scan` 的 `os.walk` 一致）并注明「`ls` 只数顶层」 |
| zh L158–159 | V38 / 至今 V60 / 当前 77 条 / 台账 `history` | 全改回读式；台账入口改真实存在的 `reports/five_site_manifest.json#counts`（**无 `history` 字段**）或 `claims_gate report`。**禁止写 V73 / 98 条** |
| zh L329 | 仓外绝对路径（**README 原文为双反斜杠** `F:\\doubaowork\\holoaeon_lathe\\readme_claims_check.py`，匹配时须按精确字符，勿写成单反斜杠） | 改 `python -m holoaeon.claims_gate verify`（仓内模块，第三方 clone 可跑） |
| zh L368 / en L177 | `tests-526` V46-D 注记 | 登记 `kind=historical, as_of_batch=V46, timeboxed=true`；正文改「以本机实跑为准，本注记不写死具体数字」。**不删、不判红、不改成 1743** |
| zh L495 | 「MCP（**2024-11-05 规范**）」 | 改双版本指针 + `REGULATION_PINS` 登记（2026-07-28 第 5 版 / legacy MAY 保留） |
| zh L531 / `phc_chronic_engine.py` L4 | 公卫规范不标版本 | 标「第三版（2017）不含慢阻肺；慢阻肺 2024 由〔2024〕31号/336号试行纳入」+ pin 指针 |
| 语义证据段 | `hybrid 0.9167` / `bitwise_equal` 0 命中（`0.9957/std 0.0085` 已在） | 补 `base 0.8333 / sem 0.8333 / hybrid 0.9167`、`bitwise_equal=True`（`789b71a36bfcd66a`），并**照抄诚实声明**「235 条含规范术语 P@1 虚高，跨词汇以 anchor_v1_intents 为准」 |
| 仓集群章节 | 无显式权威源口径 | 补「域仓权威源 = Gitee（唯一 remote）；GitHub 侧为 V55 建仓快照；A8 五地同头当前适用于 N19 主仓，域仓如实标『两地同头』」。**不 push 远端** |

**顺序纪律**：`历史注记` 与 `CHAIN_POSITION` 都遵循「**先加判据让闸红，再改数据/补常量**」，不可反向。

### 块 F · CI 第 10 道（照现有 `Dimension lock` 形状）

```yaml
      - name: Claims gate (A1 narrative + regulation pins)
        run: |
          set +e
          log=/tmp/claims_gate.log
          python -m holoaeon.claims_gate verify > "$log" 2>&1
          rc=$?
          cat "$log"
          if [ $rc -ne 0 ]; then
            detail=$(grep -E "MISMATCH|UNPINNED|STALE|INCOMPLETE|self_digest" "$log" | head -n 4 | tr '\n' ' ')
            echo "::error title=claims-gate rc=$rc py=${{ matrix.python }}::${detail:-no-detail}"
          fi
          exit $rc
```

**只加这一道**；`check_sums` / `v3_gate` / `bench_public` 进 CI 留后续批次。

### 块 G · 6 个 `CHAIN_POSITION`（形制照 `forge_gate.py`，只加常量不动机制）

```python
CHAIN_POSITION = {
    "ring": 20,                 # continuity_gate=20 / org_gate=21 / tensor_gate=22
                                # salvage_gate=23 / meridian_link=23 / forge_bureau=24
    "layer": "<按域填>",
    "batch": "<按引入批次填 V56/V58/V59/V60/V62/V63>",
    "upstream": ["<按实际依赖填>"],
    "lineage_note": "<同环多模块为既有模式，非编号冲突>",
}
```

补完后 `chain_position_coverage` 应为 **28/28**。

---

## 6. 回执 JSON 模板（17 顶层键，同 V73 口径）

```json
{
  "batch": "V75-CLAIMS-GATE",
  "line": "千问第八轮采纳批（PL 线之外单独成批）",
  "status": "closed",
  "date": "2026-11-13",
  "head": "<本批主提交全 sha>",
  "head_short": "<7 位>",
  "prev_head": "<开工复核实测，非抄本包>",
  "doc_version": "<顺延后值>",
  "patches": [
    {"path": "holoaeon/claims_gate.py", "action": "add", "sha16": "<落盘后回填>"},
    {"path": "data/claims_registry.json", "action": "add", "sha16": "<落盘后回填>"},
    {"path": "tests/test_v75_claims_gate.py", "action": "add", "sha16": "<落盘后回填>"}
  ],
  "claims_gate": {
    "schema": "CLAIMS-GATE-v1",
    "doc_claims": 0, "regulation_pins": 6,
    "faces": 7, "canary_red": "7/7",
    "digest": "", "self_digest": ""
  },
  "falsifiability_canary": {"total": 7, "red": 7, "baseline_green": true},
  "verification": {},
  "five_site": {},
  "honest_boundaries": [],
  "not_committed": [],
  "lessons": [],
  "seal": "潮起开门，潮落闭嘴"
}
```

`verification` 字段按 §7 验收表逐项填；`honest_boundaries` 必须含「`verified_at` 是人写快照、未联网核实现行有效」「`unknown` 如实登记」「零实现复制：未搬仓外脚本」三条。

---

## 7. 验收表

| 项 | 期望 |
|---|---|
| `unittest_main` | ≥1778 OK（skip=0） |
| `v75_cases` | ≥35 |
| `selftest` / `v3_gate` | 25/25 / 32/32 |
| `redline` | 155 文件 0 违规 |
| `dimension_lock` | PASS 12 维 / 7 闸 / 0 violation |
| `diff0` | `6d119b2a9f2df687` 未漂移 |
| `claims_gate_verify` | PASS / verdict=PASS / mismatch=0 |
| `falsifiability_canary` | **7/7 red** + 基准绿 |
| `regulation_pins` | ≥6 条，四字段齐全，`STALE`=0，`unknown` 如实登记 |
| `chain_position_coverage` | 28/28 |
| `readme_claims_check`（仓外） | PASS / mismatch=0 |
| `five_site` | S1=S2=S3=新 HEAD；S4/S5 回读一致 |
| `doc_version` | 基线 +0.01 |
| 包内 .py | 155（新增 1） |

---

## 8. 本包不做什么（显式边界，与 §3 同义，供执行端收口时逐条核）

1. 不联网、不复制法规全文、不落地真实医保目录。
2. 不申报 / 不跑公开基准 / 不生成 SBOM·SLSA / 不引 `neural`。
3. 不搬仓外 `readme_claims_check.py`、不改仓外脚本一个字节。
4. 不掺 V74 旧账、不追补 S4 history 79 条、不动 `build_king.py`。
5. 不把 `check_sums` / `bench_public` 塞进本批 CI。
6. 不删历史注记、不把时点真值判红。
7. 不改十二维评分、不追总分。
8. 不写任何域仓远端。
9. 策划侧不预写实现、不预填 sha16（见 §2 惯例说明）。

---

## 9. 碳基放行记录与版本演进

| 时间 | 事件 |
|---|---|
| 08:00 前后 | 四人组完成千问第八轮核验 + 策划案 V1 + 玉安记忆回填 99 条 |
| 08:36 | 产出 `AGENT_FEED_V75_...`（V1，**待签冻结态**：规格已冻结、两件待碳基签、未开工写仓） |
| 08:40 | 碳基问「图片中的问题都解决了吗」→ 如实答：判定层全解决、工程层一条未解决，仓库零写入 |
| **08:49** | **碳基指令「按以前惯例 生成交由 豆包执行端 执行 的 升级策划 投喂包」= 放行**：两件待签按默认照准（① 双表实体注册簿 + 七面判据 + 仓内模块 ② 批序 V74 旧账 → V75 本包） |
| **08:51–08:53** | **执行端并发落地 V74 旧账清理**（`cea4ef8` + `034f8ba`，账面批无源码变更，DOC 不动）；玉安记忆第 100 条明写「V75 claims_gate 才升 0.9.68」 |
| **08:54** | 本包按断线恢复纪律刷新基线：`224d2bd` → **`034f8ba`**，A 情形标记为已发生，V75 编号固定 |

**V1 → V2 变更**：状态 `待签冻结` → `已放行执行`；新增 §0.1 基线顺延规则、§1 策划依据全文、§2 sha16 回填惯例说明、§5 规格代码块 A–G、§6 回执模板、§9 放行记录；删除 V1 的「未签不改写」阻塞条款；**08:54 追加基线刷新（V74 并发落地）与 L329 双反斜杠精确写法**。**规格、判据、边界三样一字未改。**

---

## 10. 边界总声明

- 维度不变：`VERSION 0.9.1 / L1–L8 / PACK_ORDER 9 / EXTRA 19` 全未动。
- 零第三方 import / 零网络 import / `dependencies=[]` / `OUTBOUND_ALLOW=()` 全不动。
- 医学内容只做指针与口径登记，**零诊断零处方**。
- 仿真与赋分不是验收，碳基终裁。
- **本包 untracked，不提交、不进五地、不改 README 账面**；执行端落地后加 `_DONE` 改名（不动字节）。

> 升维句：**补丁不是改数字，是把「会变的事实」从文本里请出来，交给一个会红的闸。**
> 封口密语：潮起开门，潮落闭嘴。仿真≠证明，碳基终裁。
