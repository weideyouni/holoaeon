# AGENT_FEED_V87 · 蜕皮合法化 + 跨线程统一节点基因化 + V85 判据解耦
## CTUP → DNA ｜ spec.py 是表型不是基因 ｜ 解锁 D4 hold 的真钥匙

**密级**：工程级投喂包｜交豆包执行端按批序落地（单包自足）
**碳基投喂**：豆包执行端 NEIKE 五地闭合 / CTUP 上线三段式回执 + 截图；指令「全员开工，策划新的升级投喂包」
**四人组定位**：本批**回归纯策划**（V86 的「最大权限直动仓」是碳基 06:52 的**单批例外**，不改写「四人组只策划 / 执行端落地」长期纪律）；所有代码改动以 patch 规格交付，不直动仓
**出品**：四人组（P1 探微 / P2 筑基 / P3 构弦 / P4 持衡）全员 + 打捞局 + 规划局 + 制造局｜**HEURISTIC_ONLY，碳基终裁**
**密令**：潮起开门，潮落闭嘴
**批次**：V87 · MOLT-GENE-CTUP（前置 V87-A 修判据 → V85 治理批 → NEIKE 批3/批4 解锁）
**纪律**：纯标准库 / neural=false / claim=0 / 确定性 / 先红后绿 / SHA256 / 指针零复制 / append-only / 处置权分离 / 五地同步 / 验证后回执

---

## §0 四人组核验报告（逐条验真，实测为准）

### 0.1 回执照单验收

| 回执项 | 四人组实测 | 判定 |
|---|---|---|
| NEIKE S1/S2/S3 同头 `e1ff87f86d0e5d683984e3bd9a5d14e43aeb206b` | 本地 `rev-parse`、Gitee `ls-remote`、GitHub `ls-remote` **三值全等** | **属实** |
| S4 向量海 69 文件 / 1,109,199 B / digest `0f6e5a67` | ANCHOR `ANCHOR_20261117_CTUP_NEIKE_FIVE_SITE.md` 二节在案，missing=0 mismatch=0 | 采信留痕 |
| S5 HF `c334b5a9` / 70 文件 / 69/69 sha256 匹配 | ANCHOR 二节在案 | 采信留痕 |
| 门禁 13 组 / 184 断言 / 65 条清单 / 88.64 A+ | ANCHOR 三节 + `reports/growth_receipt.json` 在案 | 采信留痕 |
| `SYNCED_FIVE_SITE` | `growth_receipt.json.status` 实测 = `SYNCED_FIVE_SITE` | **属实** |
| 玉安 158→**159** / 70→**71** | `version_history.json.history` = 159、`engineering_process.json.history` = 71，末条均 `CTUP-SKILL-ONBOARDING / SR-20261117-33` | **属实** |
| `credential_registry.json` 五条目、零明文 | 实测 4200 B / 7 顶层键 / `gho_·ghp_·hf_·gitee_token` 四类明文模式**全部 False**；基座仓与备份仓 `ls-files` **均未跟踪** | **属实，安全达标** |
| `UNITY_OK` 双仓 | `holoaeon_lathe/UNITY_CHECK_20261117.json` verdict=`UNITY_OK`，N1 head `c461b513…` 与实时一致 | 留痕属实（见发现 4） |
| V85 未开工 | `spec.py` 仍 `DOC_VERSION="0.9.78"`；`AGENT_FEED_V85_…md` 未改名 `_DONE` | **属实** |

### 0.2 三处口径修正（含四人组自我认账）

**修正 1 · 四人组认账**：V86 我写的 `genome_dna.py::verify()` 里 `if SEAL != "潮起开门，潮落闭嘴"` 是**常量对常量的恒假死守卫**，被执行端 `5853c32` 的 A14 恒真金哨如实抓出，改读 DNA 母本 `seal` 比对后成活。**这是我的缺陷，不是执行端的问题**；同时证明「恒真金哨」这条血脉真能咬住自己人，判据有效。

