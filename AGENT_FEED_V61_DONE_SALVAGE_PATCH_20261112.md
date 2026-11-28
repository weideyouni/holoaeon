# AGENT_FEED_V61 · 打捞局修补批投喂包（SALVAGE-PATCH · ring23 patch1）

> 潮起开门，潮落闭嘴

## 0. 批次头部

| 项 | 值 |
|---|---|
| 批次名 | V61-SALVAGE-PATCH |
| 产出日期 | 2026-11-12 |
| 素材源 | 豆包端《打捞局工程回执·D03 经络维真跑》（打捞回执_D03经络维_20261112.md + d03_salvage_D03_20261112.json，2026-11-12 18:53）——"模板当说明书合格，当评分尺不合格"七毛病回执 + B 榜 10 条 + 碳基裁定建议 B（语义门槛）+ 碳基指令"所有内容作为信息投喂 交四人组 本地化 生成 策划升级新投喂包" |
| 基线 HEAD | 5edc01d（V60 收口态：主批 5e80dbb+回执 5edc01d，DOC 0.9.54） |
| DOC 顺延 | 0.9.54 → 0.9.55（本批） |
| ring | 23 patch1（搜索网与打捞域·修补批——同 V54 增强批先例：改存量声明改动清单） |
| 交付物 | 4 块：改 1 新 2 修 1——holoaeon/salvage_gate.py（修订 1236 行）/tests/test_v61_salvage_patch.py（新增 448 行 66 例）/data/searchnet_d03_b.json（新增 B 榜真跑数据）/tests/test_v60_salvage_gate.py（同步修订 2 处断言） |
| 实验田实测 | V61 66/66+V60 98/98+主套 discover 1180 例（唯 2 例真仓 git 探针属实验田预期）+py311 编译+CLI 七命令（真根 run 九检查全绿/prompt --dim D11 可换维度 rc=0/D99 拦截 rc=1/run 无根三态 rc=1）+语义门槛实证（orca OUT/B 榜 6 项目全 IN）+落盘演练 4/4 ALL MATCH |

## 1. 四人组裁决（七毛病七修补——碳基建议 B 采纳，A 同步补齐）

**道（P4 持衡·第一性原理）**：回执的核心判词——"网织得很讲究，但穿线的活儿没干完"。打捞局 V60 落的是**说明书**（口径与纪律），不是**评分尺**（可执行的算术）；D03 真跑把这条缝撕开给大家看：五分量全空、综合分恒 null、A 榜第一是 122903★ 的编码 IDE。本批的命题=把尺子造完，且造尺的顺序按碳基裁定：**P6 语义门槛优先（治本——算出来也错比算不出来更糟），P3/P4/P5 数据与公式补齐（能算）**。与工程同构照：反幻觉五条在真跑里"真的拦住了编数的手"——零虚构纪律第一次在外部实战中得到对抗性验证；B 榜 10 条全员 unverified 入仓，是"诚实的不确定"比"确定的错误"值钱的又一次落地。

**法（四人合议·七处修补清单，回执逐条对应）**：
- **P3 归一化公式补齐（致命）**：NORM_REFS 三基准（stars=100000/forks=10000/contributors=500）——stars/forks 对数归一 log10(1+v)/log10(1+ref)、contributors 线性截断、citation 白名单二值化；综合分落 [0,1] 确定可复算（只依赖候选自身不依赖同批集合——独立可复算纪律）；实测星数差 10 倍综合分只差 1.22 倍（对数压缩实证）。
- **P4 贡献者数据源口径（致命）**：CONTRIBUTOR_SOURCE 三键——primary=tokened REST Link-header 计数（匿名 34/34 全 403 实测后的唯一可靠路径）；unavailable=无 token 置 null+unverified（禁估算——B 榜 10 条全员 null 正是该纪律的实战成果）；rejected=README 徽章目测不采。
- **P6 语义门槛两段式（致命，治本——碳基裁定采 B）**：rank_candidates 先 relevance_gate 后综合分——dim_keywords 确定性派生（主查询分词+扩展词+停用词剔除）/relevance_hits 三源匹配（描述+仓名+topics）+长词 6 字符词干前缀（orchestration↔orchestrating）/REL_MIN_HITS=2；**OFF_TOPIC_CASE 固化：stablyai/orca 122903★ hits=1 → OUT（check_scoring 永久回归）**；实测 B 榜 6 项目（crewAI/kafka/kestra/SignOz/jaeger/haystack）全 IN——门槛不误伤。
- **P5 榜单引用采集方式定义**：CITATION_SOURCES 白名单三源（awesome-* 列表/GitHub Trending/官方生态文档）+CITATION_COLLECTION 口径（URL 检索确认+来源登记+二值化）。
- **P1 查询句法规则**：主查询整句禁直接使用（真跑 total_count=1 实证留痕入模板）——拆 2-3 个引号短语组+OR 连接；扩展词分品类词/能力词双类，优先能力词组。
- **P2 扩展词双类扩容**：D03 扩至 8 条（补 pub/sub、event-driven architecture、state checkpoint、queue broker、trace propagation 能力词——"message bus 字面零召回"实证回应）；其余 17 维扩容列后续批次（素材选项 2 的 18 维全扩未给各维词表，不越权一次改全）。
- **P7 CLI 修正**：--root 挂全部子命令（dims/schedule/prompt/d03b 补挂——回执实测只挂三个）；prompt 加 --dim 参数去 D03 硬编码（--dim D11 rc=0/D99 拦截 rc=1 实测）；新增 d03b 命令（B 榜一览+校验）。
- **B 榜 10 条真跑数据入仓**：data/searchnet_d03_b.json——验证批成果正式落盘；rank 序=回执原序（人工混合判序）如实保留；**essence 仅 kafka 一条随回执全文给出实录，其余 9 条如实 null（豆包端 JSON 未随投喂全文给出——零虚构不编造）**；10 条全员 unverified+contributors 全 null（403 实测未估算）；off_topic_a_rank1 字段留痕 A 榜证伪案例。
- **立住的四条不动（回执实证）**：反幻觉五条/压缩规则（1-2 句每句≤40 汉字禁营销词禁照抄——B 榜 10 条全过）/硬门槛二进制/输出 schema。
- test_v60 同步修订 2 处（声明改动）：test_composite_sample 改归一化口径断言+test_self_check 七检查→九检查（新增 d03_b/patch 两检查）。

**术（P3 构弦·修订设计）**：salvage_gate.py 934→1236 行——docstring 补 V61 修订声明/§三 D03 扩展词扩容/§四·甲归一化公式+P4/P5 口径表/§四·乙语义门槛四函数/§五模板查询句法规则+check_template 增三标记/§五·乙 B 榜加载校验/§九总闸七→九检查+PATCH_SEVEN_FIXES 清单+fingerprint patch=1/CLI 七命令。

**器（P2 筑基·工程落地）**：纯标准库零依赖不变；import 复用不变；执行顺序无依赖（V60 已收口 5edc01d）；py311 双过；红线对账表+逐字节 SHA256 四块复核。

**升维（P1 探微·升维句）**：**评分尺第一次比说明书多了刻度——归一化给了它量纲，语义门槛给了它方向；真跑证伪的 A 榜第一（122903★ 的偏题）从此成为固化回归，热度再也冒充不了相关；B 榜十条全 unverified 入仓——诚实的不确定第一次成了可入库的资产。**

## 2. 交付物清单（逐字节 SHA256 前 16 位对账表）

| # | 文件 | 性质 | 字节数 | sha16 | 块 |
|---|---|---|---|---|---|
| 1 | holoaeon/salvage_gate.py | 修订（934→1236 行） | 64852 | 180de29534f2fde6 | A |
| 2 | tests/test_v61_salvage_patch.py | 新增（66 例八组） | 18644 | 39ae9d4850ea6c07 | B |
| 3 | data/searchnet_d03_b.json | 新增（B 榜真跑数据） | 3826 | be754566557e70a9 | C |
| 4 | tests/test_v60_salvage_gate.py | 同步修订（2 处断言） | 27847 | 936696a1ae847040 | D |

落盘纪律：四块逐字节落盘，块 A/块 D 为**覆盖修订**（同 V54 先例——改动清单显式声明，见第 1 节）；README 巨表 ring23 行补 patch1 注记与 spec DOC → 0.9.55 由执行 agent 按仓惯例更新。

## 3. 红线对账表（本批不做什么）

- **不动立住的四条**（反幻觉五条/压缩规则/硬门槛/输出 schema——回执实证"管住了嘴"）。
- 不改 SCORE_WEIGHTS 权重值（0.40/0.15/0.20/0.15/0.10——素材口径冻结，本批只补归一化不改权重）。
- 不编造 9 条未随回执全文给出的 essence（如实 null——豆包端 JSON 有，本文件零虚构）。
- 不改 V60 资产注册表/名词 65 位/日程/吸纳任何口径（七毛病全在评分与模板层）。
- 不执行实际抓取（零网络纪律不变——B 榜是豆包端真跑成果入仓，非本批抓取）。
- 不动 VERSION=0.9.1/layers=8/PACK_ORDER=9/EXTRA_PACK_ORDER=19 冻结维度。

## 4. 执行步骤

> **提取法注记（对账基准，V57 先例）**：四块提取锚点=节标题 `### 块 X · …`（唯一），
> 非正文中"块 X"字样（执行步骤/落盘纪律中亦出现——首次命中会错位到别块围栏）；
> 基准=围栏内容（```python/```json 行之后至收尾 ``` 之前）逐字节，写回不加额外换行。

1. 落盘块 A → holoaeon/salvage_gate.py（逐字节覆盖，sha16=180de29534f2fde6）；
2. 落盘块 B → tests/test_v61_salvage_patch.py（逐字节，sha16=39ae9d4850ea6c07）；
3. 落盘块 C → data/searchnet_d03_b.json（逐字节，sha16=be754566557e70a9）；
4. 落盘块 D → tests/test_v60_salvage_gate.py（逐字节覆盖，sha16=936696a1ae847040）；
5. 实测链：python -m unittest tests.test_v61_salvage_patch → 66/66 OK；tests.test_v60_salvage_gate → 98/98 OK；
6. 联跑主套 discover（tests/ 全量）：预期全绿（真仓 git 探针 2 例在真仓必过）；
7. CLI 七命令：run --root <工作区根>（九检查全绿）/probe/dims/schedule/prompt --dim D03/d03b 全 exit=0；prompt --dim D99 拦截 exit=1；
8. 语义门槛回归：python -c "from holoaeon.salvage_gate import relevance_gate, OFF_TOPIC_CASE; assert relevance_gate(OFF_TOPIC_CASE, 'D03')['verdict']=='OUT'"；
9. spec DOC → 0.9.55 + README 巨表 ring23 行补 patch1 注记（按仓惯例）；
10. 回执 JSON → reports/v61_receipt.json（模板见第 6 节）。

## 5. 代码块

### 块 A · holoaeon/salvage_gate.py（修订）（sha16=180de29534f2fde6）

````markdown
```python
# -*- coding: utf-8 -*-
"""
SalvageGate —— 打捞之王仓库端模块（V60 · ring23 搜索网与打捞域·打捞局）
================================================================================
源声明（诚实边界）：
  · 素材源 = 碳基 2026-11-12 投喂 SEARCHNET-01《HoloAeon 搜索维度网与抓取
    提示词模板》（六件套续章：V3 → LINK-01 → CONT-01 → ORG-02 → TENSOR-01
    → **SEARCHNET-01**）+ 碳基指令"构建 打捞之王仓库端模块——自动匹配项目中
    打捞之王所有模块（打捞之王600万/打捞之王600 及一切相关模块）构建基座，
    针对 GitHub 的打捞局，每天打捞，选择性吸纳，充实 18 仓库，做本地化适配"。
    本模块为四人组第一性原理扬弃后的**可测子集**，不是照搬——扬弃裁决全记录
    见投喂包第 2 节。

打捞之王资产对账（知己知彼实录，自动匹配的登记基座）：
  · 打捞之王600万 = SG-MASTER-SALVAGE-KING-6M-1331x1331-SUPER-MAS-V3.0
    （runtime_v3 实战化 2026-10-20：600 席×100 域×100 镜=6000000 格点声明级，
    六大实战领域，selftest 12 组/124 assert，三轮评审 81.10 B+）；
  · 打捞之王600 是**两个专化分身**（600 语义确认 2026-09-21 判定，不可混用）：
    ①缺陷根因600 = salvage-king-600-super-matrix（SG-SALVAGE-KING-600-SUPER-
    MATRIX-V1.0，节点 601001-605100，工程/业务缺陷打捞五层 120/140/130/110/100）；
    ②知识更新600 = SG-UPGRADE-KNOWLEDGE-SALVAGE-KING-600AGENT-20260517
    （节点 17000-17599，知识摄食/公开 URL 抓取/向量海自动更新，节奏=周一全量
    /每日增量）——当时 **missing 待碳基授权后建**；**碳基 2026-11-12 指令即该
    授权的落地：本模块（打捞局）就是知识更新600职能的仓库端实体**。
  · 账号记忆打捞 = memsalvage1331（V3 实战化 2026-10-23）；定向矩阵金刚 =
    打捞实录文档；千问端角色卡 = SG-ROLE-QWEN-DALAO-V1.0（信息打捞/缺陷挖掘/
    根因复盘/经验沉淀）；另有打捞之王部落/向量海结构化打捞台账/600万3个月
    投喂计划与超级包复盘。资产一律**指针登记不复制**（原件不移动）。

素材两处口径核查（知己知彼实录，如实澄清）：
  ①名词位算术澄清——素材声称"10 结构+18 领域+9 相位+25 机制=62 个名词位"；
    实测素材四层列举为 **11+18+10+26=65 位**（结构层列 11 词、相位层列 10 标记、
    机制层列 26 词，与各层声称计数不等）。本模块按**实测 65 位**穷举注册，
    差异如实留痕（同 V59 之 361 澄清先例：列举为准、声称数对账）。
  ②维度编号双体系并存——TENSOR-01 已落 D1-D5（每仓五问：本体/能力/架构/数据/
    风险，90 任务卡）；SEARCHNET-01 是 D01-D18（**一仓一维**头部检索）。
    两套编号语义不同并存不冲突（D1-D5 问"该搜什么问题"，D01-D18 定"每维取
    哪 10 个头部项目"）——零填充位数可区分，如实声明不合并。
  · N19 基座元层不占维度（素材口径采信——否则破坏 180 口径），其检索需求
    并入 D03 与 D18。

扬弃（弃）实录：实际抓取行为不入模块（零网络纪律——本模块产出**模板与
校验器**，抓取由执行端抓取智能体按模板执行）；"180 个目标"是设计上限非
承诺（素材自述 total_actual 可能 <180 且须如实说明——采信其诚实口径）；
不新建 cron/调度器（每天打捞以确定性日程函数承载，节拍口径=知识更新600
周一全量/每日增量先例留痕）；名词位 62 声明按实测 65 澄清。

扬弃（取）实录：名词四层穷举+无孤立名词校验/18 维搜索网（一仓一维，意图
而非字面翻译）/头部判定四指标权重+硬门槛+降权规则/提示词模板（变量注入+
反幻觉硬约束）/180 目标汇总结构+跨维去重（综合分最高为主记录，其余
see-also 不重复计数）/验收清单口径/每天打捞日程（D03 经络先行——ORG-02 硬
约束同源）/选择性吸纳复用 V59 search_record 强制 schema 与同化三形态+能力
槽充实（无 search_record 的能力槽不得进入实现——V59 纪律原文）。

从工程纪律的同构照（升维句，见投喂包第 4 节）：
    打捞第一次成为有口径的日常——"每天捞什么、捞多少、捞上来怎么吸收"
    全部成为确定性函数；打捞之王的历史资产（600万/600/记忆打捞）第一次
    与 18 仓集群的搜索网对上账，指针登记不复制。

V61 修订声明（打捞局工程回执·D03 真跑七毛病修补批，2026-11-12）：
  源=豆包端 D03 经络维真跑回执（打捞回执_D03经络维_20261112.md +
  d03_salvage_D03_20261112.json）——"模板当说明书合格，当评分尺不合格"。
  七处毛病七处修补（PATCH_SEVEN_FIXES 留痕）：
  · P3 归一化公式补齐（致命）——stars/forks 对数归一 + contributors 上限
    归一 + citation 二值化，综合分落 [0,1] 确定可复算；
  · P4 贡献者数据源口径补齐（致命）——匿名 REST 403 实测，tokened REST
    Link-header 计数为唯一可得口径，不可得即 null+unverified（禁估算已拦）；
  · P6 语义门槛两段式（致命，治本——碳基裁定采 B）——先语义后热度：
    relevance_gate 意图关键词命中门槛，不过门槛直接 OUT（A 榜偏题案例
    stablyai/orca 122903★ 编码 IDE 被拦，固化测试）；
  · P5 榜单引用采集方式定义——白名单源（awesome-*/trending/官方生态文档）
    URL 检索确认+来源登记+二值化；
  · P1 查询句法规则——主查询禁整句 AND 压死，2-3 词 OR 组+引号短语；
  · P2 扩展词双类口径——品类词+能力词（D03 扩容至 6-8 条示范维）；
  · P7 CLI 修正——--root 挂全部子命令，prompt 加 --dim 去 D03 硬编码。
  B 榜 10 条真跑结果入仓（data/searchnet_d03_b.json——验证批成果正式
  落盘，10 条 verify_status=unverified 全员如实：contributors 缺、未估算
  未编造——豆包端原话"反幻觉五条真的拦住了编数的手"）。
  立住的四条不动：反幻觉五条/压缩规则/硬门槛二进制/输出 schema（回执
  实证"管住了嘴"）。
"""

