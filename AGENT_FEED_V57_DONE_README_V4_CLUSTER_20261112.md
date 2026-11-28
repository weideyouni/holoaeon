# AGENT_FEED_V57 · README 工程宣言 V4（集群连通篇）投喂包（READM-V4 · 文档批次）

> 潮起开门，潮落闭嘴

## 0. 批次头部

| 项 | 值 |
|---|---|
| 批次名 | V57-README-V4-CLUSTER |
| 产出日期 | 2026-11-12 |
| 素材源 | 碳基投喂两份设计理念包（V3·18仓升级工程包 + LINK-01 全息连通包）——融合进本项目 README，生成"可更新的 README" |
| 批次性质 | **文档批次（零代码变更）**——仿 V39 先例：不改模块/不动维度/不加 ring；只插 README 双语章节 |
| 基线 HEAD | V56 收口态（执行顺序：**须 V56 落盘提交收口后执行本包**——V56 实验田已逐字节落盘 02dc803bd445219d/6c8dd6897043f128，README/spec 工作区已至 DOC 0.9.50 态） |
| DOC 顺延 | 0.9.50 → 0.9.51（文档批惯例同 V39） |
| 交付物 | 2 块插入章节：README.zh-CN.md 中文「仓集群」节（61 行）+ README.md 英文 "The C18 Repository Cluster" 节（91 行）——**插块式最小侵入：不覆盖 README 任何既有行** |
| 实验田实测 | 插入演练双语成稿（zh 1275→1336 行/en 1786→1877 行）+两模块 CLI 回读命令实跑核验（c18_cluster probe 输出 mean_similarity=0.0603/continuity_gate gates 输出 G0 PASS+G2-G7 WAIT）+集群建成事实对账（v55_receipt.json github_create 18/18 ls-remote） |

## 1. 四人组裁决（先策划论证——知己知彼实录）

**道（P4）**：碳基指令的本质不是"把两份蓝图抄进 README"，而是**把设计理念凝成工程宣言**。第一性原理：素材两包（V3+LINK-01）的机制面已在 V55/V56 扬弃落仓（c18_cluster ring19/continuity_gate ring20），集群本体已真实建成（GitHub 18 仓 18/18 ls-remote 核验）——README 该写的不是纸面蓝图，是**理念→落地态的诚实对账**。README 的既有公理（A4 仿真≠证明/A1 每个数字都能复算/三级证据标注）与素材精神同构：写成"已落地/口径在案/待产"三档，正是既有 measured/simulated/untested 文化的集群篇版。

**法（四人合议·扬弃清单）**：
- 弃①：素材 20 项交付清单/20 步次序/78 梅塔特隆边/108641 索引/每仓 20 项瀑布——维持 V55 裁决（纸面蓝图不复述；数字挪用不诚实，README 显式声明弃因留痕）。
- 弃②：整 README 重写——3061 行全量替换漂移风险高（README 是执行端在管的活文件，数字随批次更新）；**插块式最小侵入**：只加章节不覆盖任何行。
- 弃③：工期/工时承诺（工程节拍以批次为准）。
- 取①：三件套叙事（结构→连通→贯续）+落地态对账表——每件"理念一句话/落地态/承载"三列如实。
- 取②：18 仓一览表（编号/仓名/领域/主相位/第一性问题）——素材第三节 18 仓简介压缩成表，编号与 c18_cluster.C18_NUMBERING 完全一致。
- 取③：五行相位分布+耦合系数+有向增益档（结构性常量——c18_cluster 在仓口径，回读）。
- 取④：边 Schema 四类边+12 必填+三硬约束（已落地）。
- 取⑤：诚实边界节（五层栈/传播四步/O1-O5 待后续批次——G2-G7 诚实 WAIT 口径与 V56 门禁三态一致）。
- 取⑥："可更新"设计——本节**不写死任何实测数字**，一切动态口径给回读命令（c18_cluster probe/continuity_gate gates/ls-remote/回执字段指针）；集群状态随批次节拍更新由"当前工程状态"节既有惯例承载，本节只放结构常量。