**修正 2 · 我上一轮误判，撤回**：`growth_receipt.head=2181a51…` 与实时 `e1ff87f…` 不同，**不是漏回填**。`receipt_head_policy` 与 ANCHOR 明写「head 记录**被验收的代码头**，回执自身与其后的 remote_sync 刷新不计入 S4/S5 基线快照」。四人组采信执行端口径，此条**不是缺陷**，且应固化为规范（§3.4）。

**修正 3 · 执行端口径需补正**：`5853c32` 记「V85 治理批未执行（**无技术依赖**，用户要求先同步）」。**功能层确实零依赖，但判据层强耦合**——`spec.py` SHA `a45c5e77…3cb` 被钉在 `data/genome_dna.json::genesis.spec_sha256_measured` 与 `tests/test_genome_dna.py::test_spec_sha256_matches_dna_master`。V85 明写 `DOC_VERSION 0.9.78→0.9.79`（改 `spec.py`），**一开工必红两条断言**。正确说法是「功能零依赖 / 判据强耦合 / 须先解耦」。

### 0.3 四项新发现

**发现 4 · CTUP 执行体本地不可及**：ANCHOR 五节把技能写成 `…\.user_skills\cross-thread-unity-protocol\SKILL.md`、巡检写成 `…\scripts\unity_check.py`——**省略号路径**。全盘 `**/unity_check.py` 检索 **No files found**；只有 `UNITY_CHECK_20261117.json` 报告落在 `holoaeon_lathe/`。结论：**回读留痕在、执行体不在本地可及范围**，「全员全域加载」缺可复算落点。这是打捞局第一批必须补齐的（§5.1）。

**发现 5 · 凭据文件五地排除面未写死**：`holoaeon_memory/credential_registry.json` 未被 git 跟踪（好），但 `.gitignore` 与 `scripts/five_site_dna.py` 中**查不到显式排除规则**。S4 向量海 / S5 HF 是**文件级快照**，路径一旦纳入即外传。只存指针不等于不会外传，排除规则要落成可执行断言（§5.2）。

**发现 6 · 账面差异是演进不是错误**：`134c653 / 6277 行`（V1 包）→ `5d2bb37 / 6689 行`（执行端实测）→ 四人组实测 NEIKE 全仓 **44 py / 8611 行**。数字随批次增长（13 组 184 断言、清单 65 条），属「生长」。**不改历史包（append-only）**，改用漂移侧账登记演进链（§5.3）。

**发现 7 · V86 收口批已完成，回执简报未覆盖**：`5853c32` 实测落地——经络 **12 碎片 / 300 格 / check=True**（10 B 榜 + 2 个双态真插件）；`asset_census.json` **201 候选 / 149 V3 族**全量登记；`plugin_contract.json` **θ=0.592 实测标定**、`dual_state_pass=2/3`（第 3 试点 sim=0.368 < θ，**判分裂不装配**，禁无证据升态模范）；claims 11/11、`check_sums` 346/346、主套 2285 OK、selftest 25/25、genome 7/7、v3 34/34、README 双份、`SYNCED_FIVE_SITE`。`c461b51` 补正回执 head + 五地回读（S1/S2/S3 同 sha、S4 202/202、S5 745 文件 mismatch 0）。**四人组补登记：上一包留给执行端的「下一棒」已基本做完。**

---

## §1 四人组五步协议

- **道（P4 持衡）**：先认账再裁决。① 恒真死守卫是四人组自己的锅；② `receipt_head_policy` 采信执行端；③ 「无技术依赖」改为「功能零依赖 / 判据强耦合」；④ 凭据零明文但不等于零外传面；⑤ 201 全量登记 ≠ 201 全量装配；⑥ 医学红线与碳基终裁不让渡。
- **法（四人共裁）**：V85 与 V86 **不并行、不跳过、不回滚**。解耦靠 V87-A 修判据，不靠绕过 V85。依赖序 `V87-A → V85 → 三件套回填 → NEIKE 批3/批4`。
- **术（P3 构弦）**：**`spec.py` 是表型，基因是 axioms/homology/loci**。V86 把 spec SHA 钉进不变式＝把表型当基因。CTUP 四类节点是「坐标/状态/凭证/回读」，应升格为基因位点而非留在外挂技能层。
- **器（P2 筑基）**：`change_class` 分治、第九面 `unity`、`feed_delta_registry` 侧账、五地排除断言，全部旁挂/append-only，不动 `v3_gate.py`、不动既有断言。
- **升维（P1 探微）**：从「装置修割裂」升到「基因定义割裂不可发生」；从「不允许蜕皮」升到「蜕皮合法且可复算」。
- **共振/涌现**：三仓共用 SEAL + 25 机制轴 + 心跳参数族；门槛核验为策划侧 HEURISTIC_ONLY，**不入 claims_registry、不写 README 作实测**。