from __future__ import annotations

import datetime
import hashlib
import json
import re
import sys
from typing import Any, Dict, List, Optional, Sequence, Tuple

from .c18_cluster import C18_NUMBERING, HUB_IDS
from .tensor_gate import (
    ASSIMILATION_FORMS,
    CAPABILITY_SLOTS,
    SEARCH_RECORD_REQUIRED,
    validate_search_record,
)
from .org_gate import DEEPENING_BATCHES

# ---------------------------------------------------------------------------
# 一、打捞之王资产自动匹配（登记基座——指针纪律，原件不移动不复制）
# ---------------------------------------------------------------------------

# 资产身份注册表：pattern 用于在本机工作区自动匹配（目录/文件名匹配，
# 不含绝对路径——仓内零本机路径泄漏）；sg_id/nature 为对账事实。
SALVAGE_ASSETS: Tuple[Dict[str, Any], ...] = (
    {"id": "sk6m_600m", "name": "打捞之王600万超级矩阵V3实战化",
     "sg_id": "SG-MASTER-SALVAGE-KING-6M-1331x1331-SUPER-MAS-V3.0",
     "nature": "runtime 包（sk6m1331_runtime 十模块+六领域 domains，selftest 124 assert）",
     "pattern": r"打捞之王600万", "required": True},
    {"id": "defect_600", "name": "缺陷根因600（打捞之王600 分身一）",
     "sg_id": "SG-SALVAGE-KING-600-SUPER-MATRIX-V1.0",
     "nature": "已固化技能（节点 601001-605100，日志/特征/根因/自愈/归档五层）",
     "pattern": r"(?i)salvage-king-600", "required": False},
    {"id": "knowledge_600", "name": "知识更新600（打捞之王600 分身二）",
     "sg_id": "SG-UPGRADE-KNOWLEDGE-SALVAGE-KING-600AGENT-20260517",
     "nature": "2026-09-21 时 missing 待授权——碳基 2026-11-12 授权落地即本模块（打捞局仓库端实体）",
     "pattern": None, "required": False},  # 无独立目录：实体=本模块，语义确认文档在案
    {"id": "semantics_600", "name": "打捞600语义确认（双分身消歧文档）",
     "sg_id": "SG-DOC-SALVAGE-600-SEMANTIC-20260921",
     "nature": "消歧裁决文档：两个 600 席专化分身不可混用",
     "pattern": r"打捞600语义确认", "required": True},
    {"id": "mem_salvage", "name": "账号记忆打捞矩阵V3实战化",
     "sg_id": "SG-MEMSALVAGE-1331-V3-20261023",
     "nature": "runtime 包（memsalvage1331_runtime）",
     "pattern": r"账号记忆打捞", "required": True},
    {"id": "diamond_log", "name": "打捞之王定向矩阵金刚（打捞实录）",
     "sg_id": "SG-ASSET-DALAO-DIAMOND",
     "nature": "信息打捞实录文档（网络资源打捞记录）",
     "pattern": r"打捞之王定向矩阵金刚", "required": True},
    {"id": "role_card", "name": "千问端角色卡·打捞之王",
     "sg_id": "SG-ROLE-QWEN-DALAO-V1.0",
     "nature": "角色卡（信息打捞/缺陷挖掘/根因复盘/经验沉淀）",
     "pattern": r"角色卡_打捞之王", "required": True},
    {"id": "tribe", "name": "打捞之王部落（矩阵部落协同库）",
     "sg_id": "SG-TRIBE-SALVAGE-KING",
     "nature": "部落协同目录",
     "pattern": r"打捞之王部落", "required": True},
    {"id": "structured_ledger", "name": "向量海结构化打捞台账",
     "sg_id": "SG-LEDGER-VECSEA-SALVAGE-20260926",
     "nature": "结构化打捞台账",
     "pattern": r"结构化打捞", "required": True},
    {"id": "feed_plan_6m", "name": "打捞之王600万3个月投喂计划/超级包复盘",
     "sg_id": "SG-PLAN-SALVAGE-KING-6M-20260921",
     "nature": "600万投喂计划与复盘部署文档",
     "pattern": r"打捞之王600万", "required": True},  # 与 sk6m_600m 同 pattern 双命中
)

_SKIP_DIR_PREFIXES = ("_", ".")


def discover_salvage_assets(root: str, max_depth: int = 4) -> Dict[str, List[str]]:
    """打捞之王资产自动匹配：在工作区 root 按注册表 pattern 扫描（目录/文件名）。

    纪律：只读不改（原件不移动）；跳过 _/. 前缀目录（历史归档与临时区不
    计入——非归档口径与素材对账一致）；结果确定性（排序输出）。
    """
    matches: Dict[str, List[str]] = {a["id"]: [] for a in SALVAGE_ASSETS}
    patterns = {a["id"]: a["pattern"] for a in SALVAGE_ASSETS if a["pattern"]}
    root = root.rstrip("/\\")
    base_depth = root.count("\\") + root.count("/")
    stack = [(root, base_depth)]
    while stack:
        cur, depth = stack.pop()
        try:
            entries = sorted(_listdir(cur))
        except OSError:
            continue
        for entry in entries:
            path = cur + "/" + entry
            for aid, pat in patterns.items():
                if re.search(pat, entry):
                    matches[aid].append(path)
            if depth - base_depth < max_depth and not entry.startswith(_SKIP_DIR_PREFIXES):
                stack.append((path, depth + 1))
    for aid in matches:
        matches[aid] = sorted(set(matches[aid]))
    return matches


def _listdir(path: str) -> List[str]:
    import os
    return os.listdir(path)


def check_assets(root: Optional[str] = None) -> Dict[str, Any]:
    """资产基座检查：必需资产全部在位（发现路径>=1）；声明级资产如实登记缺失。

    knowledge_600 实体=本模块（授权落地），不要求目录在位——语义确认文档
    在案即视为登记完成（missing→authorized-landed 留痕）。未指定 root 时以
    WAIT 留痕（门禁不替未来签字——不在默认路径猜测，须显式提供工作区根）。
    """
    if root is None:
        return {"pass": False, "state": "WAIT",
                "problems": ["未指定扫描根——assets 检查待显式 root 实测（不在默认路径猜测）"],
                "assets": [{"id": a["id"], "name": a["name"], "sg_id": a["sg_id"],
                            "state": "unscanned", "hits": 0} for a in SALVAGE_ASSETS],
                "root_scanned": None,
                "note": "WAIT 态（V56 门禁三态先例）：须执行端显式提供工作区根后实测"}
    matches = discover_salvage_assets(root)
    problems: List[str] = []
    states: List[Dict[str, Any]] = []
    for a in SALVAGE_ASSETS:
        found = matches.get(a["id"], [])
        if a["required"] and not found:
            problems.append("必需资产未匹配到：{}（pattern={})".format(a["name"], a["pattern"]))
        state = "found" if found else ("authorized-landed" if a["id"] == "knowledge_600"
                                       else "declared-missing")
        states.append({"id": a["id"], "name": a["name"], "sg_id": a["sg_id"],
                      "state": state, "hits": len(found)})
    return {"pass": not problems, "problems": problems, "assets": states,
            "root_scanned": root, "note": "指针登记不复制（原件不移动）；knowledge_600=本模块实体（碳基 2026-11-12 授权落地）"}


# ---------------------------------------------------------------------------
# 二、名词四层穷举（实测 65 位——素材声称 62 澄清留痕）
# ---------------------------------------------------------------------------

STRUCTURAL_NOUNS: Tuple[str, ...] = (
    "编号", "仓名", "领域", "主相位", "第一性问题", "基座", "枢纽",
    "总枢", "全息镜像根", "归零", "只扩展不重构",
)  # 实测 11（素材列 11 词、声称 10）

DOMAIN_NOUNS: Tuple[str, ...] = tuple(c["domain"] for c in C18_NUMBERING)  # 18 零复制派生

PHASE_NOUNS: Tuple[str, ...] = (
    "土", "水", "木", "火", "金", "火生土", "传导枢纽", "意义枢纽",
    "全息镜像根", "全相位",
)  # 实测 10（素材列 10 标记、声称 9）

MECHANISM_NOUNS: Tuple[str, ...] = (
    "感知", "调节", "传导", "阻塞", "内化", "转化", "发展", "变现", "流动",
    "配置", "激发", "沉淀", "演化", "识别", "修复", "影响", "节律", "掌握",
    "复用", "觉悟", "互动", "镜像", "稳态", "自组织相似性", "共同演化",
    "耗散结构式耦合",
)  # 实测 26（素材列 26 词、声称 25）

NOUN_SLOTS_MEASURED = (len(STRUCTURAL_NOUNS) + len(DOMAIN_NOUNS)
                       + len(PHASE_NOUNS) + len(MECHANISM_NOUNS))  # 65

# 名词→维度覆盖表（"无孤立名词"校验的机器依据；领域名词 18 位由 D01-D18 一
# 仓一维全覆盖，结构/相位/机制名词显式映射）
NOUN_DIM_COVERAGE: Dict[str, Tuple[str, ...]] = {
    # 结构名词（11）
    "编号": ("ALL",), "仓名": ("ALL",), "领域": ("ALL",), "主相位": ("ALL",),
    "第一性问题": ("ALL",),
    "基座": ("D03", "D18"), "枢纽": ("D03", "D11"), "总枢": ("D18",),
    "全息镜像根": ("D18",), "归零": ("D01",), "只扩展不重构": ("D14",),
    # 相位名词（10）
    "土": ("D01", "D07", "D18"), "水": ("D13",), "木": ("D05", "D14"),
    "火": ("D08",), "金": ("D15",), "火生土": ("D11",),
    "传导枢纽": ("D03",), "意义枢纽": ("D11",), "全相位": ("D18",),
    # 机制名词（26）
    "感知": ("D02", "D12"), "调节": ("D02",), "传导": ("D03",), "阻塞": ("D03",),
    "内化": ("D05",), "转化": ("D01",), "发展": ("D06",), "变现": ("D06",),
    "流动": ("D07",), "配置": ("D07",), "激发": ("D08",), "沉淀": ("D16",),
    "演化": ("D13",), "识别": ("D10",), "修复": ("D15",), "影响": ("D09",),
    "节律": ("D13",), "掌握": ("D14",), "复用": ("D14",), "觉悟": ("D16",),
    "互动": ("D09",), "镜像": ("D18",), "稳态": ("D02",),
    "自组织相似性": ("D18",), "共同演化": ("D18",), "耗散结构式耦合": ("D03",),
}


# 素材两层重复列举词（如实留痕："全息镜像根"在结构层与相位层各占一位——
# 列举位口径 65 含此双位，按词集合校验时豁免该已知重复）
KNOWN_CROSS_LAYER_NOUNS: Tuple[str, ...] = ("全息镜像根",)


def check_nouns() -> Dict[str, Any]:
    """名词穷举校验：65 位齐（11+18+10+26）/领域词与在仓 C18 一致/无孤立名词。"""
    problems: List[str] = []
    if NOUN_SLOTS_MEASURED != 65:
        problems.append("名词位!=65（实 {}）".format(NOUN_SLOTS_MEASURED))
    if DOMAIN_NOUNS != tuple(c["domain"] for c in C18_NUMBERING):
        problems.append("领域名词与 C18_NUMBERING.domain 不一致")
    all_nouns = list(STRUCTURAL_NOUNS) + list(DOMAIN_NOUNS) + list(PHASE_NOUNS) + list(MECHANISM_NOUNS)
    dup = set(n for n in all_nouns if all_nouns.count(n) > 1)
    unexpected_dup = dup - set(KNOWN_CROSS_LAYER_NOUNS)
    if unexpected_dup:
        problems.append("名词跨层重复（非素材已知重复）：{}".format(sorted(unexpected_dup)))
    for n in all_nouns:
        if n not in NOUN_DIM_COVERAGE and n not in DOMAIN_NOUNS:
            problems.append("孤立名词（无维度覆盖）：{}".format(n))
    valid_dims = {"D{:02d}".format(i) for i in range(1, 19)} | {"ALL"}
    for n, dims in NOUN_DIM_COVERAGE.items():
        for d in dims:
            if d not in valid_dims:
                problems.append("覆盖表维度非法：{}->{}".format(n, d))
    return {"pass": not problems, "problems": problems,
            "slots": NOUN_SLOTS_MEASURED,
            "layers": {"结构": len(STRUCTURAL_NOUNS), "领域": len(DOMAIN_NOUNS),
                       "相位": len(PHASE_NOUNS), "机制": len(MECHANISM_NOUNS)},
            "note": "素材声称 62（10+18+9+25）实测列举 65（11+18+10+26）——列举为准如实留痕（V59 361 澄清同例）"}


# ---------------------------------------------------------------------------
# 三、18 维搜索网（一仓一维，N19 基座元层不占维并入 D03/D18）
# ---------------------------------------------------------------------------

# 每维：cang/intent（中文检索意图）/main（英文主查询）/expand（扩展词）/exclude（排除词）
DIMENSIONS: Tuple[Dict[str, Any], ...] = (
    {"dim": "D01", "cang": "C01", "intent": "身份/状态归零、可复现快照与回放",
     "main": "deterministic agent state checkpoint replay",
     "expand": ("reproducible run", "snapshot rollback", "experiment tracking"),
     "exclude": ("cloud-only", "saas")},
    {"dim": "D02", "cang": "C02", "intent": "生理信号采集与稳态估计",
     "main": "wearable health data pipeline dashboard",
     "expand": ("sensor ingestion", "state estimation", "kalman filter"),
     "exclude": ("medical device cert",)},
    {"dim": "D03", "cang": "C03", "intent": "消息路由、编排、链路可观测（含基座元层）",
     "main": "agent orchestration framework routing observability",
     "expand": ("message bus", "distributed tracing", "workflow engine",
                "pub/sub", "event-driven architecture", "state checkpoint",
                "queue broker", "trace propagation"),
     "exclude": ("closed-source",)},  # V61 P2：品类词+能力词双类扩容（真跑回执：
     # "message bus"字面零召回实证——补 pub/sub、event-driven 等能力词 6-8 条）
    {"dim": "D04", "cang": "C04", "intent": "亲缘结构与代际关系建模",
     "main": "genealogy family tree software open source",
     "expand": ("relationship graph", "kinship", "ancestry data"),
     "exclude": ("commercial genealogy",)},
    {"dim": "D05", "cang": "C05", "intent": "知识内化、间隔复习、辅导",
     "main": "spaced repetition learning system open source",
     "expand": ("knowledge graph tutor", "LLM tutoring", "Anki-like"),
     "exclude": ("paywalled content",)},
    {"dim": "D06", "cang": "C06", "intent": "能力—岗位匹配与履历解析",
     "main": "skill taxonomy job matching resume parser",
     "expand": ("career recommendation", "competency framework"),
     "exclude": ("recruiting saas",)},
    {"dim": "D07", "cang": "C07", "intent": "个人财务与资产配置追踪",
     "main": "personal finance management open source",
     "expand": ("portfolio tracker", "accounting", "budget app"),
     "exclude": ("brokerage integration only",)},
    {"dim": "D08", "cang": "C08", "intent": "生成式创作与作品沉淀",
     "main": "generative art creative writing open source",
     "expand": ("image generation", "story generation", "creative pipeline"),
     "exclude": ("adult content",)},
    {"dim": "D09", "cang": "C09", "intent": "人际网络分析与社群图谱",
     "main": "social network analysis open source toolkit",
     "expand": ("graph community detection", "CRM open source", "contact graph"),
     "exclude": ("marketing crm",)},
    {"dim": "D10", "cang": "C10", "intent": "情绪与情感计算识别",
     "main": "emotion recognition affective computing open source",
     "expand": ("sentiment analysis", "speech emotion", "multimodal emotion"),
     "exclude": ("surveillance",)},
    {"dim": "D11", "cang": "C11", "intent": "目标、规划、价值与推理",
     "main": "LLM agent planning reasoning open source",
     "expand": ("goal decomposition", "value alignment", "task planner"),
     "exclude": ("benchmark-only",)},
    {"dim": "D12", "cang": "C12", "intent": "环境感知与空间建模",
     "main": "home automation spatial mapping open source",
     "expand": ("indoor localization", "GIS", "digital twin environment"),
     "exclude": ("vendor lock-in",)},
    {"dim": "D13", "cang": "C13", "intent": "节律、时序预测与调度",
     "main": "time series forecasting scheduling open source",
     "expand": ("cron workflow", "chronobiology", "circadian data"),
     "exclude": ("cloud scheduler",)},
    {"dim": "D14", "cang": "C14", "intent": "技能库、插件化与能力复用",
     "main": "plugin framework skill library open source",
     "expand": ("code generation", "tool calling", "capability registry"),
     "exclude": ("monolithic",)},
    {"dim": "D15", "cang": "C15", "intent": "异常检测、事故与混沌演练",
     "main": "anomaly detection chaos engineering open source",
     "expand": ("incident response", "fault injection", "observability alerting"),
     "exclude": ("enterprise paid",)},
    {"dim": "D16", "cang": "C16", "intent": "冥想、内省与反思记录",
     "main": "meditation mindfulness journaling open source",
     "expand": ("self-reflection app", "breath training", "contemplative"),
     "exclude": ("religious doctrine",)},
    {"dim": "D17", "cang": "C17", "intent": "制度、治理与合规知识",
     "main": "governance policy compliance open source",
     "expand": ("civic tech", "regulatory knowledge base", "audit framework"),
     "exclude": ("political campaign",)},
    {"dim": "D18", "cang": "C18", "intent": "全局可观测、宏观知识图谱（含总枢镜像）",
     "main": "knowledge graph observability digital twin open source",
     "expand": ("global topology", "world model", "astronomy data"),
     "exclude": ("proprietary dataset",)},
)