**术（P3）**：插块式双锚点——zh 插在「## 七、愿景与路线」之前（六、先进性之后，叙事顺序：现状先进性→集群事实→愿景路线）；en 插在「## 当前工程状态」之前。插入后各留 `---` 分隔。零数字断言入闸模式（徽章/工程验收行/门禁行/清单条数/宣言头/对照表——六项 claims 闸对账模式行一个都不新增）。

**器（P2）**：执行步骤给逐字插入指令（python replace 锚点字符串）+五步验证链（锚存在/插入/claims 闸/CLI 回读/回执）；回执 JSON 模板给文档批专属字段（插入锚行号/闸 VERDICT/两块 sha16）。

**升维（P1）**：**README 第一次有了集群的自述权——不是宣传 19 个仓，而是把"一个机制的正交投影"写成可回读的工程事实；蓝图进了 README，但以落地对账的形态，且每一句都能用命令复算。**（与 A1 公理"每个数字都能复算"同构：理念句也能复算。）

## 2. 交付物清单（逐字节 SHA256 前 16 位对账表）

| # | 文件 | 字节数 | 行数 | sha16 | 块 |
|---|---|---|---|---|---|
| 1 | README.zh-CN.md 新增「仓集群」节 | 5897 | 61 | f309884c331572c2 | A |
| 2 | README.md 新增 "The C18 Repository Cluster" 节 | 6737 | 91 | 166116bd85c58f14 | B |

落盘纪律：两块**整段插入**（逐字节），不改 README 既有任何行；插入位置见第 4 节执行步骤。对账基准=围栏内全文+末尾一个规范换行（提取法：四反引号围栏内容+'
'）。

## 3. 红线对账表（本批不做什么）

- **零代码变更**：不新增/不修改任何 .py（V56 之后无新 ring；文档批次惯例同 V39）。
- 不覆盖 README 既有行（插块式——徽章/门禁行/对照表/巨表全部原样）。
- 不动 VERSION=0.9.1/layers=8/PACK_ORDER=9/EXTRA_PACK_ORDER=19 冻结维度（仅 spec.py DOC_VERSION → 0.9.51 由执行端按惯例改）。
- 不新增任何 claims 闸对账模式行（六项闸模式零新增——readme_claims_check 对账项不受影响）。
- 不写死实测数字（集群状态/分化度/HEAD 一律回读命令或回执指针）。
- 不虚报未落地机制（五层栈/传播四步/O1-O5 显式"待后续批次"）。
- 不复述 78 边/108641/每仓 20 项瀑布（显式弃因留痕于诚实边界节）。
- 执行顺序红线：**V56 收口提交前不得执行本包**（README 基线须为 V56 收口态）。

## 4. 执行步骤

1. 前置核验：`git log -1 --format=%s` 应为 V56 收口态（V56 主批+回执）；若 V56 尚未提交，先完成 V56 再执行本包。
2. 锚点核验：中文侧 `grep -n "^## 七、愿景与路线" README.zh-CN.md` 命中；英文侧 `grep -n "^## 当前工程状态" README.md` 命中。
3. 插入块 A：在 zh 锚行之前插入块 A 全文+空行 `---`+空行（python 逐字 replace：锚字符串 = `## 七、愿景与路线（方向声明，不计入已兑现能力）`，替换为 `块A+\n---\n\n+锚`）。
4. 插入块 B：在 en 锚行之前插入块 B 全文+空行 `---`+空行（锚字符串 = `## 当前工程状态（2026-11-05）`；若该行日期已随批次更新为其他日期，则以 `^## 当前工程状态` 前缀 grep 定位节首行作锚）。
5. 验证链五步：
   a. `grep -c "仓集群" README.zh-CN.md` ≥3 且 `grep -c "C18 Repository Cluster" README.md` ≥1；
   b. `python F:\doubaowork\holoaeon_lathe\readme_claims_check.py` → VERDICT PASS（mismatch=0）；
   c. `python -m holoaeon.c18_cluster probe` 正常输出（cang_count=18/matrix_size=19/mean_similarity 实测值）；
   d. `python -m holoaeon.continuity_gate gates` 输出 G0-G7 三态；
   e. spec.py DOC_VERSION → 0.9.51（文档批惯例）。