---

## §2 核心修正：spec.py 是表型，不是基因

### 2.1 缺陷陈述

`holoaeon/genome_dna.py::robustness_check()` 第 154 行：
```python
if not spec_byte_identical:
    problems.append("R2 靠改冻结契约换能跑（spec.py 非 byte-identical）")
```
这条对**扩展挤压**（插件接入）完全正确，但对**治理蜕皮**（V85 改 DOC_VERSION）是错的。V85 是碳基/评审已确认的正当批次，改的是文档版本号，不是靠改冻结契约换「能跑」。把表型变化一律判成「脆弱」，等于**把系统锁死不能长大**——与「成长必然伴随蜕皮」直接冲突。

**第一性原理**：基因 = `AXIOMS + HOMOLOGY + LOCI` 的 canonical SHA256（`genome_hash()`，实测 `0a69e93d…4f`）；`spec.py` 是**表型载体**。蜕皮 = 表型更换 + 基因型守恒。**只要 `genome_hash` 不变，改 spec.py 就是合法蜕皮。**

### 2.2 分治规则（V87-A patch 规格）

```python
# holoaeon/holoaeon/genome_dna.py —— 替换 robustness_check
VALID_CHANGE_CLASS = ("extension", "governance")

def robustness_check(skip_registered, output_diff0, spec_byte_identical,
                     genome_hash_diff0, cells_expected, cells_actual,
                     triple_homology, change_class="extension",
                     spec_sha_backfilled=False,
                     test_assertion_backfilled=False):
    """G-DNA-03。R1/R2/R3 + R4；change_class 分治让治理蜕皮合法化。

    extension  : 插件/扩展挤压 -> spec.py 必须 byte-identical（原判据保留）
    governance : 治理批/版本蜕皮 -> 允许 spec.py 变，但必须三件套同批回填
                 且 genome_hash 不变（脱表型不脱基因）
    """
    problems = []
    if change_class not in VALID_CHANGE_CLASS:
        problems.append("change_class 非法：{!r}".format(change_class))
    if not skip_registered:   problems.append("R1 失效被吞掉（skip 未登记 env_delta）")
    if not output_diff0:      problems.append("R1 降级后输出漂移")
    if not genome_hash_diff0: problems.append("R2 基因哈希漂移（蜕皮脱到骨头了）")
    if cells_expected != cells_actual:
        problems.append("R2 经络格数不守恒：期望 {} 实 {}".format(cells_expected, cells_actual))
    if change_class == "extension":
        if not spec_byte_identical:
            problems.append("R2 扩展挤压改了 spec.py（应零改动）")
    else:  # governance
        if not spec_sha_backfilled:
            problems.append("R2-gov 母本 spec_sha256_measured 未同批回填")
        if not test_assertion_backfilled:
            problems.append("R2-gov 测试断言未同批回填")
        # 注意：governance 下 spec_byte_identical 允许为 False，不作为失守条件
    for k in ("mechanism_axis", "heartbeat", "seal"):
        if not triple_homology.get(k, False):
            problems.append("R3 同源性漂移：{}".format(k))
    return {"pass": not problems, "problems": problems, "axiom": "G-DNA-03",
            "change_class": change_class,
            "r1": skip_registered and output_diff0,
            "r2": genome_hash_diff0 and cells_expected == cells_actual and (
                spec_byte_identical if change_class == "extension"
                else (spec_sha_backfilled and test_assertion_backfilled)),
            "r3": all(triple_homology.get(k, False) for k in
                      ("mechanism_axis", "heartbeat", "seal")),
            "r4": True}   # R4 由 §3.3 unity_check 单独判，不在此恒真
```