PER_DIM_TARGETS = 10  # 每维取 10 个头部项目
TOTAL_EXPECTED = 18 * PER_DIM_TARGETS  # 180（设计上限——实际可能小于，须如实说明）


def dim_of(cang_id: str) -> Optional[Dict[str, Any]]:
    return next((d for d in DIMENSIONS if d["cang"] == cang_id), None)


def check_dimensions() -> Dict[str, Any]:
    """搜索网校验：18 维齐/一仓一维与 C18 一致/扩展词>=2/排除词>=1/N19 不占维。"""
    problems: List[str] = []
    if len(DIMENSIONS) != 18:
        problems.append("维度!=18")
    cang_ids = [d["cang"] for d in DIMENSIONS]
    if sorted(cang_ids) != sorted(c["id"] for c in C18_NUMBERING):
        problems.append("维度仓集合与 C18 不一致（一仓一维破坏）")
    for d in DIMENSIONS:
        if len(d["expand"]) < 2:
            problems.append("{} 扩展词不足".format(d["dim"]))
        if not d["exclude"]:
            problems.append("{} 无排除词".format(d["dim"]))
        if not (d["intent"] and d["main"]):
            problems.append("{} 意图或主查询空洞".format(d["dim"]))
    return {"pass": not problems, "problems": problems, "dims": len(DIMENSIONS),
            "per_dim": PER_DIM_TARGETS, "total_expected": TOTAL_EXPECTED,
            "note": "N19 基座元层不占维（检索需求并入 D03/D18——素材口径采信）；与 V59 D1-D5 双编号体系并存（问域 vs 头部检索，零填充可区分）"}


# ---------------------------------------------------------------------------
# 四、头部目标判定口径（四指标权重 + 硬门槛 + 降权——禁止自由发挥）
# ---------------------------------------------------------------------------

SCORE_WEIGHTS: Dict[str, float] = {
    "stars": 0.40, "forks": 0.15, "recency": 0.20,
    "contributors": 0.15, "citation": 0.10,
}
RECENCY_DECAY_MONTHS = 24  # 超过视为衰减

# ---------------------------------------------------------------------------
# 四·甲 V61 P3：归一化公式（量纲统一——修"stars 一家说了算"）
# ---------------------------------------------------------------------------

# 归一化基准（确定性常量，不依赖同批候选集——独立可复算）
NORM_REFS: Dict[str, int] = {
    "stars": 100000,        # log10(1+100000)≈5：十万星满格
    "forks": 10000,         # 万 fork 满格
    "contributors": 500,    # 线性上限截断
}

# P4 贡献者数据源口径（真跑回执：匿名 REST 34/34 全 403——唯一可得路径）
CONTRIBUTOR_SOURCE: Dict[str, str] = {
    "primary": "tokened REST GET /repos/{owner}/{repo}/contributors?per_page=1"
               " 读 Link header 页数（有 token 时唯一可靠口径）",
    "unavailable": "无 token / 403 时置 null 并 verify_status=unverified"
                   "（禁估算纪律已拦——豆包端原话'真的拦住了我编数的手'）",
    "rejected": "README 徽章目测/网页近似值——非结构化不可复算，一律不采",
}

# P5 榜单引用白名单源（采集方式定义——修"私下从未被定义"）
CITATION_SOURCES: Tuple[str, ...] = (
    "awesome-* 列表（awesome-selfhosted 等在册条目）",
    "GitHub Trending 历史可见（trending 收录即计）",
    "官方生态文档/框架官方推荐页引用",
)
CITATION_COLLECTION = "URL 检索确认+来源 URL 登记进 citation_sources 字段，二值化（>=1 白名单源=1）"


def norm_value(kind: str, value: Optional[float]) -> Optional[float]:
    """单指标归一化到 [0,1]（确定性：只依赖候选自身，不依赖同批集合）。

    stars/forks：对数归一 log10(1+v)/log10(1+ref)（量纲压平——修 P3）；
    contributors：线性上限截断 min(v,ref)/ref；
    citation：白名单源二值化（0/1）。
    """
    if value is None or value < 0:
        return None
    v = float(value)
    if kind in ("stars", "forks"):
        ref = NORM_REFS[kind]
        import math as _m
        n = _m.log10(1.0 + v) / _m.log10(1.0 + ref)
        return round(min(n, 1.0), 4)
    if kind == "contributors":
        ref = NORM_REFS["contributors"]
        return round(min(v, ref) / ref, 4)
    if kind == "citation":
        return 1.0 if v >= 1 else 0.0
    raise ValueError("未知指标：{}".format(kind))


def recency_score(months: Optional[float]) -> Optional[float]:
    """近期活跃度：越近越高，线性衰减至 24 个月归零；未知返回 None（禁估算）。"""
    if months is None or months < 0:
        return None
    if months >= RECENCY_DECAY_MONTHS:
        return 0.0
    return round(1.0 - months / RECENCY_DECAY_MONTHS, 4)


def composite_score(candidate: Dict[str, Any]) -> Optional[float]:
    """综合分 = Σ w_i * norm_i ∈ [0,1]（V61 P3 修订：归一化后加权）。

    0.40*norm(stars) + 0.15*norm(forks) + 0.20*recency
    + 0.15*norm(contributors) + 0.10*citation。
    反幻觉纪律不变：任一指标未知（None）即整体返回 None（无法确认的数值
    填 null 并标 unverified——素材硬约束原文），禁止估算填数。
    """
    parts = {}
    for key in ("stars", "forks", "contributors", "citation"):
        n = norm_value(key, candidate.get(key))
        if n is None:
            return None
        parts[key] = n
    r = recency_score(candidate.get("last_commit_months"))
    if r is None:
        return None
    score = (SCORE_WEIGHTS["stars"] * parts["stars"]
             + SCORE_WEIGHTS["forks"] * parts["forks"]
             + SCORE_WEIGHTS["recency"] * r
             + SCORE_WEIGHTS["contributors"] * parts["contributors"]
             + SCORE_WEIGHTS["citation"] * parts["citation"])
    return round(score, 4)


# ---------------------------------------------------------------------------
# 四·乙 V61 P6：语义门槛两段式（先语义后热度——治本，碳基裁定采 B）
# ---------------------------------------------------------------------------

REL_MIN_HITS = 2  # 意图关键词最低命中数（不过门槛直接 OUT）

# 真跑偏题案例（A 榜第一 122903★ 编码智能体 IDE——压过所有真相关项目）
OFF_TOPIC_CASE = {"repo": "stablyai/orca", "stars": 122903,
                  "desc": "coding agent IDE for autonomous software development"}


def dim_keywords(dim_id: str) -> Tuple[str, ...]:
    """维度意图关键词表（确定性派生：主查询分词+扩展词+意图词，去停用词）。

    机制：打分只在"和本维相关"的候选内排序（修 P6——评分只有热度没有
    相关性，A 榜第一名偏题的根因）。
    """
    d = next((x for x in DIMENSIONS if x["dim"] == dim_id), None)
    if d is None:
        raise ValueError("未知维度：{}".format(dim_id))
    stop = {"for", "and", "the", "a", "of", "with", "to", "in", "on",
            "open", "source", "software"}
    words = set()
    for w in d["main"].lower().replace("-", " ").split():
        if len(w) >= 3 and w not in stop:
            words.add(w)
    for e in d["expand"]:
        for w in e.lower().replace("/", " ").replace("-", " ").split():
            if len(w) >= 3 and w not in stop:
                words.add(w)
    return tuple(sorted(words))


def relevance_hits(candidate_or_text: Any, dim_id: str) -> int:
    """候选对维度关键词的命中数（确定性：描述+仓名+topics 三源合并文本）。

    匹配口径：大小写不敏感子串；长词（>=8 字符）追加 6 字符词干前缀匹配
    （orchestration↔orchestrating/observability↔observing 类形态变体）。
    """
    d = next((x for x in DIMENSIONS if x["dim"] == dim_id), None)
    if d is None:
        raise ValueError("未知维度：{}".format(dim_id))
    if isinstance(candidate_or_text, str):
        text = candidate_or_text.lower()
    else:
        c = candidate_or_text
        desc = c.get("desc") or c.get("official_desc") or ""
        repo = c.get("repo") or ""
        topics = c.get("topics") or []
        text = " ".join([repo, desc] + list(topics)).lower()
    hits = 0
    for k in dim_keywords(dim_id):
        if k in text or (len(k) >= 8 and k[:6] in text):
            hits += 1
    return hits


def relevance_gate(candidate: Dict[str, Any], dim_id: str) -> Dict[str, Any]:
    """语义门槛：hits >= REL_MIN_HITS 放行，否则 OUT（热度再高也拦）。

    匹配面=描述+仓名+topics 三源（真跑 B 榜项目实证：仅描述一面过严，
    编排/可观测类项目常把意图词放 topics）。
    """
    hits = relevance_hits(candidate, dim_id)
    return {"verdict": "IN" if hits >= REL_MIN_HITS else "OUT",
            "hits": hits, "min_hits": REL_MIN_HITS,
            "note": "先语义后热度——不过语义门槛的候选不进入综合分排序（修 P6 偏题）"}


def rank_candidates(candidates: List[Dict[str, Any]],
                    dim_id: str) -> Dict[str, Any]:
    """两段式排名：①relevance 门槛（OUT 直接出局留痕）②综合分降序。

    综合分 None（指标未知）者沉底保留不淘汰（honest——unverified 不冒充
    可排序）；平分按 repo 名排序（确定性）。
    """
    gate_log: List[Dict[str, Any]] = []
    passed: List[Dict[str, Any]] = []
    for c in candidates:
        g = relevance_gate(c, dim_id)
        entry = {"repo": c.get("repo"), "verdict": g["verdict"], "hits": g["hits"]}
        gate_log.append(entry)
        if g["verdict"] == "IN":
            passed.append(c)
    scored = []
    for c in passed:
        s = composite_score(c)
        scored.append((s if s is not None else -1.0, c, s))
    scored.sort(key=lambda t: (-t[0], t[1].get("repo", "")))
    return {"ranked": [c for _, c, _ in scored],
            "scores": [s for _, _, s in scored],
            "gate_log": gate_log,
            "passed": len(passed), "rejected": len(candidates) - len(passed),
            "note": "先语义后热度；None 分沉底保留（unverified 不冒充可排序）"}


def hard_gate(candidate: Dict[str, Any]) -> Dict[str, Any]:
    """硬门槛淘汰（不满足直接淘汰，禁止自由发挥）：
    ①可访问 Git 仓库+README/描述；②开源许可证（无 license 标注 license:none
    并降权——降权不淘汰）；③非纯教程/纯清单/纯数据集（此类最多保留 2 席并
    标注类型）；④非镜像、非 fork 副本、非归档（archived 直接淘汰）。
    """
    problems: List[str] = []
    if candidate.get("archived"):
        problems.append("archived（直接淘汰）")
    if candidate.get("is_mirror") or candidate.get("is_fork_copy"):
        problems.append("镜像/fork 副本（直接淘汰）")
    if not candidate.get("readme_or_desc"):
        problems.append("无 README/无描述不可访问（直接淘汰）")
    demoted = candidate.get("license") in (None, "", "none")
    obj_type = candidate.get("obj_type", "software")
    capped = obj_type in ("tutorial", "list", "dataset")
    return {"verdict": "OUT" if problems else ("KEEP" if not capped else "KEEP-CAPPED"),
            "problems": problems, "license_demoted": demoted,
            "obj_type": obj_type, "capped": capped,
            "note": "无 license 降权不淘汰；清单/数据集最多 2 席并标注类型（素材口径）"}


def check_scoring() -> Dict[str, Any]:
    """判定口径校验（V61 修订）：五权重和=1/衰减口径/归一化界/禁估算/偏题拦截。"""
    problems: List[str] = []
    total = round(sum(SCORE_WEIGHTS.values()), 6)
    if total != 1.0:
        problems.append("权重和!=1（实 {}）".format(total))
    if recency_score(24.0) != 0.0 or recency_score(0.0) != 1.0:
        problems.append("衰减口径错误")
    c = {"stars": 60807, "forks": 8000, "contributors": 300, "citation": 1,
         "last_commit_months": 6}
    s = composite_score(c)
    if s is None or not (0.0 <= s <= 1.0):
        problems.append("综合分不在 [0,1]（归一化失效）")
    if composite_score(c) != composite_score(c):
        problems.append("综合分非确定性")
    if composite_score({"stars": None}) is not None:
        problems.append("未知指标未返回 None（违反禁估算）")
    # P6 偏题案例固化：A 榜第一 stablyai/orca（编码 IDE）必须被语义门槛拦下
    g = relevance_gate(OFF_TOPIC_CASE, "D03")
    if g["verdict"] != "OUT":
        problems.append("偏题案例未拦截（stablyai/orca 应 OUT，实 hits={}）".format(g["hits"]))
    return {"pass": not problems, "problems": problems,
            "weights": dict(SCORE_WEIGHTS), "decay_months": RECENCY_DECAY_MONTHS,
            "norm_refs": dict(NORM_REFS), "rel_min_hits": REL_MIN_HITS,
            "contributor_source": CONTRIBUTOR_SOURCE["primary"],
            "citation_sources": len(CITATION_SOURCES)}


# ---------------------------------------------------------------------------
# 五、提示词模板（变量注入 + 反幻觉硬约束——交给抓取智能体）
# ---------------------------------------------------------------------------