6. 回执 JSON → reports/v57_receipt.json（模板见第 6 节）。

## 5. 代码块

### 块 A · README.zh-CN.md 新增「仓集群」节（sha16=f309884c331572c2，整段插入）

````markdown
## 仓集群（C01–C18 + N19 · 结构 → 连通 → 贯续三件套）

> 设计理念源 = 仓集群三件套投喂（结构包 · 连通包 · 贯续包）四人组第一性原理扬弃；
> 落地态如实标注：**已落地 / 口径在案 / 待产** 三档，不虚报。本节不写死任何实测数字
> ——集群存在性与健康度一律回读：`python -m holoaeon.c18_cluster probe` ｜ GitHub 侧
> `git ls-remote https://github.com/weideyouni/holoaeon-cXX-... refs/heads/main` 逐仓核验。

**一句话**：HoloAeon 本仓是第 19 号仓（N19，土相归零基座，唯一全局观测者）；仓集群 =
18 个同构域仓 + N19 基座。它不是 19 份拷贝，是**一个机制的正交投影**——18 仓共享 N19
的全部机制（心跳 / 总线 / 张量 / 闸门 / 契约），各自承载一个生命领域的第一性问题。

### 三件套 · 落地态对账

| 件 | 理念一句话 | 落地态 | 承载 |
|---|---|---|---|
| 结构（V3） | 仓怎么建、编号怎么定、形状长什么样 | **已落地** | `holoaeon/c18_cluster.py`（ring19）：18 仓注册表 + 五行相位 + 边 Schema + 19×19 耦合矩阵；GitHub 18 仓已建成并逐仓 `ls-remote` 核验 |
| 连通（LINK-01） | 仓与仓怎么连、怎么一起进化 | **部分落地** | 相位生克 / 四类合法边 / 12 必填字段 / ttl·decay·rollback 硬约束在案；五层连接栈 / 事件传播四步 / 共演化算子 O1–O5 **待后续批次** |
| 贯续（CONT-01） | 有机体只能一次一次长出来 | **已落地** | `holoaeon/continuity_gate.py`（ring20）：三贯续轴（时间 / 结构 / 证据）+ B1–B10 断裂点 + G0–G7 门禁三态（未落地诚实 WAIT） |

### 18 仓一览（编号固定不可变更）

每仓 = 领域第一性问题 + 自组织机制 + 双系统分工（神龟=保存/基线/快照；神马=推演/生成/跃迁）。

| 编号 | 仓名 | 领域 | 主相位 | 第一性问题 |
|---|---|---|---|---|
| C01 | holoaeon-c01-source | 本源 | 土 | 我是谁、如何归零 |
| C02 | holoaeon-c02-body | 身体 | 水 | 身体如何被感知与调节 |
| C03 | holoaeon-c03-meridian | 经络 | 木（传导枢纽） | 信息如何传导、阻塞如何发现 |
| C04 | holoaeon-c04-family | 家庭 | 土 | 亲缘如何影响个体稳态 |
| C05 | holoaeon-c05-education | 教育 | 木 | 知识如何内化与转化 |
| C06 | holoaeon-c06-career | 职业 | 火 | 能力如何发展与变现 |
| C07 | holoaeon-c07-wealth | 财富 | 金 | 资源如何流动与配置 |
| C08 | holoaeon-c08-creation | 创造 | 木 | 创造如何被激发与沉淀 |
| C09 | holoaeon-c09-relation | 关系 | 火 | 人际网络如何演化 |
| C10 | holoaeon-c10-emotion | 情感 | 火 | 情绪如何被识别与转化 |
| C11 | holoaeon-c11-meaning | 意义 | 火生土（意义枢纽） | 这件事对我意味着什么 |
| C12 | holoaeon-c12-space | 空间 | 土 | 环境如何影响身心 |
| C13 | holoaeon-c13-time | 时间 | 水 | 节律与历史如何影响当下 |
| C14 | holoaeon-c14-skill | 技艺 | 金 | 技能如何被掌握与复用 |
| C15 | holoaeon-c15-risk | 风险 | 水 | 创伤与风险如何识别修复 |
| C16 | holoaeon-c16-spirit | 灵性 | 木 | 修行与觉悟如何被理解 |
| C17 | holoaeon-c17-society | 社会 | 金 | 个体如何与制度文化互动 |
| C18 | holoaeon-c18-cosmos | 宇宙 | 总枢（全息镜像根） | 个体如何理解宏观秩序 |
| N19 | holoaeon | 基座 | 土（归零 · 全相位） | 唯一土相归零基座，只扩展不重构 |

