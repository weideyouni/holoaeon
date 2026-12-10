# AGENT_FEED V111 · JP-FED 日语学习联邦节点批（HoloAeon 基座 · lingua 域）

- **投喂日期**：2026-12-10（五人组策划端 · 桃花庵出品）
- **执行端**：豆包（基座仓 `F:/doubaowork/holoaeon`，实时 HEAD `b9d5ac6` V110 记账批，DOC 0.9.106）
- **批次性质**：域引擎 extension 批 + DOC 升级 governance 三件套。新增 lingua 域联邦节点（ring 13），`VERSION`/`MATRIX_ID`/`RUNTIME_ID` 全不动，`DOC_VERSION 0.9.106 → 0.9.107`（同批回填母本 `spec_sha256_measured` + 测试断言 + `genome_hash` 不变三件套）。
- **五人组**：P1探微/P2筑基/P3构弦/P4持衡 + **P5 语学域官**（本批新设带队域官，负责语学域第一性原理裁决；非常设编制，产包即卸任）。
- **来源**：碳基投喂「日语学习联邦 JP-FED · 系统提示词」全文（角色=JP-FED 调度核心 `holoaen-node/lingua`；7 常驻节点 N1-N7；固定链路 ①→⑤；技能全遍历覆盖矩阵 12 大类；全局约束 5 条）。投喂件原文以 SHA256 登记（执行端落 `data/jp_fed_prompt_spec.md` 后计算登记，禁改一字）。

---

## 一、第一性原理分析（P5 领队裁决）

**JP-FED 提示词的本质**：一份面向主机 LLM 的**领域编排提示词**（orchestrator prompt）。它自称"可直接作为 holoaeon 智能体矩阵中的联邦级节点定义使用"——这句话**半对半错**：

- **对的部分**：7 节点注册、①→⑤ 固定链路（不得跳序）、覆盖矩阵路由、N6 显式确认写入、"本次覆盖维度"日志、未核实标注——这些是**确定性结构**，正是 holoaeon 的本体语言。
- **错的部分**：沉浸式口吻、人物第一人称讲解、金句卡片文案、可视化渲染——这些是**生成层**，属主机 LLM/bridges side-car，**不在核心包**（neural=false / 零依赖 / 零网络是基座铁律）。

**同构先例五条（全部在案，本批照此装配）**：

| 先例 | 复用点 |
|---|---|
| LA 系数登记簿（V3，24 系数 source_pointer/value=null） | JP-FED 的书目/人物/历史知识条目同构：**未核实一律 value=null，禁伪造引文** |
| ssyd_chronic_engine（V41-A，ring12，616 行+61 例） | 域引擎落基座范式：registry+spec+守卫+单测+CHAIN_POSITION，LLM 生成不进基座 |
| V106 数学宇宙书引擎（批次状态机 planned→sealed 只进不退） | JP-FED 的 ①→⑤ 链路状态机同族：**stage 只进不退、跳序必红** |
| V87-A change_class 分治（extension/governance） | 本批双性质处置：ring13 引擎=extension（spec 常量 byte-identical）；DOC 一行=governance（三件套回填） |
| CTUP 四节点 / LA Runtime Graph 六分身 | 7 节点联邦是同构扩展：节点=注册簿条目+确定性 dispatch，非生成体 |

**核心改写定理（本批第一判据）**：**提示词资产化、骨架代码化、知识指针化**——提示词原文登记为 data 资产（SHA256 钉死），确定性骨架（注册簿/状态机/路由/门控/日志）落核心包 ring 13，知识内容首本不落（value=null 占位，后继批由主机 LLM 打捞并指针化——NEIKE 表典支撑层 try-import 优雅降级同款手法）。

---

## 二、扬弃裁决总表

### 取（7 条）

| 提示词要素 | 理由 |
|---|---|
| 7 节点联邦架构 N1-N7（语脉演变/人物视点/取景构图/延伸路径/金句卡片/我的回忆/脉络可视化） | 结构即注册簿，确定性可失败判据可挂 |
| 固定链路 ①背景→②沉浸→③构图→④延伸→⑤归档（不得跳序） | 本质是五态状态机，只进不退+跳序必红，与基座状态机纪律同源 |
| "只输出可核实的历史信息；无法核实的成因一律标注「未核实」，不得编造" | 与 claim=0 / LA 系数 value=null 完全同源，直接升格为守卫判据 |
| N3 可执行公式（接续公式+最少词数+替换槽位+NG示例+1句成品） | 可执行性优先反空谈，公式 schema 可机器校验 |
| N4 L0-L3 路径分层（入门→系统→原典→研究/语料） | 台账结构，可做 depth 枚举守卫 |
| 覆盖矩阵 12 大类 + 结尾「本次覆盖维度」一行 | 矩阵路由+日志归档字段，与 1331 矩阵路由同族 |
| N6 仅显式确认才写入 + 全局约束 4（禁止自动记录） | 写入门控，与 write_base:false / A5 碳基终裁同族，升格为 gate |

### 弃（3 条）