_PROMPT_TEMPLATE = """# 角色
你是 HoloAeon 项目的开源情报抓取智能体，任务是在 GitHub 等开源平台上，
按指定维度检索"高星高关注"的真实项目，并把每个项目的实质压缩成 1-2 句话定义。

# 本次任务变量
维度ID：{DIM_ID}
维度名称：{DIM_NAME}
对应仓：{CANG_NAME}
检索意图：{INTENT}
主查询：{MAIN_QUERY}
扩展查询：{EXPAND_QUERIES}
排除条件：{EXCLUDE}
返回数量：{PER_DIM}                   # 固定 10 条，不足则如实说明并给出实际条数
排序口径：综合分 = 0.40*stars + 0.15*forks + 0.20*近期活跃度 + 0.15*贡献者数 + 0.10*榜单引用
抓取时间：{SNAPSHOT_TIME}    # 统一时间戳，所有指标注明"截至该时间"

# 执行步骤（严格按序，不得跳步）
1. 用主查询 + 扩展查询在 GitHub 检索，合并去重（按仓库全名 owner/repo 去重）。
   查询句法（V61 P1 规则——主查询整句禁直接使用）：
   - 整句七词会被 AND 分词压死（真跑实测 total_count=1）——禁整句单查；
   - 拆成 2-3 个引号短语组 + OR 连接（如 "agent orchestration" OR
     "workflow engine" OR "message bus"）；
   - 每组词数<=3，组内词从主查询与扩展词取；
   - 扩展词分双类：品类词（message bus 类——描述里少见，召回弱）与
     能力词（pub/sub、tracing、checkpoint 类——描述里常见，召回强），
     优先用能力词组。
2. 对每个候选采集：repo 全名、URL、stars、forks、最近提交日期、贡献者数、
   许可证、主要语言、一句话官方描述（原文）。
3. 应用硬门槛淘汰：不可访问、无 README、archived、纯镜像/fork、纯教程清单
   （数据集与清单最多保留 2 席并标注类型）。
4. 按综合分排序，取前 {PER_DIM}；不足 {PER_DIM} 条时如实说明缺口原因。
5. 对每个入选项目写"实质定义"：1-2 句，每句不超过 40 个汉字，
   必须同时回答"它是什么"和"它解决什么问题"。
6. 标注与本次维度的映射关系：可吸收（架构思路/技能/评测方法）、
   需扬弃（重依赖、非确定性、外部服务锁定、许可风险）、或仅参考。
7. 输出前自检：URL 是否真实、指标是否来自抓取而非推测、定义是否照抄原文。

# 实质定义的压缩规则（硬约束）
- 禁止照抄 README 原句，必须改写压缩。
- 禁止营销词：强大、领先、一站式、赋能、革命性等一律删除。
- 禁止把"支持很多语言/框架"当作实质，要写核心机制。
- 若项目定位模糊，写"定位不明"并给出判断依据，不要编造。
- 中文输出，专有名词与仓库名保留原文。

# 输出格式（严格 JSON，不要额外解释）
{{
  "dim_id": "{DIM_ID}",
  "cang": "{CANG_NAME}",
  "snapshot_time": "{SNAPSHOT_TIME}",
  "queries_used": ["..."],
  "results": [
    {{
      "rank": 1,
      "repo": "owner/repo",
      "url": "https://github.com/owner/repo",
      "stars": 0,
      "forks": 0,
      "last_commit": "YYYY-MM-DD",
      "contributors": 0,
      "license": "MIT",
      "language": "Python",
      "official_desc": "官方描述原文",
      "essence": "第一句：它是什么。第二句：它解决什么问题。",
      "dimension_mapping": "可吸收|需扬弃|仅参考",
      "absorb_form": "可吸收时写明吸收形态：架构思路/接口形态/评测方法",
      "reject_reason": "需扬弃时写明原因，否则 null",
      "verify_status": "verified|unverified"
    }}
  ],
  "shortfall": "若不足 {PER_DIM} 条，说明原因；否则 null"
}}

# 反幻觉硬约束（违反即任务失败）
- 只输出你确实检索到的仓库，不得凭记忆补全。
- 无法确认的数值填 null 并把 verify_status 设为 unverified，禁止估算填数。
- 不得输出不存在的 URL；不确定是否存在的仓库直接丢弃。
- 同一维度内不得出现同一 owner/repo 的重复条目。
- 若检索工具不可用，直接返回 {{"error": "search_unavailable"}}，不要伪造结果。
"""

ESSENCE_MARKETING_WORDS: Tuple[str, ...] = ("强大", "领先", "一站式", "赋能", "革命性")
ESSENCE_MAX_SENTENCES = 2
ESSENCE_MAX_CHARS = 40


def build_prompt(dim_id: str, snapshot_time: str) -> str:
    """按维度注入变量，产出交抓取智能体的完整提示词（确定性：同输入同文本）。"""
    d = next((x for x in DIMENSIONS if x["dim"] == dim_id), None)
    if d is None:
        raise ValueError("未知维度：{}".format(dim_id))
    cang = next(c for c in C18_NUMBERING if c["id"] == d["cang"])
    dim_name = "{}-{}".format(cang["domain"], d["intent"][:12])
    return _PROMPT_TEMPLATE.format(
        DIM_ID=d["dim"], DIM_NAME=dim_name, CANG_NAME=cang["repo"],
        INTENT=d["intent"], MAIN_QUERY=d["main"],
        EXPAND_QUERIES="、".join(d["expand"]), EXCLUDE="、".join(d["exclude"]),
        PER_DIM=PER_DIM_TARGETS, SNAPSHOT_TIME=snapshot_time)


def check_essence(essence: str) -> Dict[str, Any]:
    """实质定义压缩规则校验：1-2 句/每句<=40 汉字/无营销词/非照抄官方描述。"""
    problems: List[str] = []
    sentences = [s for s in essence.replace("？", "。").replace("！", "。").split("。") if s]
    if not (1 <= len(sentences) <= ESSENCE_MAX_SENTENCES):
        problems.append("句数不在 1-2（实 {}）".format(len(sentences)))
    for s in sentences:
        if len(s) > ESSENCE_MAX_CHARS:
            problems.append("单句超 40 字：{}".format(s[:20]))
    for w in ESSENCE_MARKETING_WORDS:
        if w in essence:
            problems.append("营销词违禁：{}".format(w))
    return {"pass": not problems, "problems": problems}


def check_template() -> Dict[str, Any]:
    """模板校验（V61 修订）：确定性/反幻觉约束齐/18 维可注入/查询句法规则在。"""
    problems: List[str] = []
    p1 = build_prompt("D03", "2026-11-12T09:00:00")
    p2 = build_prompt("D03", "2026-11-12T09:00:00")
    if p1 != p2:
        problems.append("模板非确定性")
    for marker in ("不得凭记忆补全", "禁止估算填数", "不要伪造结果", "search_unavailable"):
        if marker not in p1:
            problems.append("反幻觉约束缺失：{}".format(marker))
    for d in DIMENSIONS:
        try:
            build_prompt(d["dim"], "T0")
        except ValueError as e:
            problems.append("注入失败 {}：{}".format(d["dim"], e))
    if "holoaeon-c03-meridian" not in p1:
        problems.append("D03 注入未含真实仓名")
    for marker in ("禁整句单查", "OR 连接", "能力词"):
        if marker not in p1:
            problems.append("V61 查询句法规则缺失：{}".format(marker))
    return {"pass": not problems, "problems": problems}


# ---------------------------------------------------------------------------
# 五·乙 V61：B 榜真跑结果入仓（data/searchnet_d03_b.json——验证批成果落盘）
# ---------------------------------------------------------------------------

D03_B_PATH = ("data", "searchnet_d03_b.json")


def load_d03_b() -> Dict[str, Any]:
    """加载 D03 经络维 B 榜真跑数据（豆包端 2026-11-12 验证批——10 条）。"""
    import json as _json
    import os as _os
    path = _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))),
                         *D03_B_PATH)
    with open(path, "r", encoding="utf-8") as fh:
        return _json.load(fh)


def check_d03_b() -> Dict[str, Any]:
    """B 榜校验：10 条齐/全员 unverified 诚实（contributors 缺不冒充 verified）/
    许可证三态含 NOASSERTION 降权口径/偏题案例不在榜（A 榜第一被语义门槛证伪）。"""
    problems: List[str] = []
    try:
        data = load_d03_b()
    except (OSError, ValueError) as e:
        return {"pass": False, "problems": ["B 榜数据加载失败：{}".format(e)]}
    results = data.get("results", [])
    if len(results) != 10:
        problems.append("B 榜!=10 条（实 {}）".format(len(results)))
    for r in results:
        if not r.get("repo") or r.get("stars") is None:
            problems.append("条目缺 repo/stars：{}".format(r.get("repo")))
        if r.get("verify_status") != "unverified":
            problems.append("verify_status 应全 unverified：{}".format(r.get("repo")))
        if r.get("contributors") is not None:
            problems.append("contributors 应全 null（403 实测未估算）：{}".format(r.get("repo")))
    repos = [r.get("repo") for r in results]
    if "stablyai/orca" in repos:
        problems.append("偏题案例 stablyai/orca 不得入 B 榜")
    if len(set(repos)) != len(repos):
        problems.append("B 榜跨条目重复")
    legs = {r.get("leg") for r in results}
    if not legs <= {"编排", "总线", "可观测"}:
        problems.append("腿分类非法：{}".format(sorted(legs)))
    return {"pass": not problems, "problems": problems, "count": len(results),
            "legs": sorted(legs), "snapshot": data.get("snapshot_time"),
            "note": "B 榜=豆包端真跑回执实录（rank 序=回执原序——人工混合判序如实保留）；essence 仅 kafka 一条随回执全文给出，其余 null 零虚构"}


# ---------------------------------------------------------------------------
# 六、180 目标汇总结构（18 份 JSON 合并 + 跨维去重 + 覆盖报告）
# ---------------------------------------------------------------------------

AGGREGATE_REQUIRED: Tuple[str, ...] = (
    "project", "snapshot_time", "dims", "per_dim", "total_expected",
    "total_actual", "records", "cross_dim_duplicates", "coverage_report",
)
DIM_RECORD_REQUIRED: Tuple[str, ...] = (
    "dim_id", "cang", "snapshot_time", "queries_used", "results", "shortfall",
)
RESULT_REQUIRED: Tuple[str, ...] = (
    "rank", "repo", "url", "stars", "forks", "last_commit", "contributors",
    "license", "language", "official_desc", "essence", "dimension_mapping",
    "verify_status",
)  # absorb_form/reject_reason 条件必填（可吸收/需扬弃时）


def resolve_duplicates(records: List[Dict[str, Any]]) -> Dict[str, Any]:
    """跨维去重：同一仓库跨维重复时保留"综合分最高"的那一维为主记录，
    其余维度写 see-also 引用不重复计数（平分时按维度编号小者为主——确定性）。"""
    by_repo: Dict[str, List[Dict[str, Any]]] = {}
    for r in records:
        by_repo.setdefault(r["repo"], []).append(r)
    dup_notes: List[Dict[str, Any]] = []
    kept: List[Dict[str, Any]] = []
    for repo, items in sorted(by_repo.items()):
        if len(items) == 1:
            kept.extend(items)
            continue
        scored = []
        for it in items:
            s = composite_score(it)
            scored.append((s if s is not None else -1.0, it))
        scored.sort(key=lambda t: (-t[0], t[1].get("dim_id", "D99")))
        main = scored[0][1]
        kept.append(main)
        dup_notes.append({"repo": repo,
                         "dims": [it.get("dim_id") for it in items],
                         "resolution": "保留主维 {}，其余标注 see-also".format(main.get("dim_id"))})
    return {"kept": kept, "duplicates": dup_notes,
            "total_actual": len(kept),
            "note": "去重不重复计数——实际总数可能小于 180，须在 coverage_report 如实说明（素材口径采信）"}


def validate_dim_record(record: Dict[str, Any]) -> Dict[str, Any]:
    """维度 JSON 校验（素材验收清单 1/3/4/5 条的机器口径）。"""
    problems: List[str] = []
    for f in DIM_RECORD_REQUIRED:
        if f == "shortfall":
            continue  # 素材模板原文："若不足 10 条说明原因；否则 null"——null 合法
        if f not in record or record[f] in (None, "", []):
            problems.append("维度记录缺字段或空值：{}".format(f))
    results = record.get("results") or []
    if not results and not record.get("shortfall"):
        problems.append("results 空且 shortfall 缺失（缺口原因必说明）")
    for r in results:
        for f in RESULT_REQUIRED:
            if f not in r:
                problems.append("结果项缺字段：{}".format(f))
        es = check_essence(r.get("essence", ""))
        problems.extend("essence：" + p for p in es["problems"])
        if r.get("essence") and r.get("official_desc") and r["essence"] == r["official_desc"]:
            problems.append("essence 照抄官方描述")
        mapping = r.get("dimension_mapping")
        if mapping == "可吸收" and not r.get("absorb_form"):
            problems.append("可吸收未写 absorb_form")
        if mapping == "需扬弃" and not r.get("reject_reason"):
            problems.append("需扬弃未写 reject_reason")
        if r.get("verify_status") not in ("verified", "unverified"):
            problems.append("verify_status 非法值")
        if any(v is None for k, v in r.items() if k in ("stars", "forks", "contributors")) \
                and r.get("verify_status") == "verified":
            problems.append("指标为 null 却标 verified（违反禁估算）")
    return {"pass": not problems, "problems": problems}


# ---------------------------------------------------------------------------
# 七、每天打捞日程（确定性周期——不建 cron，执行端按口径调度）
# ---------------------------------------------------------------------------

# D03 经络先行（ORG-02 硬约束同源：C03 未过 G-M 前禁止启动深化批次——先打捞
# 校准阈值，素材"其结果用于校准后续 17 维的筛选阈值"采信），其余按编号序。
SALVAGE_ORDER: Tuple[str, ...] = ("D03",) + tuple(
    d["dim"] for d in DIMENSIONS if d["dim"] != "D03"
)  # 18 维一轮

SALVAGE_CYCLE_DAYS = len(SALVAGE_ORDER)  # 18 天一轮


def day_plan(day_index: int) -> Dict[str, Any]:
    """每天打捞：第 day_index 天（1 起）的维度安排——一天一维，18 天一轮。"""
    if day_index < 1:
        raise ValueError("day_index 须>=1")
    dim = SALVAGE_ORDER[(day_index - 1) % SALVAGE_CYCLE_DAYS]
    d = next(x for x in DIMENSIONS if x["dim"] == dim)
    return {"day": day_index, "dim": dim, "cang": d["cang"],
            "cycle_round": (day_index - 1) // SALVAGE_CYCLE_DAYS + 1,
            "note": "一天一维 18 天一轮；D03 首日先行校准阈值（ORG-02 经络先行同源）"}


def schedule_report(days: int = 18) -> List[Dict[str, Any]]:
    return [day_plan(i) for i in range(1, days + 1)]


def check_schedule() -> Dict[str, Any]:
    problems: List[str] = []
    if SALVAGE_ORDER[0] != "D03":
        problems.append("D03 未先行")
    if len(SALVAGE_ORDER) != 18 or len(set(SALVAGE_ORDER)) != 18:
        problems.append("周期非 18 维或重复")
    if day_plan(1)["dim"] != "D03" or day_plan(18)["dim"] != "D18":
        problems.append("周期边界错误")
    if day_plan(19)["cycle_round"] != 2:
        problems.append("第二轮起点错误")
    return {"pass": not problems, "problems": problems,
            "cycle_days": SALVAGE_CYCLE_DAYS,
            "cadence_note": "节拍口径=知识更新600 先例（周一全量/每日增量）——本模块不建 cron，由执行端按口径调度"}


# ---------------------------------------------------------------------------
# 八、选择性吸纳与本地化适配（复用 V59 search_record 强制 schema 零复制）
# ---------------------------------------------------------------------------

# 本地化适配记录（充实 18 仓库的台账字段——素材选项 3 对齐口径）
ADAPTATION_REQUIRED: Tuple[str, ...] = (
    "仓", "槽", "吸收形态", "本地化改造说明", "验证",
)  # 槽=V59 CAPABILITY_SLOTS 之一；吸收形态=ASSIMILATION_FORMS 三者之一


def validate_adaptation(record: Dict[str, Any]) -> Dict[str, Any]:
    problems: List[str] = []
    for f in ADAPTATION_REQUIRED:
        if f not in record or record[f] in (None, "", []):
            problems.append("适配记录缺字段或空值：{}".format(f))
    if record.get("槽") and record["槽"] not in CAPABILITY_SLOTS:
        problems.append("槽不在 32 槽框架：{}".format(record.get("槽")))
    if record.get("吸收形态") and record["吸收形态"] not in ASSIMILATION_FORMS:
        problems.append("吸收形态非法（须三形态之一，禁 vendoring）")
    if record.get("仓") and record["仓"] not in (c["repo"] for c in C18_NUMBERING):
        problems.append("仓不在 18 仓：{}".format(record.get("仓")))
    return {"pass": not problems, "problems": problems}


def slot_enrichment_plan(dim_id: str) -> List[Dict[str, str]]:
    """一维→对应仓的能力槽充实计划：search_record 先行（无 search_record 的
    能力槽不得进入实现——V59 纪律），槽内细分逐条落 search_record 八字段。"""
    d = next((x for x in DIMENSIONS if x["dim"] == dim_id), None)
    if d is None:
        raise ValueError("未知维度：{}".format(dim_id))
    from .tensor_gate import claimed_slots
    cang = next(c for c in C18_NUMBERING if c["id"] == d["cang"])
    return [{"仓": cang["repo"], "槽": s,
             "前置": "search_record 八字段齐（{}）".format("、".join(SEARCH_RECORD_REQUIRED)),
             "吸收形态": "三选一（{}）——禁 vendoring".format("/".join(ASSIMILATION_FORMS))}
            for s in claimed_slots(cang["id"])]