主相位分布（结构性常量）：木 3 · 火 3 · 土 3 · 金 3 · 水 3，另传导 / 意义 / 总枢三枢纽跨相位专职连接——19 节点全覆盖无遗漏。仓间作用按五行生克给确定性路由系数（相生 0.8 / 同气 0.6 / 相克 0.4 / 枢纽 1.0，N19 行全连 1.0），有向增益档（相生 1.2 / 被生 1.2 / 同气 1.0 / 相克 0.6 / 反克 0.3）预留给事件传播。

### 边 Schema（连通的最小单元 · 已落地口径）

跨仓连接只走**四类合法边**：`skeleton`（骨架 · 建仓时固定）/ `resonance`（共振 · 心跳激活）/ `semantic`（语义 · 路由建立）/ `event`（事件 · 瞬时一次性）。每条边 12 必填字段（`edge_id / source / target / edge_type / layer / phase_relation / resonance_strength / turtle_state / horse_state / ttl_ticks / decay_rate / rollback_token`），三条硬约束：`ttl_ticks ≥ 12`、`decay_rate ∈ (0,1)`、`rollback_token` 非空——**连接可衰减、可断开、可回滚，永不假设永久连接**。逐条校验：`python -m holoaeon.c18_cluster probe`。

### 诚实边界（本集群篇不虚报什么）

- **五层连接栈**（骨架 / 共振 / 传导 / 语义 / 协作场）、**事件传播四步**（增益 / 衰减 / 阻塞 / 终止）、**共演化算子 O1–O5**（相位耦合 / 梯度传递 / 基因漂移 / 差异选择 / 全息镜像）：口径在本节与投喂包在案，**代码待后续连通批次**——G2–G7 门禁对此诚实 WAIT（`python -m holoaeon.continuity_gate gates` 回读）。
- 素材原文的「78 梅塔特隆主干边 / 108641 共振带索引」未采用：前者未经实测几何，后者在该体系语境中是「当前语言模式」数字而非共振带索引——**挪用数字不诚实**，弃（四人组扬弃裁决留痕）。
- 反同质化实测：18 仓领域问题向量两两余弦均值实测达标（同构而不同质——S5 反向指标口径）；当前实测值由 `python -m holoaeon.c18_cluster probe` 回读，不写死。
- 集群骨架（每仓 README + 同构包 + 域闸门 + 测试 + `.gitignore`）逐仓独立可运行；远端建仓为外部不可逆动作——已经碳基确认并由执行端完成（建成回执在 `reports/v55_receipt.json` 的 `github_create` 字段，逐仓 HEAD 可查，`ls-remote` 18/18 核验）。


````
### 块 B · README.md 新增 "The C18 Repository Cluster" 节（sha16=166116bd85c58f14，整段插入）

````markdown
## The C18 Repository Cluster (C01–C18 + N19 · structure → connectivity → continuity)

> Design sources = the cluster trilogy feeds (structure pack · connectivity pack · continuity pack),
> adjudicated by the quartet from first principles. Landing status is stated honestly in three
> tiers — **landed / spec-on-record / not yet built** — with no overstatement. This section
> hardcodes no measured numbers: cluster existence and health are read back via
> `python -m holoaeon.c18_cluster probe`, and each remote repo via
> `git ls-remote https://github.com/weideyouni/holoaeon-cXX-... refs/heads/main`.