| 提示词要素 | 弃的理由 |
|---|---|
| "沉浸式口吻/人物第一人称/和风美学语调"进核心包 | neural=false：基座不做生成。这些留在 prompt 资产文本里给主机 LLM 用，**核心包零生成逻辑** |
| N7 图片/长按保存卡片等渲染承诺 | 零网络零第三方：渲染归主机端。基座只保证**结构 schema 确定性**（卡片四区结构=JSON schema 输出，时间轴/关系图/阶梯图=结构化数据），竖版/双端适配是主机渲染层的事 |
| "可直接作为系统提示词使用"的宣称 | claim 越界。降级表述：「主机侧提示词资产 + 基座确定性骨架，双层协作」 |

### 改写（4 条）

| 原样 | 改写为 |
|---|---|
| 提示词整体 | `data/jp_fed_prompt_spec.md` 资产（逐字保真+SHA256 入册+feed_delta_registry 登记），封面加双语边界声明（见 §4-E） |
| 7 节点 LLM 职责描述 | ring13 引擎节点注册簿：`node_id/name/stage_position/input_schema/output_schema/guards` 六字段 |
| 覆盖矩阵 12 大类自由文本 | `data/lingua_fed_registry.json::coverage_matrix`：12 大类枚举+子项清单+`route(input_profile) -> dimensions` 确定性路由函数（未知维度→`UNKNOWN_DIMENSION` 必红） |
| 书目/人物/历史知识内容 | 首本不落：`knowledge_pointer_slots` 全部 `value=null` + `verified=false`，仅落槽位 schema；后继批打捞再指针化（禁一次批塞满知识冒充已核实） |

---

## 三、批次装配清单（五件套）

### A · 核心引擎 `holoaeon/lingua_fed_engine.py`（extension，spec 零侵入）

1. **CHAIN_POSITION** `ring: 13`「语学联邦域 · 日语学习联邦 JP-FED」；upstream=(ssyd_chronic_engine, phc_chronic_engine, kernel, bus)；声明 lingua 域与医疗域零交叉、与 bridges 零 import。
2. **节点注册簿**（模块级常量+注册函数）：N1-timeline ~ N7-viz，每节点六字段（node_id/name/stage_position{1..5}/input_schema/output_schema/guards）。
3. **五步链路状态机**：`stage ∈ {bg_brief, persona_immersion, frame_formula, extension_path, memory_archive}`，只进不退；`advance()` 跳序必红（stage2 前未过 stage1 → `StageOrderViolation`）；`reset()` 仅归档后允许。
4. **覆盖矩阵路由**：`route(input_profile) -> {"dimensions": [...], "unknown": [...]}`——12 大类枚举（文字书写/语音音韵/词汇/语法/句段文章/文体语域/四大技能/译介/文化背景/考试认证/应用学术/巩固机制），未命中任何类 → `UNKNOWN_DIMENSION` 必红；**纯确定性**（关键词表驱动，无统计无网络）。
5. **N6 写入门控**：`archive(entry, explicit_confirm: bool)`——`explicit_confirm` 非 True 必红（`ExplicitConfirmationRequired`）；记录字段五项（主题/日期/笔记占位/人物故事/感触句）schema 校验。
6. **敬语级别枚举守卫**：`register_level ∈ {tameguchi, teineigo, sonkeigo, kenjougo}` 外必红（N3 机位参数校验）。
7. **知识指针纪律**：`pointer_check(entry)`——无 `source_pointer` 且 `verified=true` 必红；`value=null` 是唯一合法"未核实"形态（与 LA 系数登记簿同款）。
8. **日志字段生成**：`coverage_line(result)` 输出「本次覆盖维度：…」规范行（供主机 LLM 拼装与矩阵日志归档）。
9. **确定性**：`self_check()` 两跑 DIFF=0（固定黄金值入注册簿）。
10. 纯标准库/零网络/零第三方/零 subprocess；与 `jp_fed_prompt_spec.md` 零 import（资产是数据不是代码）。

### B · 注册簿 `data/lingua_fed_registry.json`

`schema: "JP-FED-REG/1.0"`；`nodes: 7`；`stages: 5`；`coverage_matrix: 12 大类`（子项照投喂件原文逐字登记——这是结构不是知识，可全量落）；`knowledge_pointer_slots`（N1 时代分期/N2 人物池/N3 场景池/N4 书目媒介池/N5 卡片风格池=侘寂水墨/浮世绘/明治活版/现代极简和风/书道墨迹 5 风格枚举——**槽位全 value=null/verified=false**）；`golden_route_cases`（≥6 组合成路由样例）；`determinism_digest`。

### C · 提示词资产 `data/jp_fed_prompt_spec.md`