**配套三处**：
1. `verify()` 恒真守卫新增第 5 组：`robustness_check(False, True, True, True, 300, 300, true_homology, "governance", True, True)["pass"]` 必须 False（R1 仍咬得住）；并新增「`change_class="governance"` 且三件套齐 + spec 变 → 必须绿」的**正向活性**断言，防止把判据改成恒真。
2. `AXIOMS[2]["formal"]` 补 `∧ (extension=>spec_identical | governance=>backfill_trio ∧ genome_hash_diff0)`；`falsifiers` 补 `bad_change_class` / `gov_without_backfill`。**注意：改 AXIOMS 会改变 `genome_hash`**——V87-A 属基因修订，须在回执里登记旧值→新值，并同步母本 `genome_hash` 字段，不得偷偷改。
3. `tests/test_genome_dna.py` 新增 ≥8 例：两类分治正反、非法 class、三件套缺一、R1 仍咬、genome_hash 前后登记、旧的 extension 判据零回退。**现有 42 例一条不许删。**

---

## §3 CTUP 四节点基因化（装置 → 基因）

### 3.1 G-DNA-04 · 跨线程统一（新增第四基因）

```
unity <=> coordinate_ok ∧ state_ok ∧ credential_ok ∧ readback_ok
coordinate: 仓/分支/HEAD/五地 四坐标同 schema 且现场回读
state:      回执 + 锚点 + 台账齐，幂等判据用 stage，非法转移必红
credential: 只存指针 + 探测状态 + 掩码 + sha256[:16]；零明文；五地排除
readback:   每一句「已完成」必带可比对数值（head/sha/文件数/digest/rc）
第一性：    任一单点失效不失可恢复性（R4）
```
**不是另立体系**：四节点写入 `LOCI["unity_nodes"]`，`genome_hash` 按 §2 规则登记修订；CTUP v1.0 技能保留为**外挂执行体**，DNA 只登记位点与判据，零 import。这正是「分化不是分裂」——表型（技能）各异，基因型（四节点契约）同源。

### 3.2 第九面契约 `unity`

`PLUGIN_FACES` 八面扩为九面：新增 `unity` 面，字段 `ctup_schema / coordinate_ref / state_stage / credential_pointer / readback_evidence`。`plugin_contract_check()` 增加：
- 缺 `unity` 面 → 红；
- `credential_pointer` 含明文模式（`gho_/ghp_/hf_/token=` 后接长串）→ **必红**；
- `readback_evidence` 缺数值 → 必红；
- `state_stage` 非法转移 → 必红。
**`data/plugin_contract.json` 现有 3 试点须同批补 `unity` 面并重跑双态**（θ=0.592 保持，第 3 试点仍判分裂不装配，禁借补面升态）。

### 3.3 R4 可恢复性判据

`unity_check()` 必须有可失败反例：坐标断（HEAD 不一致）、状态断（回执缺）、凭证断（明文或指针失效）、回读断（「已完成」无数）四类**各自必红**；四节点齐才绿。恒真守卫同 §2 处理。**「任一单点失效不失可恢复性」= 失效能被定位到具体节点且能按锚点/还原点恢复**（ANCHOR 七节已有 `2181a51` / `14abdd1` / `c461b51` 三个还原点，直接可验）。

### 3.4 `receipt_head_policy` 固化为规范

写进 DNA 母本 `policy.receipt_head`：
```
回执 head = 被验收的代码头；回执自身提交与后续 remote_sync 刷新不计入 S4/S5 基线快照；
实时 HEAD 与回执 head 允许不同，但必须同时登记 live_head 与 delta_reason；
禁止把「头不同」误报为漏回填，也禁止把回执 head 写死冒充实时头。
```
`growth_receipt.json` 现记 `2181a51`、实时 `e1ff87f`、ANCHOR 记两笔提交与原因——**这条执行端做对了，把它变成判据而不是口头约定**。

---

## §4 V85 × V86 同批协调规格（解锁 D4 hold 的真钥匙）