**In one sentence**: this repository is Node 19 (N19, the earth-phase zeroing base and the only
global observer); the cluster = 18 isomorphic domain repositories + the N19 base. It is not 19
copies — it is **the orthogonal projection of one mechanism**: the 18 repositories share all of
N19's machinery (heartbeat / bus / tensors / gates / contracts) while each carries the
first-principles question of one life domain.

### Trilogy · landing-status ledger

| Pack | One-line thesis | Status | Carrier |
|---|---|---|---|
| Structure (V3) | how repos are built, numbered, shaped | **landed** | `holoaeon/c18_cluster.py` (ring19): 18-repo registry + five-phase map + edge schema + 19×19 coupling matrix; 18 GitHub repos created and verified repo-by-repo via `ls-remote` |
| Connectivity (LINK-01) | how repos connect and co-evolve | **partially landed** | phase engender/overcome, four legal edge types, 12 required fields, ttl·decay·rollback hard constraints on record; five-layer stack / event-propagation four steps / operators O1–O5 **await future batches** |
| Continuity (CONT-01) | an organism can only grow one step at a time | **landed** | `holoaeon/continuity_gate.py` (ring20): three continuity axes (temporal / structural / evidential) + B1–B10 breakpoint ledger + G0–G7 tri-state gates (honest WAIT for what is not yet built) |

### The 18 repositories (numbering frozen)

Each repo = one domain's first-principles question + self-organization mechanism + dual-system
split (turtle = persist / baseline / snapshots; horse = explore / generate / transitions).

| ID | Repo | Domain | Main phase | First-principles question |
|---|---|---|---|---|
| C01 | holoaeon-c01-source | origin | earth | who am I, how do I zero out |
| C02 | holoaeon-c02-body | body | water | how the body is sensed and regulated |
| C03 | holoaeon-c03-meridian | meridian | wood (conduction hub) | how signals propagate, how blockage is found |
| C04 | holoaeon-c04-family | family | earth | how kinship shapes individual homeostasis |
| C05 | holoaeon-c05-education | education | wood | how knowledge internalizes and converts |
| C06 | holoaeon-c06-career | career | fire | how capability grows and monetizes |
| C07 | holoaeon-c07-wealth | wealth | metal | how resources flow and allocate |
| C08 | holoaeon-c08-creation | creation | wood | how creativity ignites and settles |
| C09 | holoaeon-c09-relation | relation | fire | how social networks evolve |
| C10 | holoaeon-c10-emotion | emotion | fire | how emotion is recognized and transformed |
| C11 | holoaeon-c11-meaning | meaning | fire-into-earth (meaning hub) | what does this mean to me |
| C12 | holoaeon-c12-space | space | earth | how environment shapes body and mind |
| C13 | holoaeon-c13-time | time | water | how rhythm and history act on the present |
| C14 | holoaeon-c14-skill | craft | metal | how skills are mastered and reused |
| C15 | holoaeon-c15-risk | risk | water | how trauma and risk are detected and repaired |
| C16 | holoaeon-c16-spirit | spirit | wood | how practice and awakening are understood |
| C17 | holoaeon-c17-society | society | metal | how the individual meets institutions and culture |
| C18 | holoaeon-c18-cosmos | cosmos | master hub (holo-mirror root) | how the individual reads the macro order |
| N19 | holoaeon | base | earth (zeroing · all phases) | the sole earth-phase zeroing base; extend-only, never refactor |

Main-phase spread (structural constants): wood 3 · fire 3 · earth 3 · metal 3 · water 3, plus
the conduction / meaning / master hubs spanning phases — all 19 nodes covered, none left over.
Inter-repo action follows deterministic five-phase routing (engender 0.8 / same-qi 0.6 /
overcome 0.4 / hub 1.0, N19 row fully connected at 1.0); directed gain tiers (engendered 1.2 /
engendering 1.2 / same-qi 1.0 / overcoming 0.6 / counter-overcome 0.3) are reserved for event
propagation.