def check_assimilation() -> Dict[str, Any]:
    """吸纳检查：search_record 八字段复用（V59 零复制）/三形态禁 vendoring/
    适配 schema 齐/槽充实计划一仓 2-3 槽与 V59 认领一致。

    双编号体系声明：打捞维 D01-D18=检索入口（本模块）；search_record 的
    "维度"字段=V59 五问 D1-D5（本体/能力/架构/数据/风险——打捞结果入库
    归类用）。两套编号语义不同并存不冲突。
    """
    problems: List[str] = []
    if len(SEARCH_RECORD_REQUIRED) != 8:
        problems.append("search_record 字段!=8")
    if len(ASSIMILATION_FORMS) != 3:
        problems.append("同化形态!=3")
    sample = {"仓": "holoaeon-c03-meridian", "维度": "D2", "查询": "q", "命中": "h",
              "取": "t", "舍": "s", "同化形态": "思维模型", "验证": "v"}
    if not validate_search_record(sample)["pass"]:
        problems.append("search_record 复用校验失败")
    plan = slot_enrichment_plan("D03")
    if not (2 <= len(plan) <= 3):
        problems.append("槽充实计划数不在 2-3（V59 认领口径）")
    for p in plan:
        if p["槽"] not in CAPABILITY_SLOTS:
            problems.append("计划槽非法：{}".format(p["槽"]))
    return {"pass": not problems, "problems": problems}


# ---------------------------------------------------------------------------
# 九、总闸（SalvageGate：九检查 + 指纹/探针/CLI）
# ---------------------------------------------------------------------------

# V61 修订改动清单（七毛病七修补+两新检查——回执逐条对应，如实留痕）
PATCH_SEVEN_FIXES: Tuple[Tuple[str, str], ...] = (
    ("P3 归一化公式", "stars/forks 对数归一+contributors 上限截断+citation 二值——综合分落 [0,1] 确定可复算"),
    ("P4 贡献者数据源", "tokened REST Link-header 唯一可得口径；403 时 null+unverified 禁估算"),
    ("P5 榜单引用采集方式", "白名单源（awesome-*/trending/官方生态文档）URL 确认+来源登记+二值化"),
    ("P6 语义门槛", "两段式先语义后热度：relevance_gate 命中门槛，stablyai/orca 偏题案例固化拦截"),
    ("P1 查询句法", "主查询禁整句 AND 压死——2-3 词引号短语组+OR 连接+品类词/能力词双类"),
    ("P2 扩展词扩容", "D03 扩至 8 条双类口径（pub/sub、event-driven 等能力词——真跑零召回实证）"),
    ("P7 CLI 修正", "--root 挂全部子命令+prompt 加 --dim 去 D03 硬编码"),
)


class SalvageGate:
    """打捞局总闸（V61 修订后九检查）：资产/名词/搜索网/判定口径（含归一化+
    语义门槛）/模板（含查询句法）/日程/吸纳/B 榜数据/修订清单。"""

    def __init__(self, root: Optional[str] = None) -> None:
        self.root = root
        self.checks = ("assets", "nouns", "dimensions", "scoring",
                       "template", "schedule", "assimilation",
                       "d03_b", "patch")

    def check_assets(self) -> Dict[str, Any]:
        return check_assets(self.root)

    def check_nouns(self) -> Dict[str, Any]:
        return check_nouns()

    def check_dimensions(self) -> Dict[str, Any]:
        return check_dimensions()

    def check_scoring(self) -> Dict[str, Any]:
        return check_scoring()

    def check_template(self) -> Dict[str, Any]:
        return check_template()

    def check_schedule(self) -> Dict[str, Any]:
        return check_schedule()

    def check_assimilation(self) -> Dict[str, Any]:
        return check_assimilation()

    def check_d03_b(self) -> Dict[str, Any]:
        return check_d03_b()

    def check_patch(self) -> Dict[str, Any]:
        problems: List[str] = []
        if len(PATCH_SEVEN_FIXES) != 7:
            problems.append("修订清单!=7 处")
        if len(CITATION_SOURCES) < 3:
            problems.append("榜单引用白名单源不足")
        if not CONTRIBUTOR_SOURCE.get("primary") or "Link header" not in CONTRIBUTOR_SOURCE["primary"]:
            problems.append("贡献者数据源口径缺失")
        if len(DIMENSIONS[2]["expand"]) < 6:
            problems.append("D03 扩展词未扩容至 6-8 条")
        if relevance_gate(OFF_TOPIC_CASE, "D03")["verdict"] != "OUT":
            problems.append("偏题拦截失效")
        return {"pass": not problems, "problems": problems,
                "fixes": [f[0] for f in PATCH_SEVEN_FIXES]}

    def self_check(self) -> Dict[str, Any]:
        results = {
            "assets": self.check_assets(),
            "nouns": self.check_nouns(),
            "dimensions": self.check_dimensions(),
            "scoring": self.check_scoring(),
            "template": self.check_template(),
            "schedule": self.check_schedule(),
            "assimilation": self.check_assimilation(),
            "d03_b": self.check_d03_b(),
            "patch": self.check_patch(),
        }
        return {
            "pass": all(r["pass"] for r in results.values()),
            "checks": {k: r["pass"] for k, r in results.items()},
            "problems": [p for r in results.values() for p in r.get("problems", [])],
        }

    def summary_report(self) -> Dict[str, Any]:
        sc = self.self_check()
        return {
            "ring": 23,
            "module": "salvage_gate",
            "patch": 1,
            "self_check": sc,
            "salvage_assets": len(SALVAGE_ASSETS),
            "noun_slots": NOUN_SLOTS_MEASURED,
            "dims": len(DIMENSIONS),
            "per_dim": PER_DIM_TARGETS,
            "total_expected": TOTAL_EXPECTED,
        }


def check_patch() -> Dict[str, Any]:
    """修订清单检查（模块级便捷入口）。"""
    return SalvageGate().check_patch()


def _now_iso() -> str:
    return datetime.datetime.now().isoformat(timespec="seconds")


def _sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def fingerprint() -> dict:
    return {
        "module": "salvage_gate",
        "ring": 23,
        "patch": 1,
        "salvage_assets": len(SALVAGE_ASSETS),
        "noun_slots": NOUN_SLOTS_MEASURED,
        "dims": len(DIMENSIONS),
        "per_dim": PER_DIM_TARGETS,
        "total_expected": TOTAL_EXPECTED,
        "cycle_days": SALVAGE_CYCLE_DAYS,
        "assimilation_forms": len(ASSIMILATION_FORMS),
        "sha16": _sha256("salvage_gate:v60:ring23")[:16],
    }


def probe(root: Optional[str] = None) -> dict:
    g = SalvageGate(root)
    return {
        "fingerprint": fingerprint(),
        "self_check": g.self_check(),
        "day1_plan": day_plan(1),
        "d03_prompt_head": build_prompt("D03", "T0").splitlines()[6:9],
        "sample_score": composite_score({"stars": 60807, "forks": 8000,
                                        "contributors": 300, "citation": 1,
                                        "last_commit_months": 6}),
        "off_topic_gate": relevance_gate(OFF_TOPIC_CASE, "D03")["verdict"],
        "d03_b_count": check_d03_b().get("count", -1),
        "dedup_sample": resolve_duplicates([
            {"repo": "o/r", "dim_id": "D03", "stars": 100, "forks": 10,
             "contributors": 5, "citation": 1, "last_commit_months": 6},
            {"repo": "o/r", "dim_id": "D18", "stars": 50, "forks": 5,
             "contributors": 2, "citation": 1, "last_commit_months": 6},
        ])["total_actual"],
    }


def _main(argv: List[str]) -> int:
    import argparse

    parser = argparse.ArgumentParser(prog="salvage_gate",
                                     description="打捞之王仓库端模块·打捞局（V60 ring23 + V61 修补批）")
    sub = parser.add_subparsers(dest="cmd")
    p_run = sub.add_parser("run", help="自检九检查+摘要（须 --root 实测资产）")
    p_run.add_argument("--root", default=None, help="打捞之王资产扫描根目录（必显式）")
    p_probe = sub.add_parser("probe", help="指纹+探针（日程/注入/评分/门槛/B 榜样例）")
    p_probe.add_argument("--root", default=None, help="资产扫描根目录（可选）")
    p_assets = sub.add_parser("assets", help="打捞之王资产自动匹配（须 --root）")
    p_assets.add_argument("--root", default=None, help="资产扫描根目录（必显式）")
    p_dims = sub.add_parser("dims", help="18 维搜索网一览")
    p_dims.add_argument("--root", default=None, help="资产扫描根目录（兼容位）")
    p_sched = sub.add_parser("schedule", help="每天打捞日程（18 天一轮）")
    p_sched.add_argument("--root", default=None, help="资产扫描根目录（兼容位）")
    p_prompt = sub.add_parser("prompt", help="输出指定维度的提示词模板（--dim）")
    p_prompt.add_argument("--dim", default="D03", help="维度编号（默认 D03）")
    p_prompt.add_argument("--root", default=None, help="资产扫描根目录（兼容位）")
    p_b = sub.add_parser("d03b", help="B 榜真跑数据一览（10 条）")
    p_b.add_argument("--root", default=None, help="资产扫描根目录（兼容位）")
    args = parser.parse_args(argv[1:] if len(argv) > 1 else ["run"])
    cmd = args.cmd or "run"
    ok = True
    if cmd == "run":
        rep = SalvageGate(getattr(args, "root", None)).summary_report()
        sc = rep["self_check"]
        print("[salvage_gate] self_check pass={} checks={}".format(sc["pass"], sc["checks"]))
        ok = sc["pass"]
    elif cmd == "probe":
        print(json.dumps(probe(getattr(args, "root", None)), ensure_ascii=False, indent=1))
    elif cmd == "assets":
        if not getattr(args, "root", None):
            print("assets 检查须显式 --root <工作区根>（不在默认路径猜测）")
            return 1
        r = check_assets(args.root)
        print(json.dumps({k: v for k, v in r.items() if k != "problems"} if r["pass"]
                          else r, ensure_ascii=False, indent=1))
        ok = r["pass"]
    elif cmd == "dims":
        for d in DIMENSIONS:
            print("  {} | {} | {} | {}".format(d["dim"], d["cang"], d["intent"], d["main"]))
        print("  合计 {} 维 × {} 目标 = {}（设计上限）".format(
            len(DIMENSIONS), PER_DIM_TARGETS, TOTAL_EXPECTED))
    elif cmd == "schedule":
        for p in schedule_report(18):
            print("  day {:>2} | {} | {} | round {}".format(
                p["day"], p["dim"], p["cang"], p["cycle_round"]))
    elif cmd == "d03b":
        data = load_d03_b()
        for r in data.get("results", []):
            print("  {:>2} | {:<38} | {:>6} | {:<12} | {}".format(
                r.get("rank"), r.get("repo"), r.get("stars"),
                r.get("license"), r.get("leg")))
        ok = check_d03_b()["pass"]
    else:  # prompt（V61 P7：--dim 可换维度，去 D03 硬编码）
        try:
            print(build_prompt(getattr(args, "dim", "D03"), "2026-11-12T09:00:00"))
        except ValueError as e:
            print("{}".format(e))
            return 1
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(_main(sys.argv))

```
````
### 块 B · tests/test_v61_salvage_patch.py（新增）（sha16=39ae9d4850ea6c07）

````markdown
```python
# -*- coding: utf-8 -*-
"""test_v61_salvage_patch —— V61 打捞局修补批真 unittest（ring23 patch1）。

八组：归一化公式/数据源口径/语义门槛/查询句法与扩展词/排名两段式/
B 榜数据入仓/CLI 修正/总闸九检查。
真实数据声明：B 榜 10 条与偏题案例均来自豆包端 D03 真跑回执实录
（2026-11-12 验证批），本套件以其固化回归——防七毛病复发。
"""

from __future__ import annotations

import unittest

from holoaeon.salvage_gate import (
    CITATION_COLLECTION,
    CITATION_SOURCES,
    CONTRIBUTOR_SOURCE,
    DIMENSIONS,
    NORM_REFS,
    OFF_TOPIC_CASE,
    PATCH_SEVEN_FIXES,
    REL_MIN_HITS,
    SalvageGate,
    build_prompt,
    check_d03_b,
    check_patch,
    check_scoring,
    composite_score,
    dim_keywords,
    fingerprint,
    load_d03_b,
    norm_value,
    probe,
    rank_candidates,
    recency_score,
    relevance_gate,
    relevance_hits,
    resolve_duplicates,
)


class TestNormFormula(unittest.TestCase):
    """一、P3 归一化公式（量纲统一——修 stars 一家说了算）。"""

    def test_norm_refs_declared(self):
        self.assertEqual(NORM_REFS["stars"], 100000)
        self.assertEqual(NORM_REFS["forks"], 10000)
        self.assertEqual(NORM_REFS["contributors"], 500)

    def test_norm_stars_log(self):
        import math
        expected = round(math.log10(1 + 60807) / math.log10(1 + 100000), 4)
        self.assertEqual(norm_value("stars", 60807), expected)

    def test_norm_stars_cap_at_one(self):
        self.assertEqual(norm_value("stars", 10 ** 9), 1.0)  # 上限截断

    def test_norm_forks_log(self):
        import math
        expected = round(math.log10(1 + 8000) / math.log10(1 + 10000), 4)
        self.assertEqual(norm_value("forks", 8000), expected)

    def test_norm_contributors_linear_cap(self):
        self.assertEqual(norm_value("contributors", 300), round(300 / 500, 4))
        self.assertEqual(norm_value("contributors", 900), 1.0)

    def test_norm_citation_binary(self):
        self.assertEqual(norm_value("citation", 1), 1.0)
        self.assertEqual(norm_value("citation", 0), 0.0)

    def test_norm_unknown_none(self):
        self.assertIsNone(norm_value("stars", None))
        self.assertIsNone(norm_value("contributors", -1))

    def test_norm_unknown_kind_raises(self):
        with self.assertRaises(ValueError):
            norm_value("watchers", 100)

    def test_norm_monotonic(self):
        self.assertLess(norm_value("stars", 100), norm_value("stars", 1000))

    def test_composite_in_unit_interval(self):
        for stars in (0, 100, 60807, 122903):
            s = composite_score({"stars": stars, "forks": 500, "contributors": 100,
                                 "citation": 1, "last_commit_months": 1})
            self.assertIsNotNone(s)
            self.assertTrue(0.0 <= s <= 1.0, stars)

    def test_composite_log_compression(self):
        # P3 实证口径：星数差 10 倍，综合分只差对数压缩比（非 10 倍raw差）
        big = composite_score({"stars": 122903, "forks": 50, "contributors": 50,
                               "citation": 1, "last_commit_months": 0})
        small = composite_score({"stars": 12290, "forks": 50, "contributors": 50,
                                 "citation": 1, "last_commit_months": 0})
        self.assertLess(big / small, 1.5)  # 对数归一压平量纲（修复前 raw 差≈10 倍权重差）

    def test_composite_deterministic(self):
        c = {"stars": 60807, "forks": 8000, "contributors": 300, "citation": 1,
             "last_commit_months": 6}
        self.assertEqual(composite_score(c), composite_score(c))

    def test_composite_unknown_still_none(self):
        for missing in ("stars", "forks", "contributors", "citation", "last_commit_months"):
            c = {"stars": 1, "forks": 1, "contributors": 1, "citation": 1,
                 "last_commit_months": 1}
            c[missing] = None
            self.assertIsNone(composite_score(c), missing)  # 禁估算纪律不动

    def test_recency_unchanged(self):
        self.assertEqual(recency_score(0.0), 1.0)
        self.assertEqual(recency_score(24.0), 0.0)


class TestDataSourceSpecs(unittest.TestCase):
    """二、P4/P5 数据源口径（贡献者 403 实测与榜单引用采集方式）。"""

    def test_contributor_source_primary(self):
        self.assertIn("Link header", CONTRIBUTOR_SOURCE["primary"])

    def test_contributor_source_unavailable_policy(self):
        self.assertIn("null", CONTRIBUTOR_SOURCE["unavailable"])
        self.assertIn("unverified", CONTRIBUTOR_SOURCE["unavailable"])

    def test_contributor_source_rejects_badges(self):
        self.assertIn("rejected", CONTRIBUTOR_SOURCE)
        self.assertIn("不采", CONTRIBUTOR_SOURCE["rejected"])

    def test_citation_sources_whitelist(self):
        self.assertTrue(len(CITATION_SOURCES) >= 3)
        joined = " ".join(CITATION_SOURCES)
        self.assertIn("awesome-", joined)
        self.assertIn("Trending", joined)

    def test_citation_collection_method(self):
        self.assertIn("URL 检索确认", CITATION_COLLECTION)
        self.assertIn("二值化", CITATION_COLLECTION)

    def test_check_scoring_reports_sources(self):
        r = check_scoring()
        self.assertTrue(r["pass"], r["problems"])
        self.assertIn("Link header", r["contributor_source"])
        self.assertTrue(r["citation_sources"] >= 3)
        self.assertEqual(r["rel_min_hits"], 2)
        self.assertIn("norm_refs", r)