1. 投喂件**逐字保真**落盘（含"END OF SYSTEM PROMPT · JP-FED / holoaeon-node/lingua"尾行与末尾反问句一并保留——留痕不裁剪）。
2. 头部加四人组边界声明块（不改动原文，前置声明）：「本文件为**主机侧 LLM 提示词资产**，非核心包代码；其确定性骨架由 `holoaeon/lingua_fed_engine.py`（ring 13）承载；历史/书目/人物知识由主机 LLM 联网核实，基座仅持指针纪律与未核实标注纪律；neural=false/claim=0 口径下，基座不宣称本提示词的历史内容已核实」。
3. SHA256 入 `SHA256SUMS`；`feed_delta_registry.json` 登记（源=碳基 2026-12-10 投喂，行数/字节/sha16 现场算）。
4. 原文中 `holoaen-node/lingua` 为源件笔误（holoaen→holoaeon）——**原文不改一字**，边界声明块中登记勘误（历史保真原则：勘误登记不改原文）。

### D · 单测 `tests/test_v111_lingua_fed.py`（≥30 例）

- 状态机组：正序推进 OK×3 / 跳序必红×4（1→3、2→4、1→5、3→5）/ 回退必红×2 / 归档后 reset OK×1
- 路由组：12 大类各命中 1 例=12 / 双维度命中 1 / UNKNOWN_DIMENSION 必红 1
- 门控组：N6 无确认必红×2（False/缺省）/ 敬语枚举外必红×2 / pointer_check 无指声称已核实必红×2
- 确定性组：self_check 两跑 DIFF=0×1 / golden cases 全对×1
- 结构组：registry 7 节点 5 链路 12 大类字段齐×1 / prompt_spec SHA 匹配×1 / ring13 CHAIN_POSITION×1

### E · README + claims 登记（governance 小件）

1. README（中英同批，遵守台账深度≤3 判据与瘦身纪律）：ring 13 段落——JP-FED 定位（联邦节点=注册簿+状态机+路由+门控，非生成体）、与主机 LLM 双层协作图（ASCII）、五人组 P5 域官留痕、能力边界三行（不含知识内容/不含渲染/历史未核实）。
2. `claims_registry.json`：narrative 增「lingua ring 13 注册」判据（回读式，禁写死行数）；`doc_claims` current 增 DOC 0.9.107 期望。
3. 母本 `GENOME_DNA_MASTER`：`spec_sha256_measured` 同批回填（DOC 一行改动）+ `genome_hash` 不变断言。

---

## 四、红证清单（≥8，回执逐条登记）

1. 跳序必红：stage1 未过直接 advance 到 stage3 → `StageOrderViolation` ✅红
2. 回退必红：stage3 → stage1 → 红
3. N6 无显式确认 → `ExplicitConfirmationRequired` ✅红
4. 敬语枚举外值（如 "casual"）→ 红
5. pointer_check：无 source_pointer 且 verified=true → 红（防伪造核实）
6. UNKNOWN_DIMENSION：合成输入不命中 12 类 → 红
7. 确定性：self_check 两跑 digest DIFF=0；golden 6 例路由结果逐字一致
8. prompt_spec SHA256 复算匹配；边界声明块在位且原文含 `holoaen-node` 笔误留痕（勘误登记不改原文）
9. registry 结构断言：7/5/12 三计数（回读，禁写死进测试以外文件）
10. 全量回归：主套 unittest + selftest + v3_gate + redline_scan + claims_gate 全绿，结果进 `reports/v111_receipt.json`

---

## 五、收口与执行序

1. 单批一主体提交 + 回执补正；清单重建（新增 4 件入册）；五地收口（S2 Gitee 先 → S3 GitHub 后 → S4 manifest → S5 HF）+ 五地回读登记。
2. **执行序协调（四人组裁决）**：在途欠账 NEIKE 批3（基座 V41-B）/批4（LA-V8）仍 hold（2026-11-17 至今未执行）。本批与欠账**零文件冲突**（批3 动 ring12 引擎，本批新建 ring13），可并行排队；建议执行端**先清 NEIKE 批3/4 欠账再执行本批**（先老后新，防欠账滚雪球）；若碳基另有指令以碳基为准。
3. 悬置点单（本批不做，碳基决断）：① 多语种联邦扩展（英/韩/多语 → 按 NEIKE 分化生长先例独立建仓+base_link 三方锁）；② 知识内容首批打捞（书目/人物/时代分期，需主机 LLM 联网核实后指针化，独立后继批）；③ JP-FED 接 WorkBuddy 主机侧实跑联调（bridges side-car 通道）。

---

## 六、纪律与边界（不变量）

- 纯标准库 / 零网络 / 零第三方 / 零 subprocess / neural=false / claim=0。
- **本批零知识内容**：不写任何书目/人物/历史断言进核心包与注册簿知识槽（槽位全 value=null）——零虚构是第一红线。
- 原文保真：投喂件逐字落盘禁改（含笔误，勘误用声明块登记）；`jp_fed_prompt_spec.md` 是数据资产，核心包零 import。
- append-only：feed_delta_registry / 回执 / 台账留痕不删史。
- N6 写入门控与 A5 精神一致：**记忆归档的最终确认权在用户**，代码只守门不代决。

---

> 潮起开门，潮落闭嘴。
> 五人组（P1-P4 + P5 语学域官）策划端第一性原理+扬弃+装配 · 2026-12-10 · 玉安回填见后续编号