### Edge schema (the minimal unit of connectivity · landed)

Cross-repo connections travel only through **four legal edge types**: `skeleton` (fixed at
repo creation) / `resonance` (heartbeat-activated) / `semantic` (route-established) / `event`
(transient, one-shot). Every edge carries 12 required fields (`edge_id / source / target /
edge_type / layer / phase_relation / resonance_strength / turtle_state / horse_state /
ttl_ticks / decay_rate / rollback_token`) under three hard constraints: `ttl_ticks ≥ 12`,
`decay_rate ∈ (0,1)`, `rollback_token` non-empty — **connections decay, can break, can roll
back; permanent links are never assumed**. Validate any edge via
`python -m holoaeon.c18_cluster probe`.

### Honest boundaries (what this cluster section does not overstate)

- **Five-layer stack** (skeleton / resonance / conduction / semantic / collaboration-field),
  **event-propagation four steps** (gain / decay / blockage / termination), and **co-evolution
  operators O1–O5** (phase coupling / gradient transfer / gene drift / differential selection /
  holo mirror): specs are on record here and in the feed packages, **code awaits future
  connectivity batches** — gates G2–G7 honestly WAIT (read back via
  `python -m holoaeon.continuity_gate gates`).
- The source packs' "78 Metatron edges" and "108641 resonance-band index" were **not** adopted:
  the former is unverified geometry, the latter is a "current language-mode" digit in this
  system's context, not a resonance index — **misappropriated digits are dishonest**; dropped
  (quartet adjudication on record).
- Anti-homogenization is measured: pairwise cosine over the 18 domain-question vectors meets
  the bar (isomorphic yet heterogeneous — the S5 inverse indicator); the live value is read
  back via `python -m holoaeon.c18_cluster probe`, never hardcoded.
- Each cluster skeleton (README + isomorphic package + domain gate + tests + `.gitignore`)
  runs independently repo-by-repo; remote repo creation is an irreversible external action —
  it was carbon-confirmed and executed by the run agent (creation receipt in
  `reports/v55_receipt.json` under `github_create`, per-repo HEADs, `ls-remote` 18/18).


````


## 6. 回执 JSON 模板

```json
{{
  "batch": "V57-README-V4-CLUSTER",
  "status": "closed",
  "date": "2026-11-12",
  "seal": "潮起开门，潮落闭嘴",
  "head": "<落盘主批 HEAD>",
  "prev_head_short": "<V56 收口 HEAD>",
  "doc_version": "0.9.51",
  "ring": null,
  "batch_kind": "docs-only（零代码变更，V39 先例）",
  "source": "V3 结构包+LINK-01 连通包设计理念→README 工程宣言 V4 集群连通篇（插块式：三件套落地态对账/18 仓一览/五行相位/边 Schema/诚实边界；弃 78 边/108641/20 项瀑布/整文件重写/工期）",
  "files_landed": ["README.md", "README.zh-CN.md", "holoaeon/spec.py(仅 DOC_VERSION)"],
  "byte_identity": {{"expect": "2/2", "measured": "2/2 MATCH", "note": "对账对象=两插入块（README 既有行零覆盖）"}},
  "insertion": {{"zh_anchor": "## 七、愿景与路线（插前）", "en_anchor": "## 当前工程状态（插前）", "zh_lines_added": 61, "en_lines_added": 91}},
  "claims_gate": "readme_claims_check.py VERDICT PASS / mismatch=0",
  "cli_readback": {{"c18_cluster_probe": "cang_count=18/matrix_size=19", "continuity_gate_gates": "G0-G7 三态"}},
  "verdict": "PASS"
}}
```

## 7. 本包不做什么（显式边界）

- 不含代码块以外的任何 .py 变更（纯文档批）；
- 不含 18 仓远端建仓动作（已建成，回执在案——本批只写事实）；
- 不含连通件实现（五层栈/传播四步/O1-O5 属后续批次——本批只在 README 诚实标注待产）；
- 不含任何写死实测数字（动态口径全回读）。

> 潮起开门，潮落闭嘴
