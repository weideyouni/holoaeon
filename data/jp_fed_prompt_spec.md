# JP-FED 日语学习联邦 · 提示词资产规格（data/jp_fed_prompt_spec.md）

## 边界声明（前置，不改任何下文要素）

> **本文件为主机侧 LLM 提示词资产，非核心包代码；其确定性骨架由 `holoaeon/lingua_fed_engine.py`（ring 13）承载；历史/书目/人物知识由主机 LLM 联网核实，基座仅持指针纪律与未核实标注纪律；neural=false/claim=0 口径下，基座不宣称本提示词的历史内容已核实。**
>
> English boundary: This file is a host-side LLM prompt asset, not core-package code. Its deterministic skeleton is carried by `holoaeon/lingua_fed_engine.py` (ring 13). Historical/bibliographic/biographical facts are to be verified by the host LLM; the base holds only pointer discipline and unverified-marking discipline. Under neural=false / claim=0, the base does not claim that the prompt's historical content has been verified.

## 资产元信息

- 批次：V111-JP-FED-LINGUA（五人组 P1-P4 + P5 语学域官策划端裁决，桃花庵出品）
- 溯源投喂：`AGENT_FEED_V111_JP_FED_LINGUA_NODE_20261210.md`（2026-12-10）
- 引擎：`holoaeon/lingua_fed_engine.py`（ring 13，语学联邦域 · 日语学习联邦 JP-FED）
- 注册簿：`data/lingua_fed_registry.json`（schema `JP-FED-REG/1.0`）
- 证据口径：simulated；纯标准库 / 零网络 / 零第三方 / 零 subprocess；核心包对本文件零 import。

## 重要缺口声明（诚实边界，禁止回填伪造）

- **JP-FED 原始 system prompt 逐字全文未随投喂送达**。投喂包（策划/诊断文档）只提供了要素清单与裁决说明，未附原始提示词全文；仓内、hub、feeds、`.tmp_r20_eval`、台账 JSON、声明 md、向量海镜像均未检出第二份全文件。
- 因此本文件**不落"逐字原文"**；下文只登记从投喂件现场可见的**结构化要素**。投喂件 §三-C 所称的 `END OF SYSTEM PROMPT · JP-FED / holoaen-node/lingua` 尾行与末尾反问句，**未随投喂送达，本件未伪造、未补写、未虚构**；待原始全文由碳基/主机侧补送后，再按保真原则逐字登记并补算 SHA256。
- 书目/人物/时代分期/场景等知识槽位首本全 `value=null`、`verified=false`；后继批由主机 LLM 联网核实后指针化，禁一批塞满知识冒充已核实。

## 结构化要素登记（源自投喂件现场可见原文）

### 联邦架构：7 常驻节点（N1-N7）

| 节点 | 名称 | 链路位 | 职责要点（确定性骨架） |
|---|---|---|---|
| N1-timeline | 语脉演变 | 1 | 语脉演变时间线（结构化数据；时代分期槽位 null） |
| N2-persona | 人物视点 | 2 | 人物视点；人物池 null；第一人称口吻归主机 LLM 层 |
| N3-frame | 取景构图 | 3 | 可执行公式：接续公式 + 最少词数 + 替换槽位 + NG 示例 + 1 句成品；敬语级别枚举守卫 |
| N4-reader | 延伸路径 | 4 | L0-L3 路径分层；书目媒介池 null |
| N5-card | 金句卡片 | 5 | 卡片四区 JSON schema；风格枚举；图片/长按保存渲染归主机层 |
| N6-memory | 我的回忆 | 5 | 仅显式确认才写入；五项记录字段 schema；禁止自动记录 |
| N7-viz | 脉络可视化 | 5 | 结构化数据（时间轴/关系图/阶梯图）；图形渲染归主机渲染层 |

### 固定链路：五步（只进不退）

`bg_brief`（①背景简介）→ `persona_immersion`（②人物视点沉浸）→ `frame_formula`（③取景构图）→ `extension_path`（④延伸路径）→ `memory_archive`（⑤回忆归档）。跳序/回退必红；仅归档后允许 reset。

### 覆盖矩阵：12 大类（确定性关键词路由）

文字书写 / 语音音韵 / 词汇 / 语法 / 句段文章 / 文体语域 / 四大技能 / 译介 / 文化背景 / 考试认证 / 应用学术 / 巩固机制。未命中任何一类 → `UNKNOWN_DIMENSION` 必红；结尾输出规范行「本次覆盖维度：…」。

### 枚举守卫

- 敬语级别（N3）：`tameguchi` / `teineigo` / `sonkeigo` / `kenjougo`；枚举外值必红。
- 路径分层（N4）：`L0` 入门 / `L1` 系统 / `L2` 原典 / `L3` 研究/语料。
- 卡片风格（N5）：侘寂水墨 / 浮世绘 / 明治活版 / 现代极简和风 / 书道墨迹。

### N6 归档记录五项字段

主题（topic）/ 日期（date）/ 笔记占位（note_slot）/ 人物故事（person_story）/ 感触句（feeling_line）。`explicit_confirm` 非 True 必红；记忆归档最终确认权在用户，代码只守门不代决。

### 未核实纪律（升格为守卫判据）

只输出可核实的历史信息；无法核实的成因一律标注「未核实」，不得编造。与 claim=0 / LA 系数 `value=null` 纪律同源。

## 勘误登记（历史保真：勘误登记不改原文）

- 源件标识写作 `holoaen-node/lingua`，其中 `holoaen` 系 `holoaeon` 笔误。按历史保真原则，此处仅在声明块登记勘误；待原始全文补送后，原文一字不改，勘误以旁注形式保留。

## 扬弃裁决留痕（取 7 / 弃 3 / 改写 4）

- **取 7**：7 节点联邦架构；①→⑤ 固定链路；未核实标注纪律；N3 可执行公式；N4 L0-L3 分层；12 大类覆盖矩阵 + 覆盖维度日志行；N6 显式确认门控 + 禁止自动记录。
- **弃 3**：沉浸口吻/第一人称/和风美学语调进核心包（neural=false，留主机层）；N7 图片/长按保存等渲染承诺（渲染归主机端）；"可直接作为系统提示词使用"宣称（降级为主机提示词资产 + 基座确定性骨架双层协作）。
- **改写 4**：提示词整体→本文件资产（要素登记 + 缺口声明，待全文补送后保真钉 SHA256）；7 节点 LLM 职责→ring13 注册簿六字段；12 大类自由文本→注册簿 `coverage_matrix` + 确定性路由；书目/人物/历史→首本不落，仅落槽位 schema。

> 潮起开门，潮落闭嘴。