class TestRelevanceGate(unittest.TestCase):
    """三、P6 语义门槛两段式（治本——碳基裁定采 B）。"""

    def test_rel_min_hits_two(self):
        self.assertEqual(REL_MIN_HITS, 2)

    def test_off_topic_case_registered(self):
        self.assertEqual(OFF_TOPIC_CASE["repo"], "stablyai/orca")
        self.assertEqual(OFF_TOPIC_CASE["stars"], 122903)

    def test_off_topic_blocked(self):
        # A 榜第一 122903★ 编码智能体 IDE——必须被拦（固化回归）
        g = relevance_gate({**OFF_TOPIC_CASE, "topics": ["coding-agent", "ide"]}, "D03")
        self.assertEqual(g["verdict"], "OUT")

    def test_off_topic_blocked_even_with_all_metrics(self):
        g = relevance_gate({**OFF_TOPIC_CASE, "forks": 900, "contributors": 400,
                            "citation": 1, "last_commit_months": 0,
                            "readme_or_desc": True}, "D03")
        self.assertEqual(g["verdict"], "OUT")  # 热度再高也拦

    def test_b_list_crewai_in(self):
        g = relevance_gate({"repo": "crewAIInc/crewAI",
                            "desc": "Framework for orchestrating role-playing AI agents",
                            "topics": ["agent", "orchestration"]}, "D03")
        self.assertEqual(g["verdict"], "IN")

    def test_b_list_kafka_in(self):
        g = relevance_gate({"repo": "apache/kafka",
                            "desc": "distributed log streaming platform",
                            "topics": ["event-streaming", "pub-sub", "message-broker"]}, "D03")
        self.assertEqual(g["verdict"], "IN")

    def test_b_list_jaeger_signoz_in(self):
        for repo, desc, topics in (
                ("jaegertracing/jaeger", "Distributed Tracing Platform", ["tracing", "monitoring"]),
                ("SigNoz/signoz", "open source observability", ["observability", "tracing", "metrics"])):
            g = relevance_gate({"repo": repo, "desc": desc, "topics": topics}, "D03")
            self.assertEqual(g["verdict"], "IN", repo)

    def test_dim_keywords_derived(self):
        kw = dim_keywords("D03")
        self.assertIn("orchestration", kw)
        self.assertIn("tracing", kw)
        self.assertIn("pub", kw)  # P2 能力词扩容后入键
        self.assertIn("event", kw)

    def test_dim_keywords_stopwords_removed(self):
        for dim in ("D01", "D05", "D18"):
            for w in dim_keywords(dim):
                self.assertNotIn(w, ("for", "and", "the", "open", "source"), w)

    def test_dim_keywords_unknown_dim_raises(self):
        with self.assertRaises(ValueError):
            dim_keywords("D19")

    def test_relevance_hits_text_mode(self):
        self.assertGreaterEqual(relevance_hits("workflow engine with tracing", "D03"), 2)

    def test_relevance_hits_zero_for_empty(self):
        self.assertEqual(relevance_hits("", "D03"), 0)
        self.assertEqual(relevance_hits({}, "D03"), 0)

    def test_relevance_hits_deterministic(self):
        c = {"repo": "x/y", "desc": "workflow engine", "topics": ["bus"]}
        self.assertEqual(relevance_hits(c, "D03"), relevance_hits(c, "D03"))

    def test_relevance_matches_repo_and_topics(self):
        g = relevance_gate({"repo": "o/workflow-engine", "desc": "", "topics": []}, "D03")
        self.assertGreaterEqual(g["hits"], 2)  # 仓名命中也算


class TestQuerySyntaxAndExpand(unittest.TestCase):
    """四、P1 查询句法 + P2 扩展词双类扩容。"""

    def test_prompt_contains_syntax_rules(self):
        p = build_prompt("D03", "T0")
        self.assertIn("禁整句单查", p)
        self.assertIn("OR 连接", p)
        self.assertIn("能力词", p)
        self.assertIn("total_count=1", p)  # 真跑实证留痕

    def test_d03_expand_expanded_to_eight(self):
        d03 = DIMENSIONS[2]
        self.assertEqual(d03["dim"], "D03")
        self.assertTrue(6 <= len(d03["expand"]) <= 8)
        self.assertIn("pub/sub", d03["expand"])
        self.assertIn("event-driven architecture", d03["expand"])

    def test_expand_kind_dual_note(self):
        d03 = DIMENSIONS[2]
        joined = " ".join(d03["expand"])
        self.assertIn("tracing", joined)  # 能力词
        self.assertIn("message bus", joined)  # 品类词保留

    def test_prompt_d03_lists_capability_words(self):
        p = build_prompt("D03", "T0")
        self.assertIn("pub/sub", p)
        self.assertIn("checkpoint", p)


class TestRankCandidates(unittest.TestCase):
    """五、两段式排名（先语义门槛后综合分）。"""

    def _cand(self, repo, desc, topics, stars, months=1):
        return {"repo": repo, "desc": desc, "topics": topics, "stars": stars,
                "forks": 100, "contributors": 50, "citation": 1,
                "last_commit_months": months, "readme_or_desc": True}

    def test_rank_filters_off_topic_first(self):
        cands = [
            self._cand("stablyai/orca", "coding agent IDE for autonomous development",
                       ["ide"], 122903),
            self._cand("jaegertracing/jaeger", "Distributed Tracing Platform",
                       ["tracing"], 23403),
        ]
        r = rank_candidates(cands, "D03")
        self.assertEqual(r["ranked"][0]["repo"], "jaegertracing/jaeger")
        self.assertEqual(r["rejected"], 1)

    def test_rank_order_by_composite(self):
        cands = [
            self._cand("a/small-rel", "workflow engine tracing", ["bus"], 100, months=0),
            self._cand("b/big-rel", "workflow engine tracing", ["bus"], 60000, months=12),
        ]
        r = rank_candidates(cands, "D03")
        self.assertEqual(r["ranked"][0]["repo"], "b/big-rel")

    def test_rank_none_score_sinks_not_dropped(self):
        cands = [
            self._cand("a/unknown-metric", "workflow engine tracing", ["bus"], None),
            self._cand("b/full-metric", "workflow engine tracing", ["bus"], 500),
        ]
        r = rank_candidates(cands, "D03")
        self.assertEqual(len(r["ranked"]), 2)  # None 沉底保留不淘汰
        self.assertEqual(r["ranked"][0]["repo"], "b/full-metric")
        self.assertIsNone(r["scores"][1])

    def test_rank_gate_log_complete(self):
        cands = [
            self._cand("stablyai/orca", "coding agent IDE", ["ide"], 122903),
            self._cand("a/rel", "workflow engine tracing", ["bus"], 100),
        ]
        r = rank_candidates(cands, "D03")
        self.assertEqual(len(r["gate_log"]), 2)
        self.assertEqual(r["gate_log"][0]["verdict"], "OUT")

    def test_rank_deterministic(self):
        cands = [
            self._cand("a/x", "workflow engine tracing", ["bus"], 100),
            self._cand("b/y", "workflow engine tracing", ["bus"], 100),
        ]
        r1, r2 = rank_candidates(cands, "D03"), rank_candidates(cands, "D03")
        self.assertEqual([c["repo"] for c in r1["ranked"]],
                         [c["repo"] for c in r2["ranked"]])

    def test_resolve_duplicates_uses_normalized_scores(self):
        hi = {"repo": "o/r", "dim_id": "D03", "stars": 60000, "forks": 8000,
              "contributors": 400, "citation": 1, "last_commit_months": 1}
        lo = {"repo": "o/r", "dim_id": "D18", "stars": 50, "forks": 5,
              "contributors": 2, "citation": 0, "last_commit_months": 20}
        r = resolve_duplicates([hi, lo])
        self.assertEqual(r["total_actual"], 1)
        self.assertIn("D03", r["duplicates"][0]["resolution"])


class TestD03BData(unittest.TestCase):
    """六、B 榜真跑数据入仓（验证批成果正式落盘）。"""

    def test_load_d03_b(self):
        data = load_d03_b()
        self.assertEqual(data["dim_id"], "D03")
        self.assertEqual(data["cang"], "holoaeon-c03-meridian")

    def test_ten_results(self):
        self.assertEqual(len(load_d03_b()["results"]), 10)

    def test_b_list_repos_match_receipt(self):
        repos = [r["repo"] for r in load_d03_b()["results"]]
        self.assertEqual(repos[0], "crewAIInc/crewAI")
        self.assertEqual(repos[1], "apache/kafka")
        self.assertEqual(repos[9], "microsoft/agent-framework")

    def test_b_list_stars_match_receipt(self):
        by_repo = {r["repo"]: r["stars"] for r in load_d03_b()["results"]}
        self.assertEqual(by_repo["crewAIInc/crewAI"], 60807)
        self.assertEqual(by_repo["apache/kafka"], 34214)
        self.assertEqual(by_repo["stablyai/orca" if False else "SigNoz/signoz"], 32598)

    def test_all_unverified_honest(self):
        for r in load_d03_b()["results"]:
            self.assertEqual(r["verify_status"], "unverified")
            self.assertIsNone(r["contributors"])  # 403 实测未估算

    def test_kafka_essence_recorded(self):
        by_repo = {r["repo"]: r for r in load_d03_b()["results"]}
        self.assertIn("分布式追加日志式事件平台", by_repo["apache/kafka"]["essence"])

    def test_essence_absent_is_null_not_fabricated(self):
        # 回执全文只给了 kafka 一条 essence——其余如实 null 零虚构
        nulls = [r["repo"] for r in load_d03_b()["results"] if r["essence"] is None]
        self.assertEqual(len(nulls), 9)

    def test_off_topic_not_in_b_list(self):
        repos = [r["repo"] for r in load_d03_b()["results"]]
        self.assertNotIn("stablyai/orca", repos)

    def test_license_three_states(self):
        licenses = {r["license"] for r in load_d03_b()["results"]}
        self.assertIn("NOASSERTION", licenses)  # FastGPT/SignOz——降权不淘汰口径

    def test_check_d03_b_pass(self):
        r = check_d03_b()
        self.assertTrue(r["pass"], r["problems"])
        self.assertEqual(r["count"], 10)
        self.assertEqual(sorted(r["legs"]), ["可观测", "总线", "编排"])


class TestCLIFix(unittest.TestCase):
    """七、P7 CLI 修正（--root 全子命令+prompt --dim）。"""

    def test_prompt_dim_switchable(self):
        p5 = build_prompt("D05", "T0")
        p13 = build_prompt("D13", "T0")
        self.assertIn("spaced repetition", p5)
        self.assertIn("time series forecasting", p13)

    def test_cli_prompt_with_dim(self):
        from holoaeon.salvage_gate import _main
        self.assertEqual(_main(["salvage_gate", "prompt", "--dim", "D11"]), 0)

    def test_cli_prompt_bad_dim_fails(self):
        from holoaeon.salvage_gate import _main
        self.assertEqual(_main(["salvage_gate", "prompt", "--dim", "D99"]), 1)

    def test_cli_root_on_all_subcommands(self):
        from holoaeon.salvage_gate import _main
        for cmd in ("dims", "schedule", "prompt", "d03b"):
            self.assertEqual(
                _main(["salvage_gate", cmd, "--root", "F:/doubaowork"]), 0, cmd)

    def test_cli_d03b_command(self):
        from holoaeon.salvage_gate import _main
        self.assertEqual(_main(["salvage_gate", "d03b"]), 0)

    def test_cli_probe_reports_off_topic(self):
        p = probe()
        self.assertEqual(p["off_topic_gate"], "OUT")
        self.assertEqual(p["d03_b_count"], 10)
        self.assertTrue(0.0 <= p["sample_score"] <= 1.0)


class TestGateNineChecks(unittest.TestCase):
    """八、总闸九检查 + 修订清单。"""

    def test_patch_seven_fixes_complete(self):
        self.assertEqual(len(PATCH_SEVEN_FIXES), 7)
        codes = [f[0] for f in PATCH_SEVEN_FIXES]
        for p in ("P1", "P2", "P3", "P4", "P5", "P6", "P7"):
            self.assertTrue(any(c.startswith(p) for c in codes), p)

    def test_check_patch_pass(self):
        r = check_patch()
        self.assertTrue(r["pass"], r["problems"])
        self.assertEqual(len(r["fixes"]), 7)

    def test_nine_checks_with_fixture_root(self):
        import os, shutil, tempfile
        root = tempfile.mkdtemp(prefix="salvage_fx_")
        try:
            for name in ("打捞之王600万1331x1331超级矩阵V3实战化_20261020",
                         "账号记忆打捞1331x1331多智能体矩阵V3实战化_20261023",
                         "向量海结构化打捞_20260926", "打捞之王部落"):
                os.makedirs(os.path.join(root, name), exist_ok=True)
            for fname in ("打捞之王定向矩阵金刚.md",
                          "千问端角色卡_打捞之王_V1.0_20260929.md",
                          "打捞600语义确认.md"):
                with open(os.path.join(root, fname), "w", encoding="utf-8") as fh:
                    fh.write("fx")
            sc = SalvageGate(root).self_check()
            self.assertTrue(sc["pass"], sc["problems"])
            self.assertEqual(len(sc["checks"]), 9)
        finally:
            shutil.rmtree(root, ignore_errors=True)

    def test_summary_report_patch_field(self):
        rep = SalvageGate().summary_report()
        self.assertEqual(rep["ring"], 23)
        self.assertEqual(rep["patch"], 1)

    def test_fingerprint_patch(self):
        fp = fingerprint()
        self.assertEqual(fp["ring"], 23)
        self.assertEqual(fp["patch"], 1)
        self.assertEqual(fp["total_expected"], 180)

    def test_fingerprint_deterministic(self):
        self.assertEqual(fingerprint(), fingerprint())


if __name__ == "__main__":
    unittest.main()

```
````
### 块 C · data/searchnet_d03_b.json（新增）（sha16=be754566557e70a9）

````markdown
```json
{
  "project": "HoloAeon SEARCHNET-01 D03",
  "dim_id": "D03",
  "cang": "holoaeon-c03-meridian",
  "batch": "V60-D03-VALIDATION",
  "snapshot_time": "2026-11-12T18:53:00",
  "source": "豆包端打捞局工程回执（打捞回执_D03经络维_20261112.md + d03_salvage_D03_20261112.json）——验证批实录，V61 正式入仓",
  "b_rationale": "A 榜按热度排序被证伪（第一名 stablyai/orca 122903★ 为编码智能体 IDE 偏题，且综合分五分量全空排不了序）；B 榜=豆包端人工混合判序的可交付 10 条（编排/总线/可观测三条腿）——rank 序=回执原序如实保留",
  "off_topic_a_rank1": {"repo": "stablyai/orca", "stars": 122903, "desc": "coding agent IDE for autonomous software development", "verdict": "偏题被拦（V61 relevance_gate 固化测试）"},
  "results": [
    {"rank": 1, "repo": "crewAIInc/crewAI", "stars": 60807, "forks": null, "contributors": null, "license": "MIT", "leg": "编排", "essence": null, "verify_status": "unverified"},
    {"rank": 2, "repo": "apache/kafka", "stars": 34214, "forks": null, "contributors": null, "license": "Apache-2.0", "leg": "总线", "essence": "分布式追加日志式事件平台。以分区日志承接生产与消费两端，解决高吞吐事件的持久化与多消费方解耦。", "verify_status": "unverified"},
    {"rank": 3, "repo": "labring/FastGPT", "stars": 30031, "forks": null, "contributors": null, "license": "NOASSERTION", "leg": "编排", "essence": null, "verify_status": "unverified"},
    {"rank": 4, "repo": "kestra-io/kestra", "stars": 30214, "forks": null, "contributors": null, "license": "Apache-2.0", "leg": "编排", "essence": null, "verify_status": "unverified"},
    {"rank": 5, "repo": "rocketride-org/rocketride-server", "stars": 20058, "forks": null, "contributors": null, "license": "MIT", "leg": "编排", "essence": null, "verify_status": "unverified"},
    {"rank": 6, "repo": "SigNoz/signoz", "stars": 32598, "forks": null, "contributors": null, "license": "NOASSERTION", "leg": "可观测", "essence": null, "verify_status": "unverified"},
    {"rank": 7, "repo": "deepset-ai/haystack", "stars": 26998, "forks": null, "contributors": null, "license": "Apache-2.0", "leg": "编排", "essence": null, "verify_status": "unverified"},
    {"rank": 8, "repo": "jaegertracing/jaeger", "stars": 23403, "forks": null, "contributors": null, "license": "Apache-2.0", "leg": "可观测", "essence": null, "verify_status": "unverified"},
    {"rank": 9, "repo": "pinpoint-apm/pinpoint", "stars": 13877, "forks": null, "contributors": null, "license": "Apache-2.0", "leg": "可观测", "essence": null, "verify_status": "unverified"},
    {"rank": 10, "repo": "microsoft/agent-framework", "stars": 14645, "forks": null, "contributors": null, "license": "MIT", "leg": "编排", "essence": null, "verify_status": "unverified"}
  ],
  "shortfall": null,
  "honesty": {
    "contributors": "全员 null——匿名 REST 34/34 全 403 实测，未估算未编造（豆包端原话：'不确定填 null 禁估算这条真的拦住了我编数的手'）",
    "essence": "仅 kafka 一条随回执全文给出实录；其余 9 条在豆包端 d03_salvage JSON 中已通过模板硬约束自检（每句<=40 汉字/2 句内/零营销词/未抄 README），但全文未随投喂给出——本文件如实置 null 零虚构",
    "forks_last_commit": "回执表格未给全量值，如实置 null；完整字段在豆包端 JSON"
  },
  "template_verdict": "当说明书合格，当评分尺不合格——七处毛病 V61 修补（P1 查询句法/P2 扩展词双类/P3 归一化公式/P4 贡献者数据源/P5 引用采集方式/P6 语义门槛/P7 CLI）；立住四条不动：反幻觉五条/压缩规则/硬门槛二进制/输出 schema",
  "seal": "潮起开门，潮落闭嘴"
}