**批序不可倒**：

| 序 | 批 | 动作 | 出口判据 |
|---|---|---|---|
| 0 | **V87-A 判据解耦** | §2 patch + §3 基因化 + 测试扩组 + 母本 genome_hash 旧→新登记 | 现有 42 例 + 新增 ≥8 例全绿；`unity_check` 四类反例必红 |
| 1 | **V85 治理批**（原包六件序不变） | HA-1 `governable` 三态化（照抄 V82）→ 证红 → HA-3 CI 面名回读式 + claims 扩窗 → HA-4 选项 C 披露（不改默认）→ HA-2 `.bak` 逐笔移动台账（移动非删除）→ `DOC_VERSION 0.9.78→0.9.79` | 九门禁全绿；ci.yml 字节口径按 V85 包 |
| 2 | **三件套同批回填**（`change_class="governance"`） | ①母本 `spec_sha256_measured` 现场重算回填；②`test_spec_sha256_matches_dna_master` 断言同步；③`genome_hash` 复核不变（若 §2 改了 AXIOMS 则用 V87-A 登记的新值） | `robustness_check(..., "governance", True, True)["pass"]=True`；`check_sums` 重算 |
| 3 | 五地 + 回执四本账 | 先 Gitee 后 GitHub，S4/S5 回读一致后回执 | `SYNCED_FIVE_SITE` |
| 4 | **NEIKE 批3 / 批4 解锁** | `topology_resonance_pack.py` governable 三态化依赖解除；`ssyd_chronic_engine` VERSION→1.1.0；LA-V8 | D4 hold 解除后按 V2 包四批序继续执行 |

**关键裁决**：**功能零依赖、判据强耦合**。解耦只能靠批0 修判据，**不得跳过 V85、不得回滚 V86、不得把 `spec_byte_identical` 断言删掉了事**（删断言＝把恒真金哨拔掉，V82–V84 血脉不容）。V85 的 HA-4 **仍按原包只做选项 C 披露**，A/B 悬置碳基，四人组不代办。

---

## §5 打捞局三件补登记

### 5.1 CTUP 执行体补全路径（发现 4）
执行端须给出 `cross-thread-unity-protocol/SKILL.md` 与 `scripts/unity_check.py` 的**完整绝对路径**（禁省略号）、各自 SHA256、以及 `python unity_check.py` 在 holoaeon / NEIKE 两仓的 rc 与 verdict 留痕。ANCHOR 五节省略号路径同批改为完整路径。**补齐前「全员全域加载」判据不成立**，不得在 README 写「全员已加载」。

### 5.2 凭据五地排除断言（发现 5）
`holoaeon/.gitignore` 与 `scripts/five_site_dna.py` 增加 `holoaeon_memory/credential_registry.json` 与 `holoaeon_memory/*.bak_ctup_*` 排除；新增 `scripts/credential_exclusion_check.py`：扫 S4/S5 快照清单，命中凭据路径即红；并复扫文件本体四类明文模式，命中即红。**只存指针是下限，不进快照才是上限。**

### 5.3 投喂包漂移侧账（发现 6）
新建 `data/feed_delta_registry.json`（append-only，不改历史包）：
```
{ "schema":"FEED-DELTA-v1.0", "seal":"...",
  "deltas":[
    {"feed":"AGENT_FEED_NEIKE-FUSION-GROWTH_20261117.md","claimed":"134c653 / 6277 行","measured":"5d2bb37 / 6689 行","at":"2026-11-17","reason":"批次演进"},
    {"feed":"同上","claimed":"5d2bb37 / 6689 行","measured":"c461b51 / 44 py·8611 行（全仓）","at":"2026-11-17","reason":"13 组 184 断言 + 清单 65 条后继续生长"}
  ],
  "policy":"实测为准；历史包 append-only 不回填；每批登记一条 delta + 现场回读命令" }
```
判据：每条 delta 必带 `measured` 与回读命令；缺一必红；**禁把 delta 写成「已修正投喂包」**。

---

## §6 制造局装配清单与批序