```
````
### 块 D · tests/test_v60_salvage_gate.py（同步修订）（sha16=936696a1ae847040）

````markdown
```python
# -*- coding: utf-8 -*-
"""test_v60_salvage_gate —— V60 打捞之王仓库端模块真 unittest（ring23 打捞局）。

九组：资产自动匹配/名词穷举/搜索网/判定口径/提示词模板/汇总去重/日程/
吸纳本地化/总闸+CLI。
真实数据声明：资产身份（600万/600 双分身/记忆打捞/金刚/角色卡）为向量海
对账事实；测试以 fixture 资产树验证自动匹配机制（本机真根实测另由 CLI
--root 实跑留痕，见投喂包实测链）。
"""

from __future__ import annotations

import os
import shutil
import tempfile
import unittest

from holoaeon.salvage_gate import (
    ADAPTATION_REQUIRED,
    AGGREGATE_REQUIRED,
    DIMENSIONS,
    DIM_RECORD_REQUIRED,
    DOMAIN_NOUNS,
    ESSENCE_MARKETING_WORDS,
    KNOWN_CROSS_LAYER_NOUNS,
    MECHANISM_NOUNS,
    NOUN_DIM_COVERAGE,
    NOUN_SLOTS_MEASURED,
    PHASE_NOUNS,
    PER_DIM_TARGETS,
    RESULT_REQUIRED,
    SALVAGE_ASSETS,
    SALVAGE_CYCLE_DAYS,
    SALVAGE_ORDER,
    SCORE_WEIGHTS,
    STRUCTURAL_NOUNS,
    TOTAL_EXPECTED,
    SalvageGate,
    build_prompt,
    check_assets,
    check_assimilation,
    check_dimensions,
    check_essence,
    check_nouns,
    check_scoring,
    check_schedule,
    check_template,
    composite_score,
    day_plan,
    dim_of,
    discover_salvage_assets,
    fingerprint,
    hard_gate,
    probe,
    recency_score,
    resolve_duplicates,
    schedule_report,
    slot_enrichment_plan,
    validate_adaptation,
    validate_dim_record,
)
from holoaeon.c18_cluster import C18_NUMBERING
from holoaeon.tensor_gate import SEARCH_DIMENSIONS, SEARCH_RECORD_REQUIRED


def _mk(path: str, is_file: bool = False) -> None:
    if is_file:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write("fixture")
    else:
        os.makedirs(path, exist_ok=True)


class TestAssetDiscovery(unittest.TestCase):
    """一、打捞之王资产自动匹配（登记基座——指针纪律）。"""

    @classmethod
    def setUpClass(cls):
        cls.root = tempfile.mkdtemp(prefix="salvage_fx_")
        r = cls.root
        _mk(os.path.join(r, "打捞之王600万1331x1331超级矩阵V3实战化_20261020"))
        _mk(os.path.join(r, "账号记忆打捞1331x1331多智能体矩阵V3实战化_20261023"))
        _mk(os.path.join(r, "向量海", "03_知识角色库", "打捞之王部落"))
        _mk(os.path.join(r, "向量海", "台账与清单", "向量海结构化打捞_20260926"))
        _mk(os.path.join(r, "向量海", "02_源文件", "打捞之王定向矩阵金刚.md"), is_file=True)
        _mk(os.path.join(r, "向量海", "03_知识角色库", "打捞之王",
                         "千问端角色卡_打捞之王_V1.0_20260929.md"), is_file=True)
        _mk(os.path.join(r, "镜像区", "VECTOR-MATRIX", "打捞600语义确认.md"), is_file=True)
        _mk(os.path.join(r, "_历史工程归档", "打捞之王600万旧归档"))  # 应被跳过扫描

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.root, ignore_errors=True)

    def test_registry_ten_assets(self):
        self.assertEqual(len(SALVAGE_ASSETS), 10)

    def test_registry_unique_ids(self):
        ids = [a["id"] for a in SALVAGE_ASSETS]
        self.assertEqual(len(set(ids)), 10)

    def test_6m_identity_facts(self):
        a = next(x for x in SALVAGE_ASSETS if x["id"] == "sk6m_600m")
        self.assertEqual(a["sg_id"], "SG-MASTER-SALVAGE-KING-6M-1331x1331-SUPER-MAS-V3.0")
        self.assertTrue(a["required"])

    def test_600_twins_distinct(self):
        defect = next(x for x in SALVAGE_ASSETS if x["id"] == "defect_600")
        know = next(x for x in SALVAGE_ASSETS if x["id"] == "knowledge_600")
        self.assertEqual(defect["sg_id"], "SG-SALVAGE-KING-600-SUPER-MATRIX-V1.0")
        self.assertEqual(know["sg_id"],
                         "SG-UPGRADE-KNOWLEDGE-SALVAGE-KING-600AGENT-20260517")
        self.assertNotEqual(defect["sg_id"], know["sg_id"])  # 双分身不可混用

    def test_knowledge_600_authorized_landed(self):
        a = next(x for x in SALVAGE_ASSETS if x["id"] == "knowledge_600")
        self.assertIsNone(a["pattern"])  # 实体=本模块（授权落地）
        self.assertIn("授权落地", a["nature"])

    def test_discover_fixture_hits(self):
        m = discover_salvage_assets(self.root)
        self.assertTrue(m["sk6m_600m"])
        self.assertTrue(m["mem_salvage"])
        self.assertTrue(m["tribe"])
        self.assertTrue(m["diamond_log"])
        self.assertTrue(m["role_card"])
        self.assertTrue(m["structured_ledger"])
        self.assertTrue(m["semantics_600"])

    def test_discover_deterministic(self):
        self.assertEqual(discover_salvage_assets(self.root),
                         discover_salvage_assets(self.root))

    def test_discover_skips_underscore_dirs(self):
        m = discover_salvage_assets(self.root)
        for paths in m.values():
            for p in paths:
                self.assertNotIn("_历史工程归档", p)

    def test_discover_depth_three_found(self):
        m = discover_salvage_assets(self.root)
        self.assertTrue(any("打捞之王部落" in p for p in m["tribe"]))

    def test_check_assets_pass_on_fixture(self):
        r = check_assets(self.root)
        self.assertTrue(r["pass"], r["problems"])

    def test_check_assets_knowledge_state(self):
        r = check_assets(self.root)
        by_id = {a["id"]: a for a in r["assets"]}
        self.assertEqual(by_id["knowledge_600"]["state"], "authorized-landed")

    def test_check_assets_missing_required_fails(self):
        empty = tempfile.mkdtemp(prefix="salvage_empty_")
        try:
            r = check_assets(empty)
            self.assertFalse(r["pass"])
            self.assertTrue(r["problems"])
        finally:
            shutil.rmtree(empty, ignore_errors=True)

    def test_check_assets_unspecified_root_wait(self):
        r = check_assets(None)
        self.assertFalse(r["pass"])
        self.assertEqual(r["state"], "WAIT")  # 门禁三态：不替未来签字
        self.assertTrue(any("WAIT" in p or "未指定" in p for p in r["problems"]))

    def test_pointer_discipline_no_absolute_paths_in_code(self):
        import inspect
        from holoaeon import salvage_gate as sg
        src = inspect.getsource(sg)
        self.assertNotIn("F:/doubaowork", src)  # 仓内零本机路径硬编码
        self.assertNotIn("F:\\doubaowork", src)


class TestNouns(unittest.TestCase):
    """二、名词四层穷举（实测 65 位——素材声称 62 澄清留痕）。"""

    def test_65_slots_measured(self):
        self.assertEqual(NOUN_SLOTS_MEASURED, 65)

    def test_layers_measured_counts(self):
        self.assertEqual(len(STRUCTURAL_NOUNS), 11)  # 素材声称 10——实测列 11
        self.assertEqual(len(DOMAIN_NOUNS), 18)
        self.assertEqual(len(PHASE_NOUNS), 10)  # 素材声称 9——实测列 10
        self.assertEqual(len(MECHANISM_NOUNS), 26)  # 素材声称 25——实测列 26

    def test_domain_nouns_match_c18(self):
        self.assertEqual(DOMAIN_NOUNS, tuple(c["domain"] for c in C18_NUMBERING))

    def test_known_cross_layer_dup(self):
        self.assertEqual(KNOWN_CROSS_LAYER_NOUNS, ("全息镜像根",))  # 素材两层重复列举如实留痕

    def test_no_orphan_nouns(self):
        r = check_nouns()
        self.assertTrue(r["pass"], r["problems"])

    def test_coverage_dims_valid(self):
        valid = {"D{:02d}".format(i) for i in range(1, 19)} | {"ALL"}
        for noun, dims in NOUN_DIM_COVERAGE.items():
            for d in dims:
                self.assertIn(d, valid, "{}->{}".format(noun, d))

    def test_all_nouns_covered(self):
        all_nouns = set(STRUCTURAL_NOUNS) | set(DOMAIN_NOUNS) | set(PHASE_NOUNS) | set(MECHANISM_NOUNS)
        for n in all_nouns:
            self.assertTrue(n in NOUN_DIM_COVERAGE or n in DOMAIN_NOUNS,
                            "孤立名词：{}".format(n))

    def test_mechanism_nouns_full_set(self):
        for w in ("传导", "阻塞", "内化", "变现", "节律", "觉悟", "稳态",
                  "自组织相似性", "共同演化", "耗散结构式耦合"):
            self.assertIn(w, MECHANISM_NOUNS)


class TestDimensions(unittest.TestCase):
    """三、18 维搜索网（一仓一维，N19 基座元层不占维）。"""

    def test_18_dims(self):
        self.assertEqual(len(DIMENSIONS), 18)

    def test_dim_codes_d01_to_d18(self):
        self.assertEqual([d["dim"] for d in DIMENSIONS],
                         ["D{:02d}".format(i) for i in range(1, 19)])

    def test_one_cang_one_dim(self):
        cangs = [d["cang"] for d in DIMENSIONS]
        self.assertEqual(sorted(cangs), sorted(c["id"] for c in C18_NUMBERING))
        self.assertEqual(len(set(cangs)), 18)

    def test_n19_not_a_dim(self):
        self.assertNotIn("N19", [d["cang"] for d in DIMENSIONS])

    def test_dim_of_lookup(self):
        d = dim_of("C03")
        self.assertIsNotNone(d)
        self.assertEqual(d["dim"], "D03")
        self.assertIsNone(dim_of("N19"))

    def test_d03_contains_base_layer_note(self):
        d = dim_of("C03")
        self.assertIn("基座元层", d["intent"])

    def test_per_dim_and_total(self):
        self.assertEqual(PER_DIM_TARGETS, 10)
        self.assertEqual(TOTAL_EXPECTED, 180)

    def test_dual_numbering_coexists(self):
        # D1-D5（每仓五问，V59）与 D01-D18（一仓一维，本模块）双体系并存
        self.assertEqual(len(SEARCH_DIMENSIONS), 5)
        self.assertEqual(len(DIMENSIONS), 18)
        v59_codes = {d[0] for d in SEARCH_DIMENSIONS}
        self.assertEqual(v59_codes, {"D1", "D2", "D3", "D4", "D5"})
        v60_codes = {d["dim"] for d in DIMENSIONS}
        self.assertFalse(v59_codes & v60_codes)  # 零填充可区分——零冲突

    def test_check_dimensions_pass(self):
        r = check_dimensions()
        self.assertTrue(r["pass"], r["problems"])


class TestScoring(unittest.TestCase):
    """四、头部目标判定口径（四指标权重+硬门槛+降权——禁止自由发挥）。"""

    def test_weights_sum_one(self):
        self.assertEqual(round(sum(SCORE_WEIGHTS.values()), 6), 1.0)

    def test_weights_values(self):
        self.assertEqual(SCORE_WEIGHTS["stars"], 0.40)
        self.assertEqual(SCORE_WEIGHTS["recency"], 0.20)

    def test_recency_boundaries(self):
        self.assertEqual(recency_score(0.0), 1.0)
        self.assertEqual(recency_score(24.0), 0.0)
        self.assertEqual(recency_score(48.0), 0.0)

    def test_recency_linear(self):
        self.assertEqual(recency_score(12.0), 0.5)

    def test_recency_unknown_is_none(self):
        self.assertIsNone(recency_score(None))
        self.assertIsNone(recency_score(-1))

    def test_composite_sample(self):
        # V61 P3 修订：归一化后加权（对数归一+线性截断+二值），综合分落 [0,1]
        from holoaeon.salvage_gate import norm_value
        s = composite_score({"stars": 100, "forks": 10, "contributors": 5,
                              "citation": 1, "last_commit_months": 6})
        self.assertIsNotNone(s)
        self.assertTrue(0.0 <= s <= 1.0)
        expected = round(0.40 * norm_value("stars", 100)
                         + 0.15 * norm_value("forks", 10)
                         + 0.20 * 0.75
                         + 0.15 * norm_value("contributors", 5)
                         + 0.10 * 1.0, 4)
        self.assertEqual(s, expected)

    def test_composite_deterministic(self):
        c = {"stars": 50, "forks": 5, "contributors": 3, "citation": 0,
             "last_commit_months": 3}
        self.assertEqual(composite_score(c), composite_score(c))

    def test_composite_unknown_metric_is_none(self):
        for missing in ("stars", "forks", "contributors", "citation",
                        "last_commit_months"):
            c = {"stars": 1, "forks": 1, "contributors": 1, "citation": 1,
                 "last_commit_months": 1}
            c[missing] = None
            self.assertIsNone(composite_score(c), missing)  # 禁估算——任一未知即整体 None

    def test_hard_gate_archived_out(self):
        r = hard_gate({"archived": True, "readme_or_desc": True})
        self.assertEqual(r["verdict"], "OUT")

    def test_hard_gate_mirror_out(self):
        r = hard_gate({"is_mirror": True, "readme_or_desc": True})
        self.assertEqual(r["verdict"], "OUT")
        r2 = hard_gate({"is_fork_copy": True, "readme_or_desc": True})
        self.assertEqual(r2["verdict"], "OUT")

    def test_hard_gate_no_readme_out(self):
        r = hard_gate({"readme_or_desc": False})
        self.assertEqual(r["verdict"], "OUT")

    def test_hard_gate_license_none_demoted_not_out(self):
        r = hard_gate({"readme_or_desc": True, "license": "none"})
        self.assertEqual(r["verdict"], "KEEP")
        self.assertTrue(r["license_demoted"])  # 降权不淘汰

    def test_hard_gate_dataset_capped(self):
        r = hard_gate({"readme_or_desc": True, "obj_type": "dataset"})
        self.assertEqual(r["verdict"], "KEEP-CAPPED")  # 最多 2 席并标注类型

    def test_hard_gate_software_keep(self):
        r = hard_gate({"readme_or_desc": True, "license": "MIT"})
        self.assertEqual(r["verdict"], "KEEP")
        self.assertFalse(r["license_demoted"])

    def test_check_scoring_pass(self):
        r = check_scoring()
        self.assertTrue(r["pass"], r["problems"])


class TestPromptTemplate(unittest.TestCase):
    """五、提示词模板（变量注入+反幻觉硬约束）。"""

    def test_build_prompt_d03(self):
        p = build_prompt("D03", "2026-11-12T09:00:00")
        self.assertIn("D03", p)
        self.assertIn("holoaeon-c03-meridian", p)
        self.assertIn("agent orchestration framework routing observability", p)
        self.assertIn("2026-11-12T09:00:00", p)

    def test_build_prompt_deterministic(self):
        self.assertEqual(build_prompt("D05", "T0"), build_prompt("D05", "T0"))

    def test_prompt_antihallucination_markers(self):
        p = build_prompt("D03", "T0")
        for marker in ("不得凭记忆补全", "禁止估算填数", "不要伪造结果",
                       "search_unavailable", "unverified"):
            self.assertIn(marker, p, marker)

    def test_prompt_all_dims_injectable(self):
        for d in DIMENSIONS:
            p = build_prompt(d["dim"], "T0")
            self.assertIn(d["dim"], p)
            self.assertIn(d["main"], p)

    def test_build_prompt_unknown_dim_raises(self):
        with self.assertRaises(ValueError):
            build_prompt("D19", "T0")

    def test_prompt_has_steps_and_rules(self):
        p = build_prompt("D03", "T0")
        self.assertIn("严格按序，不得跳步", p)
        self.assertIn("压缩规则", p)

    def test_check_essence_valid(self):
        r = check_essence("基于显式状态图的编排框架。它解决自由调用不可控难回滚的问题。")
        self.assertTrue(r["pass"], r["problems"])

    def test_check_essence_too_many_sentences(self):
        r = check_essence("一。二。三。")
        self.assertFalse(r["pass"])

    def test_check_essence_too_long_sentence(self):
        r = check_essence("这是一个非常非常非常非常非常非常非常非常非常长长长长长长的句子超过四十字上限检验用例。")
        self.assertFalse(r["pass"])

    def test_check_essence_marketing_words(self):
        for w in ESSENCE_MARKETING_WORDS:
            r = check_essence("强大的{}工具。解决问题。".format(w))
            self.assertFalse(r["pass"], w)

    def test_check_template_pass(self):
        r = check_template()
        self.assertTrue(r["pass"], r["problems"])


class TestAggregate(unittest.TestCase):
    """六、180 目标汇总结构（跨维去重+验收口径）。"""

    def _result(self, **kw):
        base = {"rank": 1, "repo": "o/r", "url": "https://github.com/o/r",
                "stars": 100, "forks": 10, "last_commit": "2026-11-01",
                "contributors": 5, "license": "MIT", "language": "Python",
                "official_desc": "official", "essence": "它是什么。解决什么问题。",
                "dimension_mapping": "可吸收", "absorb_form": "架构思路",
                "reject_reason": None, "verify_status": "verified"}
        base.update(kw)
        return base

    def _record(self, **kw):
        base = {"dim_id": "D03", "cang": "holoaeon-c03-meridian",
                "snapshot_time": "T0", "queries_used": ["q"],
                "results": [self._result()], "shortfall": None}
        base.update(kw)
        return base

    def test_aggregate_required_fields(self):
        self.assertEqual(len(AGGREGATE_REQUIRED), 9)

    def test_dim_record_required_fields(self):
        self.assertEqual(len(DIM_RECORD_REQUIRED), 6)

    def test_result_required_fields(self):
        self.assertIn("verify_status", RESULT_REQUIRED)
        self.assertIn("essence", RESULT_REQUIRED)

    def test_validate_dim_record_pass(self):
        r = validate_dim_record(self._record())
        self.assertTrue(r["pass"], r["problems"])

    def test_validate_dim_record_missing_field(self):
        r = validate_dim_record(self._record(shortfall=None, snapshot_time=""))
        self.assertFalse(r["pass"])

    def test_validate_absorb_needs_form(self):
        rec = self._record()
        rec["results"][0] = self._result(absorb_form=None)
        r = validate_dim_record(rec)
        self.assertFalse(r["pass"])
        self.assertTrue(any("absorb_form" in p for p in r["problems"]))

    def test_validate_reject_needs_reason(self):
        rec = self._record()
        rec["results"][0] = self._result(dimension_mapping="需扬弃",
                                        reject_reason=None, absorb_form=None)
        r = validate_dim_record(rec)
        self.assertFalse(r["pass"])

    def test_validate_null_metric_verified_forbidden(self):
        rec = self._record()
        rec["results"][0] = self._result(stars=None)
        r = validate_dim_record(rec)
        self.assertFalse(r["pass"])
        self.assertTrue(any("verified" in p for p in r["problems"]))

    def test_validate_essence_copy_forbidden(self):
        rec = self._record()
        rec["results"][0] = self._result(essence="official")
        r = validate_dim_record(rec)
        self.assertFalse(r["pass"])
        self.assertTrue(any("照抄" in p for p in r["problems"]))

    def test_resolve_duplicates_keeps_best_score(self):
        hi = {"repo": "o/r", "dim_id": "D03", "stars": 100, "forks": 10,
              "contributors": 5, "citation": 1, "last_commit_months": 6}
        lo = {"repo": "o/r", "dim_id": "D18", "stars": 50, "forks": 5,
              "contributors": 2, "citation": 1, "last_commit_months": 6}
        r = resolve_duplicates([hi, lo])
        self.assertEqual(r["total_actual"], 1)  # 不重复计数
        self.assertEqual(r["duplicates"][0]["dims"], ["D03", "D18"])
        self.assertIn("D03", r["duplicates"][0]["resolution"])

    def test_resolve_duplicates_tie_breaks_by_dim_code(self):
        a = {"repo": "o/r", "dim_id": "D18", "stars": 10, "forks": 1,
             "contributors": 1, "citation": 1, "last_commit_months": 1}
        b = {"repo": "o/r", "dim_id": "D03", "stars": 10, "forks": 1,
             "contributors": 1, "citation": 1, "last_commit_months": 1}
        r = resolve_duplicates([a, b])
        self.assertIn("D03", r["duplicates"][0]["resolution"])  # 平分取维度编号小

    def test_resolve_duplicates_unique_kept(self):
        one = {"repo": "a/x", "dim_id": "D01", "stars": 1, "forks": 1,
               "contributors": 1, "citation": 1, "last_commit_months": 1}
        two = {"repo": "b/y", "dim_id": "D02", "stars": 1, "forks": 1,
               "contributors": 1, "citation": 1, "last_commit_months": 1}
        r = resolve_duplicates([one, two])
        self.assertEqual(r["total_actual"], 2)
        self.assertEqual(r["duplicates"], [])

    def test_resolve_duplicates_unscored_treated_last(self):
        # 综合分 None（指标未知）排末位不淘汰——有分数者为主记录
        unscored = {"repo": "o/r", "dim_id": "D03", "stars": None}
        scored = {"repo": "o/r", "dim_id": "D18", "stars": 1, "forks": 1,
                  "contributors": 1, "citation": 1, "last_commit_months": 1}
        r = resolve_duplicates([unscored, scored])
        self.assertIn("D18", r["duplicates"][0]["resolution"])


class TestSchedule(unittest.TestCase):
    """七、每天打捞日程（确定性 18 天一轮——不建 cron）。"""

    def test_d03_first(self):
        self.assertEqual(SALVAGE_ORDER[0], "D03")

    def test_cycle_eighteen(self):
        self.assertEqual(SALVAGE_CYCLE_DAYS, 18)
        self.assertEqual(len(SALVAGE_ORDER), 18)
        self.assertEqual(len(set(SALVAGE_ORDER)), 18)

    def test_day_plan_first_day_d03(self):
        p = day_plan(1)
        self.assertEqual(p["dim"], "D03")
        self.assertEqual(p["cang"], "C03")
        self.assertEqual(p["cycle_round"], 1)

    def test_day_plan_last_day_d18(self):
        self.assertEqual(day_plan(18)["dim"], "D18")

    def test_day_plan_round_two_starts_over(self):
        p = day_plan(19)
        self.assertEqual(p["cycle_round"], 2)
        self.assertEqual(p["dim"], "D03")

    def test_day_plan_invalid_raises(self):
        with self.assertRaises(ValueError):
            day_plan(0)

    def test_schedule_report_eighteen_entries(self):
        rep = schedule_report(18)
        self.assertEqual(len(rep), 18)
        self.assertEqual([p["dim"] for p in rep], list(SALVAGE_ORDER))

    def test_day_plan_deterministic(self):
        self.assertEqual(day_plan(7), day_plan(7))

    def test_check_schedule_pass(self):
        r = check_schedule()
        self.assertTrue(r["pass"], r["problems"])
        self.assertIn("不建 cron", r["cadence_note"])


class TestAssimilation(unittest.TestCase):
    """八、选择性吸纳与本地化适配（复用 V59 强制 schema 零复制）。"""

    def test_adaptation_required_fields(self):
        self.assertEqual(ADAPTATION_REQUIRED,
                         ("仓", "槽", "吸收形态", "本地化改造说明", "验证"))

    def test_validate_adaptation_pass(self):
        r = validate_adaptation({"仓": "holoaeon-c03-meridian", "槽": "L4-0",
                                 "吸收形态": "接口形态",
                                 "本地化改造说明": "取消息总线思路不改核心",
                                 "验证": "unittest 复跑"})
        self.assertTrue(r["pass"], r["problems"])

    def test_validate_adaptation_bad_slot(self):
        r = validate_adaptation({"仓": "holoaeon-c03-meridian", "槽": "L9-9",
                                 "吸收形态": "接口形态", "本地化改造说明": "x",
                                 "验证": "v"})
        self.assertFalse(r["pass"])

    def test_validate_adaptation_bad_form(self):
        r = validate_adaptation({"仓": "holoaeon-c03-meridian", "槽": "L4-0",
                                 "吸收形态": "vendoring", "本地化改造说明": "x",
                                 "验证": "v"})
        self.assertFalse(r["pass"])  # 禁 vendoring

    def test_validate_adaptation_bad_cang(self):
        r = validate_adaptation({"仓": "holoaeon-c99-unknown", "槽": "L4-0",
                                 "吸收形态": "评测方法", "本地化改造说明": "x",
                                 "验证": "v"})
        self.assertFalse(r["pass"])

    def test_validate_adaptation_missing_field(self):
        r = validate_adaptation({"仓": "holoaeon-c03-meridian", "槽": "L4-0",
                                 "吸收形态": "评测方法"})  # 缺说明与验证
        self.assertFalse(r["pass"])

    def test_slot_enrichment_plan_d03(self):
        plan = slot_enrichment_plan("D03")
        self.assertTrue(2 <= len(plan) <= 3)  # V59 认领口径
        for p in plan:
            self.assertEqual(p["仓"], "holoaeon-c03-meridian")
            self.assertIn("search_record", p["前置"])  # 无 search_record 不得进实现

    def test_slot_enrichment_plan_unknown_dim(self):
        with self.assertRaises(ValueError):
            slot_enrichment_plan("D19")

    def test_search_record_reuse_eight_fields(self):
        self.assertEqual(len(SEARCH_RECORD_REQUIRED), 8)  # V59 零复制复用

    def test_check_assimilation_pass(self):
        r = check_assimilation()
        self.assertTrue(r["pass"], r["problems"])


class TestGateCLI(unittest.TestCase):
    """九、总闸+指纹/探针/CLI。"""

    @classmethod
    def setUpClass(cls):
        cls.root = tempfile.mkdtemp(prefix="salvage_fx_")
        r = cls.root
        _mk(os.path.join(r, "打捞之王600万1331x1331超级矩阵V3实战化_20261020"))
        _mk(os.path.join(r, "账号记忆打捞1331x1331多智能体矩阵V3实战化_20261023"))
        _mk(os.path.join(r, "向量海", "打捞之王部落"))
        _mk(os.path.join(r, "向量海", "向量海结构化打捞_20260926"))
        _mk(os.path.join(r, "打捞之王定向矩阵金刚.md"), is_file=True)
        _mk(os.path.join(r, "千问端角色卡_打捞之王_V1.0_20260929.md"), is_file=True)
        _mk(os.path.join(r, "打捞600语义确认.md"), is_file=True)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.root, ignore_errors=True)

    def test_self_check_nine_checks_pass(self):
        # V61 修订：七检查→九检查（新增 d03_b 数据检查+patch 修订清单检查）
        g = SalvageGate(self.root)
        sc = g.self_check()
        self.assertTrue(sc["pass"], sc["problems"])
        self.assertEqual(len(sc["checks"]), 9)
        self.assertTrue(all(sc["checks"].values()))

    def test_summary_report_ring23(self):
        rep = SalvageGate(self.root).summary_report()
        self.assertEqual(rep["ring"], 23)
        self.assertEqual(rep["module"], "salvage_gate")
        self.assertEqual(rep["salvage_assets"], 10)
        self.assertEqual(rep["noun_slots"], 65)
        self.assertEqual(rep["dims"], 18)
        self.assertEqual(rep["total_expected"], 180)

    def test_fingerprint_fields(self):
        fp = fingerprint()
        self.assertEqual(fp["module"], "salvage_gate")
        self.assertEqual(fp["ring"], 23)
        self.assertEqual(fp["noun_slots"], 65)
        self.assertEqual(fp["total_expected"], 180)
        self.assertEqual(fp["cycle_days"], 18)
        self.assertEqual(len(fp["sha16"]), 16)

    def test_fingerprint_deterministic(self):
        self.assertEqual(fingerprint(), fingerprint())

    def test_probe_with_root(self):
        p = probe(self.root)
        self.assertTrue(p["self_check"]["pass"])
        self.assertEqual(p["day1_plan"]["dim"], "D03")
        self.assertIsNotNone(p["sample_score"])
        self.assertEqual(p["dedup_sample"], 1)

    def test_cli_run_with_root(self):
        from holoaeon.salvage_gate import _main
        self.assertEqual(_main(["salvage_gate", "run", "--root", self.root]), 0)

    def test_cli_probe_dims_schedule_prompt(self):
        from holoaeon.salvage_gate import _main
        for cmd in ("probe", "dims", "schedule", "prompt"):
            self.assertEqual(_main(["salvage_gate", cmd]), 0, cmd)

    def test_cli_assets_requires_root(self):
        from holoaeon.salvage_gate import _main
        self.assertEqual(_main(["salvage_gate", "assets"]), 1)  # 不在默认路径猜测

    def test_cli_assets_with_root(self):
        from holoaeon.salvage_gate import _main
        self.assertEqual(_main(["salvage_gate", "assets", "--root", self.root]), 0)


if __name__ == "__main__":
    unittest.main()

```
````


## 6. 回执 JSON 模板

```json
{{
  "batch": "V61-SALVAGE-PATCH",
  "status": "closed",
  "date": "2026-11-12",
  "seal": "潮起开门，潮落闭嘴",
  "head": "<落盘主批 HEAD>",
  "prev_head_short": "5edc01d",
  "doc_version": "0.9.55",
  "ring": 23,
  "patch": 1,
  "source": "豆包端打捞局工程回执·D03 真跑七毛病四人组修补：P3 归一化公式（对数归一+线性截断+二值化，综合分落[0,1]）/P4 贡献者 tokened REST Link-header 口径+403 null 纪律/P5 引用白名单三源采集口径/P6 语义门槛两段式（stablyai/orca 偏题固化拦截）/P1 查询句法 OR 组+双类词/P2 D03 扩展词扩容 8 条/P7 CLI 全子命令 --root+prompt --dim；B 榜 10 条真跑数据入仓（全员 unverified 零虚构）；立住四条不动",
  "files_landed": ["holoaeon/salvage_gate.py", "tests/test_v61_salvage_patch.py", "data/searchnet_d03_b.json", "tests/test_v60_salvage_gate.py"],
  "byte_identity": {{"expect": "4/4", "measured": "4/4 MATCH"}},
  "tests": {{"v61": "66 OK", "v60_regression": "98 OK", "main_discover": "<实跑值>"}},
  "patch": {{"fixes": 7, "off_topic_blocked": true, "b_list_count": 10, "composite_range": "[0,1]"}},
  "verdict": "PASS"
}}
```

## 7. 本包不做什么（显式边界）

- 不含 9 条 essence 的补写（豆包端 JSON 在案，回执全文未给即如实 null）；
- 不含其余 17 维扩展词扩容（素材选项 2 未给各维词表——列后续批次）；
- 不含实际抓取与重跑（零网络纪律——B 榜为验证批成果入仓）；
- 不含权重值调整（素材口径冻结）。

> 潮起开门，潮落闭嘴