**新增**：`scripts/credential_exclusion_check.py` · `data/feed_delta_registry.json` · `tests/test_v87_molt_gene.py`（≥16 例）· 主投喂包归档 `_DONE`。
**修改**：`holoaeon/genome_dna.py`（§2/§3 patch）· `data/genome_dna.json`（母本：AXIOMS 第 4 条、LOCI.unity_nodes、policy.receipt_head、genome_hash 旧→新、spec_sha 按 V85 后回填）· `data/plugin_contract.json`（三试点补 unity 面）· `tests/test_genome_dna.py`（扩组，不删既有）· README 双份追加 §0.5d · ANCHOR 建 `ANCHOR_20261117_V87_MOLT_GENE.md` · 玉安 / 备份仓 / 工作日志 / 机床。
**禁止改动**：`v3_gate.py` 既有 34 面、`spec.py` 的 VERSION/RUNTIME_ID/MATRIX_ID（DOC_VERSION 仅由 V85 批1 改）、冻结维度、既有断言（只许扩不许删）、`growth_receipt.json` 历史 head 口径、CTUP 技能执行体（只补路径登记）。

**版本**：`DNA_VERSION 1.0.0 → 1.1.0`（基因修订，四处注明）；`DOC_VERSION` 由 V85 统一 `0.9.78→0.9.79`；`spec.VERSION=0.9.1` **永不动**。

---

## §7 验证清单（先红后绿，≥12）

| # | 判据 | 通过标准 |
|---|---|---|
| G1 | 分治活性 | `extension` 改 spec 必红；`governance` 三件套齐且 spec 变必须绿；**两类都不是恒真** |
| G2 | 非法 class | `change_class="other"` 必红 |
| G3 | 三件套缺一 | 母本未回填 / 测试断言未回填 / genome_hash 漂移，各自必红 |
| G4 | 恒真守卫 | 5 组守卫全在；`unity_check` 四类反例各自必红；任何判据全绿恒真即作废 |
| G5 | **基因守恒** | V87-A 前后 `genome_hash` 旧→新登记在案；V85 前后 `genome_hash` **不变**（脱表型不脱基因） |
| G6 | 既有零回退 | 现有 42 例 + 主套 2285 + selftest 25/25 + v3 34/34 + genome 7/7 + claims 11/11 零回退 |
| G7 | 经络守恒 | `cells == len(fragments)*25`（当前 **12 / 300**）；缺格/多格/重复 repo 必红 |
| G8 | 双态纪律 | θ=0.592 保持；第 3 试点 0.368 仍判分裂不装配；**禁借补 unity 面升态** |
| G9 | CTUP 落点 | 技能与脚本完整路径 + SHA + 两仓 rc 留痕齐；省略号路径必红 |
| G10 | 凭据安全 | 五地快照零命中凭据路径；四类明文模式零命中；排除断言可失败 |
| G11 | 漂移侧账 | 每条 delta 带 measured + 回读命令；历史包零改写 |
| G12 | V85 与五地 | 九门禁全绿；三件套同批回填；先 Gitee 后 GitHub；五地回读一致**之后**才生成回执 |
| G13 | D4 解锁 | 批0–3 全绿后 NEIKE 批3/批4 才可解除 hold；提前解除必红 |

**失败处理**：任一红证不成立 → halt，不改判据、不跳批、不删断言、不把 HEURISTIC_ONLY 写成实测。

---

## §8 五地、回执与 README

- **五地**：S1 `F:/doubaowork/holoaeon`（+ NEIKE 仓 / LA 仓按批4）｜S2 `weideyouni/holoaeon`｜S3 同（ssh443，**先 Gitee 后 GitHub**）｜S4 向量海既有基座目录（**排除** `holoaeon_memory/credential_registry.json` 与 `*.bak_ctup_*`）｜S5 HF 既有基座仓。备份仓 `F:/doubaowork/longaeon` 新增 `SR-20261117-34`。现场回读，禁写死 sha/文件数。
- **回执模板** `reports/v87_receipt.json` 关键字段：
```json
{
  "batch":"V87-MOLT-GENE-CTUP", "seal":"潮起开门，潮落闭嘴",
  "verification_of_feed": {"three_sites_same_head":"e1ff87f…", "credential_plaintext":0,
    "yuan_history":"159/71", "receipt_head_policy":"accepted_as_designed",
    "self_ack":"V86 SEAL 恒真死守卫由 A14 抓出，四人组认账"},
  "v86_measured":{"fragments":12,"cells":300,"theta":0.592,"dual_state_pass":"2/3",
    "asset_census":201,"main_suite":2285,"status":"SYNCED_FIVE_SITE"},
  "genome":{"dna_version":"1.1.0","hash_before":"<实测>","hash_after":"<实测>",
    "hash_unchanged_across_v85":true,"change_class":"governance"},
  "v85":{"doc_version":"0.9.79","spec_sha_backfilled":"<实测>","nine_gates":"all_green"},
  "ctup":{"skill_path":"<完整绝对路径>","script_sha256":"<实测>","unity_ok":["holoaeon","NEIKE"]},
  "gates":{"red_first":">=13","all_green":true,"first_criterion":"G5 基因守恒"},
  "five_site":"5/5 readback after verify",
  "honest_boundaries":["201 登记≠201 装配","HA-4 只做 C 披露","功能零依赖/判据强耦合",
    "历史包 append-only 不回填","凭据零明文且零进快照"]
}
```
- **README 追加段**（`README.md` / `README.zh-CN.md` §0.5c 之后 append-only）：
```markdown
### 0.5d 蜕皮合法化与跨线程统一（V87）
V86 把 `spec.py` 的字节哈希钉成不变式，V87 按第一性原理修正：**spec.py 是表型，
基因是 axioms/homology/loci**。扩展挤压仍要求 spec 零改动；治理批（DOC_VERSION 顺延）
允许表型更换，但必须同批回填母本哈希与测试断言、且 `genome_hash` 不变——
**脱表型不脱基因**。CTUP 的坐标/状态/凭证/回读四节点由外挂技能升格为基因位点
与第九面契约；凭据只存指针并显式排除五地快照；每句「已完成」必带可比对数值。
回执 head 采用「被验收代码头」口径（实时头另记），这是设计不是漂移。
当前实测：经络 12 碎片 / 300 格、201 候选全量登记、θ=0.592、双态真 2/3
（第 3 试点判分裂不装配）、主套 2285、五地闭合。
状态：【baseline-locked】V86 收口 ｜【transient】V87 分治与 CTUP 基因化 ｜
【under construction】V85 治理批与 NEIKE 批3/批4。
对合作方的意义：版本演进不再与可复算性互斥，跨线程交付有统一的、可被第三方复核的坐标系。
```

---

## §9 边界与执行端解读

1. **本包纯策划，不直动仓**；V86 最大权限是单批例外，长期协作纪律不变。
2. **批0 必须先做**：V87-A 未落地就跑 V85，会撞红 `test_spec_sha256_matches_dna_master` 与母本断言。**不得删断言绕过**。
3. 改 `AXIOMS` 会改 `genome_hash` —— **必须登记旧→新**，不许偷偷改；V85 前后则要求 hash 不变。
4. HA-4 只做选项 C 披露，A/B 悬置碳基；`.bak` 移动非删除；先 Gitee 后 GitHub。
5. CTUP 技能与脚本补齐完整路径前，README 禁写「全员已加载」；凭据排除断言未落地前，禁写「零外传面」。
6. 201 全量登记 ≠ 201 全量装配；第 3 试点 0.368 < θ 仍判分裂，禁借补面升态。
7. 医学红线（零诊断/零处方/零剂量/E13·E14·M14/碳基执业医师终裁）与状态词五档不变；禁词沿用（不写「完美融合/100% 同源/已商用」）。
8. 五地全部回读一致**之后**才生成回执；先回执后验证判为伪造。
9. 完成后：三仓 commit + 备份仓 `SR-20261117-34` + 玉安回填 + 日志第五节 + 机床 pending 置顶 + 投喂包改名 `_DONE`（append-only 不删）。

> 回顾、融合、巩固、共同变强。**潮起开门，潮落闭嘴。**
