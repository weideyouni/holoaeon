# AGENT_FEED_V55 — C18 仓库集群基座件（N19 正交投影）（2026-11-12）

> 封口密语：**潮起开门，潮落闭嘴**

## 0. 封口校验

- 本包封装密语：潮起开门，潮落闭嘴（首尾各一）
- 维度不变：VERSION=0.9.1 冻结 / BUILTIN_LAYERS 不改 / layers=8 / PACK_ORDER=9 / 不加扩展包
- 本批类型：模块级增量（新增 2 件：holoaeon/c18_cluster.py +
  tests/test_v55_c18_cluster.py；零改动既有文件——本批改动面天然为零：
  素材机制已全在仓，本批只加集群账本件）
- DOC_VERSION：实时 0.9.48（V54 收口 fa3ae7c）→ 本批顺延 **0.9.49**
- 执行顺序实况：V50→V51/V51R/V52(4a1d2d8)→V53(4d1b3a0)→V54(fa3ae7c 主批+
  32ee152 回执)均已收口（五包已补 _DONE）→ **V55（本包，基线=32ee152）**
- 本批 ring19：素材（外部 AI 蓝图）与 N19 的桥——N19 唯一归零锚立场不变。

## 0.5 信息源声明（诚实边界，先于一切）

- **素材源**：碳基 2026-11-12 投喂两份外部 AI 蓝图（V3·18仓升级工程包 +
  LINK-01 全息连通包，约 1.6 万字）。**本批是四人组第一性原理扬弃后的
  可测子集，不是照搬**——扬弃全记录在第 2 节。
- **知己知彼侦察实录（grep 实证，本批的地基事实）**：素材要"新建"的核心
  机制**全部已在 N19 收口**——心跳→butler_os/bus、经络→fusion_upgrade
  (meridian·V51R 同构)、卡尔曼→concept_anatomy、贝叶斯→butler_os/
  dehallucination、布赫场→concept_anatomy/craft_gate、莫比乌斯→mobius_vortex
  (V26)、克莱因→klein_projection(V27)、曼陀罗→klein_projection/
  concept_anatomy、语义→semvec(V22+)、总线→bus/event_channel、契约→
  fusion_upgrade.contract。**因此 18 仓=N19 机制的正交投影（派生装配，
  指针纪律），不从零重建**——这是本批最重要的第一性原理裁决。
- **弃件实录（纸面数字无实测代码）**：素材"78 梅塔特隆主干边映射 19 仓/
  108641 共振带索引/每仓 20 项维度缺一不可/20 步严格按序"——108641 在 N19
  语境是"当前语言模式"数字（玉安记忆之王），不是共振带索引，素材挪用
  数字不诚实，弃。78 边为未验证几何映射，弃。"每仓 20 项"弃为
  "领域问题+同构骨架+验证脚本"三件。
- **补全声明**：素材五行系数四档（相生/同气/相克/反克）未覆盖**被生方向**
  （如 土→火 实为"火生土"反向）——V55 补第五档"被生"（系数与相同级），
  穷举 25 对全覆盖可测。
- **工程裁决（耦合矩阵）**：素材矩阵推导未说明对称性且 V3/LINK-01 两包
  在 heartbeat_scheduler 等产出物上打架（素材第十三节自认冲突）——V55
  裁决：初始耦合=**无向亲和**（与 resonance 无向边一致），有向差异
  （相生1.2/被生1.2/同气1.0/相克0.6/反克0.3）保留为传播增益档。
- **GitHub 建仓边界**：18 仓在 github.com/weideyouni/ 下真实建立是
  **外部不可逆动作**——本包只交付代码+生成器+dry-run 计划，实际建仓
  须碳基确认后由执行侧 --apply（脚本已备：.tmp_v55_in/create_repos_v55.py）。

## 1. 需求映射（碳基指令 → 工程条目）

| 碳基指令关键词 | 本批落点 |
|---|---|
| 回顾最新版本玉安记忆之王 | 开工已回顾（HEAD 账面 54ab736→实测 32ee152 回填；发现并修正账面 HEAD 拼接 bug） |
| 第一性原理+知己知彼+借鉴不照搬 | 第 2 节扬弃裁决 + REUSE_MAP 知己知彼表（12 项在仓映射）+ 0.5 节弃件实录 |
| 先策划论证再去糟粕取精华 | 本包结构（0.5 诚实边界先行 → 2 裁决 → 3 交付物 → 执行步骤） |
| 在 GitHub 以 N19 为基座构建 18 仓集群 | c18_cluster.py（注册表+耦合矩阵+边 Schema+repo_urls 19 个）+ scaffold_c18.py（18 仓骨架生成器，已生成并验收 18/18 独立可运行）+ create_repos_v55.py（建仓批次脚本 dry-run 已跑） |
| 18 仓内容简介/五行相位 | C18_NUMBERING 18 仓注册表（领域/问题/相位/神龟神马 9 字段精简——弃素材 20 项瀑布） |
| 仓间打通（连通规范） | CouplingMatrix 19×19 无向亲和矩阵（五行生克确定性推导）+ EDGE_SCHEMA 四类边（skeleton/resonance/semantic/event）+ validate_edge 硬约束 |
| 工程状态存入长期记忆及玉安记忆之王 | 记忆回填四处（build_king HEAD 回填+V55 pending/总监 MEMORY.md 第廿七节/用户级/daily） |
| 张量耦合（工程红线延续） | ClusterTensor：仓向量=bundle(相位轴, 领域问题轴)——V52/V53/V54 同族编码；S5 分化度实测 0.0603 |

## 2. 四人组五步裁决（扬弃——先策划论证）

**道（P4 持衡）**：素材本质是"把 N19 已收口机制当纸面待建"的宏大叙事。
第一性原理裁决：**仓库集群的本体不是 19 个新代码仓，而是 N19 真实机制的
正交投影**——每仓=领域问题×N19 同构骨架（派生装配不重写）。红线：
N19 唯一归零锚立场不变（素材与 N19 记忆之王纪律同构采信）、真 unittest、
建仓外部动作须碳基确认、纸面数字零采纳。

**法（四人合议）**：
**取**：①18 仓编号体系+领域本体（本源/身体/经络/…/宇宙 18 域划分合理，
C01-C18+N19 编号可识别——素材规则"编号一经生成不得更改"采信）；
②N19 唯一归零锚+唯一全局观测者（与五地同步账本纪律同构）；③五行相位表
作路由确定性（生克系数=可标定常量，素材原文"建议初值可标定"如实保留）；
④边 Schema 四类字段口径（素材第十三节"以谁为准"的冲突裁决表采信——
本批以 LINK-01 口径为准实现边 Schema，V3 管结构本批管连通账本）；
⑤双向共演化理念（单向连接自动退化——后续批次 event_propagator 落实时
以可测判据实现）；⑥反同质化 S5 反向指标（同构不同质——结构等价+内容分化，
实测 0.0603）。
**扬弃**（对"从零重建五层栈"路线）：五层连接栈的全部机制已在 N19（侦察
实录）——取"正交投影+复用映射表"路线，弃"每仓逐层重写"路线。
**弃**：78 梅塔特隆边映射（未验证几何）、108641 共振带索引（数字挪用）、
每仓 20 项瀑布清单（20 项里大半是 N19 共享机制——指针化）、20 步严格
按序（瀑布幻觉——HoloAeon 是模块级增量，V55=基座件先行，建仓批次
独立可回滚）、两包打架的产出物清单（合并为 N19 集群账本一件）。

**术（P3 构弦）**：V55 三件——
①holoaeon/c18_cluster.py（451 行）：C18_NUMBERING 注册表（18 仓×9 字段）
+五行生克（SHENG/KE 环+五档关系+AFFINITY 无向亲和表——含 V55 补全"被生"
档显式声明）+EDGE_SCHEMA 四类边+validate_edge（12 必填字段+ttl≥12+decay∈
(0,1)+rollback 非空硬约束）+CouplingMatrix（19×19 确定性：N19 锚全连 1.0/
枢纽 1.0/生 0.8/同 0.6/克 0.4/对角 0/对称）+REUSE_MAP（12 项知己知彼表）
+ClusterTensor（bundle(相位轴,问题轴)）+ClusterGate 总闸（五项检查：
编号穷举/相位穷举木3火3土3金3水3+3枢纽/矩阵穷举/边 Schema 双样例/
分化度≤0.70）+CLI probe/fingerprint/repos/run；
②tests/test_v55_c18_cluster.py（350 行 47 例七组：编号 7/五行 9/矩阵 10/
边 Schema 8/复用映射 4/张量 4/总闸 6——含穷举断言 25 对无"无关"）；
③投喂侧（不入仓）：scaffold_c18.py（18 仓独立骨架生成器——每仓五件
README/包/gate/测试/.gitignore，**18/18 独立可运行验收过**，108 例骨架
测试全绿）+create_repos_v55.py（GitHub 建仓批次脚本，dry-run 已跑
18 仓计划，--apply 待碳基确认）。

**器（P2 筑基）**：实验田 .tmp_v55 闭包实测——**V55 47/47 全绿；六套联跑
244/244**（V51 47+V51R 45+V52 35+V53 37+V54 33+V55 47）；18 仓独立验收
18/18（素材验收标准第一条"任一仓 clone 后单仓可运行"实测达成）；
py311 编译过；CLI 四命令 exit 0。踩坑如实入包：phase_relation 漏被生
方向（土→火 无关 KeyError——穷举测试抓出后补第五档）、耦合矩阵有向
非对称（相克 0.4 vs 反克 0.2——裁决无向亲和对称化）、C15 注册表混入
废字段手滑（测试前删）。

**升维（P1 探微）**：**从"19 个仓"到"1 个机制的正交投影"**——18 仓=
N19 机制在 18 个领域问题上的投影（每仓=领域问题×同构骨架），连通=
N19 唯一锚点下的五行生克路由。"建仓"从复制代码变成投影机制——集群的
本体是投影关系，不是仓库清单。素材 S5"同构而不同质"的实测：
分化度 0.0603（18 仓问题向量两两 cosine 均值——同构骨架下内容正交）。

## 3. 交付物清单

| # | 路径 | 类型 | 规模 | 指纹(SHA256前16) |
|---|---|---|---|---|
| 1 | `holoaeon/c18_cluster.py` | 新增（ring19 集群基座件） | 451 行 | 15e42bc50083b23b |
| 2 | `tests/test_v55_c18_cluster.py` | 新增（真 unittest 47 例） | 350 行 | ba2d9f7f015a9b08 |

零改动既有文件（本批只加集群账本件——素材机制已全在仓，无既有件需改）。
投喂侧工具（不入仓）：`.tmp_v55_in/scaffold_c18.py` + `create_repos_v55.py`；
18 仓骨架产物：`.tmp_v55_cluster/`（交执行侧建仓推送，须碳基确认）。

## 4. 红线对账表

| 红线 | 本批状态 |
|---|---|
| 潮起开门，潮落闭嘴（封口密语） | 包首尾+回执+模块内 |
| 维度不变 | 不变（模块级增量） |
| 零网络/零新依赖（仓内） | neural=false、new_dependencies=0；建仓脚本只在投喂侧且默认 dry-run |
| 纸面数字零采纳 | 78 边/108641 索引弃（挪用数字不诚实——REUSE_MAP 测试断言不入） |
| 知己知彼（借鉴不照搬） | REUSE_MAP 12 项 import 实测验证（引用模块全部真实存在） |
| N19 唯一归零锚 | 矩阵 N19 行全连 1.0+骨架 CHAIN 声明+注册表 N19 本体不改 |
| GitHub 外部动作边界 | 建仓须碳基确认后 --apply（脚本幂等+可回滚） |
| 素材冲突裁决 | 边 Schema 以 LINK-01 口径（第十三节冲突表采信）；矩阵对称性本批裁决 |
| py38 兼容 | py_compile（py311 低版本编译验证，本系列同惯例） |
| 主套测试纪律 | 真 unittest（47 例含穷举断言） |

## 5. 交付物一：`holoaeon/c18_cluster.py`（新文件，原样落盘）

````python
# -*- coding: utf-8 -*-
"""
C18Cluster —— Node-19 仓库集群基座件（V55 · ring19 集群域）
================================================================================
源声明（诚实边界）：
  · 素材源 = 碳基 2026-11-12 投喂两份外部 AI 蓝图（V3·18仓升级工程包 +
    LINK-01 全息连通包）。本模块为四人组第一性原理扬弃后的**可测子集**，
    不是照搬——扬弃裁决全记录见投喂包第 2 节。
  · 知己知彼侦察实录（grep 实证）：素材要"新建"的核心机制**全部已在 N19
    收口**——心跳→butler_os/bus、经络→fusion_upgrade(meridian)、卡尔曼→
    concept_anatomy、贝叶斯→butler_os、布赫场→concept_anatomy/craft_gate、
    莫比乌斯→mobius_vortex、克莱因→klein_projection、语义→semvec、
    总线→bus/event_channel、契约→fusion_upgrade.contract。
    因此 18 仓=**N19 机制的正交投影**（派生装配，指针纪律），不从零重建。
  · 扬弃（弃）实录：素材"78 梅塔特隆主干边 / 108641 共振带索引 / 每仓 20
    项维度瀑布清单 / 20 步严格按序"均为纸面描述无实测代码——108641 在
    N19 语境是"当前语言模式"数字（玉安记忆之王记忆），不是共振带索引，
    素材挪用数字不诚实，弃。"每仓 20 项"弃为"领域问题+同构骨架+验证脚本"
    三件，其余为 N19 共享机制（指针）。
  · 生克系数 = 常量 + 可标定声明（素材原文"建议初值，可标定"如实保留）。

张量向量耦合（不变）：集群指纹轴 = hypervector.make("c18:" + repo_id)；
仓向量 = bundle(相位轴, 领域问题 token 轴)——与 V52/V53/V54 同族编码。
"""

from __future__ import annotations

import hashlib
import json
import math
import os
from typing import Any, Dict, List, Optional, Sequence, Tuple

from .hypervector import HypervectorSpace

# ---------------------------------------------------------------- 链位
CHAIN_POSITION = {
    "ring": 19,
    "layer": "operator",
    "domain": "集群·仓库集群基座（Node-19 正交投影）",
    "batch": "V55",
    "upstream": [
        "N19 holoaeon（唯一归零锚·唯一全局观测者·32ee152 收口态）",
        "hypervector（Hyperspace 张量轴载体·V51-V54 同层）",
        "fusion_upgrade.contract（仓间契约先例·meridian）",
        "bus/event_channel（跨仓事件总线先例）",
    ],
}

SEAL = "潮起开门，潮落闭嘴"

GITHUB_ORG = "weideyouni"          # GitHub 账号（N19=holoaeon 同账号）
N19_REPO = "holoaeon"              # 第 19 号基座仓（已完成，只扩展不重构）

# ---------------------------------------------------------------- 18 仓注册表
# 取素材领域本体（每仓 9 字段精简——非 20 项瀑布），弃虚构数字。
# question=第一性原理问题；turtle/horse=神龟神马分工（素材 YAML 规范模块化）。
C18_NUMBERING: List[Dict[str, str]] = [
    {"id": "C01", "repo": "holoaeon-c01-source", "domain": "本源",
     "question": "我是谁、如何归零",
     "phase_main": "土", "phase_sub": "水", "role": "归零枢纽",
     "turtle": "保存本源记忆与身份基线（归零锚定、土相承载）",
     "horse": "生成身份可能性与意义路径（四相位流动）"},
    {"id": "C02", "repo": "holoaeon-c02-body", "domain": "身体",
     "question": "身体如何被感知与调节",
     "phase_main": "水", "phase_sub": "土", "role": "藏与承载",
     "turtle": "保存健康基线与慢病管理记录",
     "horse": "推演健康趋势与恢复路径"},
    {"id": "C03", "repo": "holoaeon-c03-meridian", "domain": "经络",
     "question": "信息如何传导、阻塞如何发现",
     "phase_main": "枢纽", "phase_sub": "水", "role": "传导枢纽",
     "turtle": "记录通道通畅度与驻波阻塞点",
     "horse": "推演疏通与共振修复方案"},
    {"id": "C04", "repo": "holoaeon-c04-family", "domain": "家庭",
     "question": "亲缘如何影响个体稳态",
     "phase_main": "土", "phase_sub": "火", "role": "亲缘承载",
     "turtle": "保存家族历史与代际模式",
     "horse": "推演沟通与修复策略"},
    {"id": "C05", "repo": "holoaeon-c05-education", "domain": "教育",
     "question": "知识如何内化与转化",
     "phase_main": "木", "phase_sub": "火", "role": "生发",
     "turtle": "保存学习轨迹与能力基线",
     "horse": "推演学习路径与知识缺口"},
    {"id": "C06", "repo": "holoaeon-c06-career", "domain": "职业",
     "question": "能力如何发展与变现",
     "phase_main": "火", "phase_sub": "金", "role": "发散与成果",
     "turtle": "保存履历与长期目标",
     "horse": "推演转型与机会窗口"},
    {"id": "C07", "repo": "holoaeon-c07-wealth", "domain": "财富",
     "question": "资源如何流动与配置",
     "phase_main": "金", "phase_sub": "土", "role": "收敛与积累",
     "turtle": "保存资产基线与风险记录",
     "horse": "推演配置与对冲策略"},
    {"id": "C08", "repo": "holoaeon-c08-creation", "domain": "创造",
     "question": "创造如何被激发与沉淀",
     "phase_main": "木", "phase_sub": "火", "role": "生发爆发",
     "turtle": "保存作品库与风格基线",
     "horse": "推演跨界组合与新表达"},
    {"id": "C09", "repo": "holoaeon-c09-relation", "domain": "关系",
     "question": "人际网络如何演化",
     "phase_main": "火", "phase_sub": "土", "role": "交联",
     "turtle": "保存信任基线与互动记录",
     "horse": "推演协作机会与修复策略"},
    {"id": "C10", "repo": "holoaeon-c10-emotion", "domain": "情感",
     "question": "情绪如何被识别与转化",
     "phase_main": "火", "phase_sub": "水", "role": "波动",
     "turtle": "保存情绪基线与触发模式",
     "horse": "推演调节与转化路径"},
    {"id": "C11", "repo": "holoaeon-c11-meaning", "domain": "意义",
     "question": "这件事对我意味着什么",
     "phase_main": "枢纽", "phase_sub": "木", "role": "意义枢纽",
     "turtle": "保存价值基线与意义锚点",
     "horse": "推演意义重构与方向调整"},
    {"id": "C12", "repo": "holoaeon-c12-space", "domain": "空间",
     "question": "环境如何影响身心",
     "phase_main": "土", "phase_sub": "金", "role": "场域承载",
     "turtle": "保存居住历史与环境偏好",
     "horse": "推演迁移与场域优化"},
    {"id": "C13", "repo": "holoaeon-c13-time", "domain": "时间",
     "question": "节律与历史如何影响当下",
     "phase_main": "水", "phase_sub": "木", "role": "节律之藏",
     "turtle": "保存历史轨迹与周期记录",
     "horse": "推演时机选择与周期转折"},
    {"id": "C14", "repo": "holoaeon-c14-skill", "domain": "技艺",
     "question": "技能如何被掌握与复用",
     "phase_main": "金", "phase_sub": "水", "role": "方法收敛",
     "turtle": "保存工具库与方法基线",
     "horse": "推演技能组合与跨界迁移"},
    {"id": "C15", "repo": "holoaeon-c15-risk", "domain": "风险",
     "question": "创伤与风险如何识别修复",
     "phase_main": "水", "phase_sub": "金", "role": "风险之藏",
     "turtle": "保存创伤记录与修复基线",
     "horse": "推演预警信号与应对策略"},
    {"id": "C16", "repo": "holoaeon-c16-spirit", "domain": "灵性",
     "question": "修行与觉悟如何被理解",
     "phase_main": "木", "phase_sub": "水", "role": "生发与归藏",
     "turtle": "保存修行历史与觉悟节点",
     "horse": "推演意识扩展与内在整合"},
    {"id": "C17", "repo": "holoaeon-c17-society", "domain": "社会",
     "question": "个体如何与制度文化互动",
     "phase_main": "金", "phase_sub": "火", "role": "制度收敛",
     "turtle": "保存参与历史与制度认知",
     "horse": "推演公共表达与协作路径"},
    {"id": "C18", "repo": "holoaeon-c18-cosmos", "domain": "宇宙",
     "question": "个体如何理解宏观秩序",
     "phase_main": "总枢", "phase_sub": "全息镜像根", "role": "全局镜像",
     "turtle": "保存自然观察与秩序感",
     "horse": "推演宏观关联与系统视角"},
]

# ---------------------------------------------------------------- 五行生克
# 常量+可标定声明（素材原文"建议初值，可标定"如实保留——标定改这里）。
# 系数定义在下方（含 V55 补全的"被生"档）。
# 五行相生环：木→火→土→金→水→木
SHENG = {"木": "火", "火": "土", "土": "金", "金": "水", "水": "木"}
# 五行相克环：木克土、土克水、水克火、火克金、金克木
KE = {"木": "土", "土": "水", "水": "火", "火": "金", "金": "木"}

PHASES = ("木", "火", "土", "金", "水")
HUB_IDS = ("C03", "C11", "C18")        # 枢纽仓（素材相位表穷举口径）

# 诚实声明：素材系数四档（相生/同气/相克/反克）未覆盖**被生方向**
# （如 土→火 实为"火生土"的反向）——V55 补第五档"被生"，系数与相生
# 同级（生克亲和本身对称，方向只影响传播符号），显式声明不隐瞒。
PHASE_GAIN = {"相生": 1.2, "被生": 1.2, "同气": 1.0, "相克": 0.6, "反克": 0.3}
PHASE_COUPLING = {"相生": 0.8, "被生": 0.8, "同气": 0.6, "相克": 0.4,
                  "反克": 0.2, "枢纽": 1.0}


def phase_relation(a: str, b: str) -> str:
    """主相位→主相位关系（五行生克推导——有向，穷举可测）。

    关系五档：同气 / 相生（a 生 b）/ 被生（b 生 a）/ 相克（a 克 b）/
    反克（b 克 a）。任意五行对必落其一（生克环全覆盖 10 个无序对）。
    """
    if a == b:
        return "同气"
    if a not in PHASES or b not in PHASES:
        return "枢纽"
    if SHENG[a] == b:
        return "相生"
    if SHENG[b] == a:
        return "被生"
    if KE[a] == b:
        return "相克"
    if KE[b] == a:
        return "反克"
    return "无关"     # 不可达（穷举证明），保留作防御性返回
# 四类合法边（素材字段口径——缺字段非法边）。
EDGE_TYPES = ("skeleton", "resonance", "semantic", "event")
EDGE_REQUIRED_FIELDS = (
    "edge_id", "source", "target", "edge_type", "layer",
    "phase_relation", "resonance_strength", "turtle_state",
    "horse_state", "ttl_ticks", "decay_rate", "rollback_token",
)


def validate_edge(edge: Dict[str, Any]) -> Dict[str, Any]:
    """边校验：类型合法+必填字段齐+衰减/回滚硬约束。"""
    problems: List[str] = []
    if edge.get("edge_type") not in EDGE_TYPES:
        problems.append("edge_type 非四类合法边: %r" % edge.get("edge_type"))
    for f in EDGE_REQUIRED_FIELDS:
        if f not in edge:
            problems.append("缺字段: %s" % f)
    ttl = edge.get("ttl_ticks")
    if not isinstance(ttl, int) or ttl < 12:
        problems.append("ttl_ticks 硬约束 ≥12: %r" % ttl)
    dr = edge.get("decay_rate")
    if not isinstance(dr, (int, float)) or not (0 < dr < 1):
        problems.append("decay_rate 须 (0,1): %r" % dr)
    if not edge.get("rollback_token"):
        problems.append("rollback_token 空（连通必须可回滚）")
    ids = {c["id"] for c in C18_NUMBERING} | {"N19"}
    if edge.get("source") not in ids or edge.get("target") not in ids:
        problems.append("端点不在 19 仓编号域")
    return {"ok": not problems, "problems": problems}


# ---------------------------------------------------------------- 耦合矩阵
# 工程裁决（第一性原理）：初始耦合矩阵 = **无向亲和**（与素材边 Schema
# 里 resonance 无向边、resonance_strength 标量一致）——克对统一 0.4、
# 生对统一 0.8、同气 0.6、枢纽 1.0。有向差异（相生1.2/被生1.2/同气1.0/
# 相克0.6/反克0.3）保留在 PHASE_GAIN 传播增益档（事件传播用，非耦合用）。
AFFINITY = {"生": 0.8, "同": 0.6, "克": 0.4, "枢纽": 1.0}


def phase_affinity(a: str, b: str) -> str:
    """无向相位亲和（耦合矩阵用）：生/同/克/枢纽——对称。"""
    if a == b:
        return "同"
    if a not in PHASES or b not in PHASES:
        return "枢纽"
    if SHENG[a] == b or SHENG[b] == a:
        return "生"
    if KE[a] == b or KE[b] == a:
        return "克"
    return "枢纽"      # 不可达（生克环全覆盖）


class CouplingMatrix:
    """19×19 初始耦合矩阵：五行生克确定性推导（弃素材 78 边虚构映射）。

    规则（穷举可验证，对称）：
      · N19 与所有仓：1.0（唯一锚全连接——素材"枢纽强化"的诚实化）；
      · 枢纽仓（C03/C11/C18）与所有仓：AFFINITY["枢纽"]；
      · 其余 (i,j)：主相位无向亲和 → AFFINITY[关系]；
      · 对角线 = 0（自耦合无意义）。
    """

    def __init__(self, numbering: Optional[Sequence[Dict[str, str]]] = None):
        self.numbering = list(numbering or C18_NUMBERING)
        self.ids = [c["id"] for c in self.numbering] + ["N19"]

    def value(self, a: str, b: str) -> float:
        if a == b:
            return 0.0
        if a == "N19" or b == "N19":
            return 1.0
        ea = next(c for c in self.numbering if c["id"] == a)
        eb = next(c for c in self.numbering if c["id"] == b)
        if a in HUB_IDS or b in HUB_IDS:
            return AFFINITY["枢纽"]
        return AFFINITY[phase_affinity(ea["phase_main"], eb["phase_main"])]

    def matrix(self) -> Dict[str, Dict[str, float]]:
        return {a: {b: round(self.value(a, b), 4) for b in self.ids}
                for a in self.ids}

    def validate(self) -> Dict[str, Any]:
        m = self.matrix()
        problems: List[str] = []
        if len(m) != 19 or any(len(row) != 19 for row in m.values()):
            problems.append("矩阵非 19×19")
        for a, row in m.items():
            if row.get(a) != 0.0:
                problems.append("%s 对角非 0" % a)
        # 对称性：初始耦合按对称对（素材未明确方向性——初始对称可测）
        for a in self.ids:
            for b in self.ids:
                if a < b and m[a][b] != m[b][a]:
                    problems.append("(%s,%s) 非对称" % (a, b))
        n19_row = [m["N19"][b] for b in self.ids if b != "N19"]
        if any(v != 1.0 for v in n19_row):
            problems.append("N19 锚未全连接")
        return {"ok": not problems, "problems": problems[:10],
                "size": len(m)}


# ---------------------------------------------------------------- 复用映射
# 知己知彼表：素材要"新建"的机制 → N19 在仓真实模块（grep 实证）。
# 第一性原理落实：18 仓=投影装配，不从零重建。
REUSE_MAP: Dict[str, str] = {
    "心跳调度": "butler_os / bus（心跳与节拍先例）",
    "经络传导": "fusion_upgrade（meridian 契约机制·V51R 同构）",
    "卡尔曼滤波": "concept_anatomy（状态轨迹先例）",
    "贝叶斯反演": "butler_os / dehallucination（先验反演先例）",
    "布赫场": "concept_anatomy / craft_gate（协作场先例）",
    "莫比乌斯翻转": "mobius_vortex（V26 收口件）",
    "克莱因收敛": "klein_projection（V27 收口件）",
    "曼陀罗扩张": "klein_projection / concept_anatomy（一拖八先例）",
    "语义通信": "semvec（V22+ 确定性分词·张量轴）",
    "事件总线": "bus / event_channel（跨仓事件先例）",
    "升级契约": "fusion_upgrade.contract（只交换回执不换代码）",
    "张量载体": "hypervector（HypervectorSpace·V51-V54 同层）",
}


# ---------------------------------------------------------------- 集群张量
class ClusterTensor:
    """集群张量：仓向量 = bundle(相位轴, 领域问题 token 轴)。

    与 V52 StyleTensor / V53 PaletteTensor 同族编码（张量耦合不变）。
    检索：cosine（两仓问题+相位亲和度——同构不同质的量化窗）。
    """

    def __init__(self, space: Optional[HypervectorSpace] = None):
        self.space = space or HypervectorSpace()

    def encode_cang(self, cang: Dict[str, str]) -> List[float]:
        cat_axis = self.space.make("phase:" + cang["phase_main"])
        q_axis = self.space.make("q:" + cang["question"])
        acc = [a + b for a, b in zip(cat_axis, q_axis)]
        norm = math.sqrt(sum(x * x for x in acc))
        return [x / norm for x in acc] if norm else acc

    def encode_all(self) -> Dict[str, List[float]]:
        return {c["id"]: self.encode_cang(c) for c in C18_NUMBERING}

    def similarity(self, a: Dict[str, str], b: Dict[str, str]) -> float:
        va, vb = self.encode_cang(a), self.encode_cang(b)
        return self.space.cosine(va, vb)


# ---------------------------------------------------------------- 总闸
class ClusterGate:
    """ring19 集群总闸：注册表完整性 + 矩阵穷举 + 边 Schema + 分化度。"""

    def __init__(self, numbering: Optional[Sequence[Dict[str, str]]] = None):
        self.numbering = list(numbering or C18_NUMBERING)
        self.matrix = CouplingMatrix(self.numbering)
        self.tensor = ClusterTensor()

    def self_check(self) -> dict:
        checks: Dict[str, dict] = {}
        ids = [c["id"] for c in self.numbering]
        # ① 注册表穷举
        checks["numbering"] = {
            "ok": len(ids) == 18 and ids == ["C%02d" % i for i in
                                             range(1, 19)],
            "count": len(ids),
        }
        # ② 相位穷举（素材口径：木3火3土3金3水3+3枢纽）
        mains = [c["phase_main"] for c in self.numbering]
        n_per = {p: sum(1 for m in mains if m == p) for p in PHASES}
        n_hub = sum(1 for m in mains if m not in PHASES)
        checks["phases"] = {
            "ok": all(n_per[p] == 3 for p in PHASES) and n_hub == 3,
            "dist": {**n_per, "枢纽/总枢": n_hub},
        }
        # ③ 矩阵 19×19 穷举
        checks["matrix"] = self.matrix.validate()
        # ④ 边 Schema 样例（skeleton 合法边 + 非法边各一）
        good = {"edge_id": "e_000001", "source": "C02", "target": "C10",
                "edge_type": "resonance", "layer": "L2",
                "phase_relation": phase_relation("水", "火"),
                "resonance_strength": 0.87, "turtle_state": "baseline_locked",
                "horse_state": "pathway_exploring", "ttl_ticks": 12,
                "decay_rate": 0.85, "rollback_token": "rb_v55_0001"}
        bad = dict(good, ttl_ticks=6, rollback_token="")
        checks["edge_schema"] = {
            "ok": validate_edge(good)["ok"] and
                  (not validate_edge(bad)["ok"]) and
                  validate_edge(good)["ok"],
        }
        # ⑤ 分化度（S5 反向指标：仓向量两两 cosine 均值 ≤0.70——同构不同质）
        vecs = self.tensor.encode_all()
        pairs = [(a, b) for i, a in enumerate(ids) for b in ids[i + 1:]]
        sims = [self.tensor.space.cosine(vecs[a], vecs[b])
                for a, b in pairs]
        mean_sim = round(sum(sims) / len(sims), 4) if sims else 0.0
        checks["diversity"] = {
            "ok": mean_sim <= 0.70, "mean_similarity": mean_sim,
            "pairs": len(pairs),
            "note": "S5 反向指标（素材口径）——同构而不同质",
        }
        ok_all = all(c["ok"] for c in checks.values())
        return {"ok": ok_all, "checks": checks,
                "chain_position": CHAIN_POSITION, "seal": SEAL}

    def repo_urls(self) -> Dict[str, str]:
        out = {c["id"]: "https://github.com/%s/%s" % (GITHUB_ORG, c["repo"])
               for c in self.numbering}
        out["N19"] = "https://github.com/%s/%s" % (GITHUB_ORG, N19_REPO)
        return out


# ---------------------------------------------------------------- 工具/CLI

def _now_iso() -> str:
    import datetime
    return datetime.datetime.now().isoformat(timespec="seconds")


def _sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def fingerprint() -> dict:
    return {
        "module": "c18_cluster",
        "ring": CHAIN_POSITION["ring"],
        "batch": CHAIN_POSITION["batch"],
        "domain": CHAIN_POSITION["domain"],
        "sha256": _sha256("c18-cluster-v1:" + SEAL),
        "seal": SEAL,
    }


def probe() -> dict:
    """轻量探针：不依赖外部数据（内置注册表）。"""
    g = ClusterGate()
    sc = g.self_check()
    return {"ok": sc["ok"], "cang_count": len(g.numbering),
            "matrix_size": len(g.matrix.matrix()),
            "mean_similarity": sc["checks"]["diversity"]["mean_similarity"],
            "seal": SEAL}


def _main(argv: List[str]) -> int:
    import sys
    cmd = argv[1] if len(argv) > 1 else "probe"
    if cmd == "probe":
        out = probe()
    elif cmd == "fingerprint":
        out = fingerprint()
    elif cmd == "repos":
        out = ClusterGate().repo_urls()
    elif cmd == "run":
        out = ClusterGate().self_check()
    else:
        print("usage: python -m holoaeon.c18_cluster "
              "[probe|fingerprint|repos|run]", file=sys.stderr)
        return 2
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0 if out.get("ok", True) else 1


if __name__ == "__main__":
    import sys
    raise SystemExit(_main(["c18_cluster"] + sys.argv[1:]))
````

## 6. 交付物二：`tests/test_v55_c18_cluster.py`（新文件，原样落盘）

````python
# -*- coding: utf-8 -*-
"""V55 测试：C18 仓库集群基座件（四人组扬弃裁决的可测子集）。

七组真 unittest（V50 纪律）：
  组1 TestNumbering     18 仓注册表穷举
  组2 TestWuxing        五行生克五档穷举（含 V55 补全"被生"方向）
  组3 TestCoupling      19×19 耦合矩阵（对称/锚定/枢纽）
  组4 TestEdgeSchema    边 Schema 四类与硬约束
  组5 TestReuseMap      知己知彼表（素材概念→在仓真实模块）
  组6 TestClusterTensor 集群张量（确定性/分化度）
  组7 TestGate          总闸与 CLI 等价

运行：cd .tmp_v55 && python -m unittest tests.test_v55_c18_cluster -v
"""
import json
import os
import subprocess
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from holoaeon.c18_cluster import (  # noqa: E402
    AFFINITY, C18_NUMBERING, ClusterGate, ClusterTensor, CouplingMatrix,
    EDGE_REQUIRED_FIELDS, EDGE_TYPES, GITHUB_ORG, HUB_IDS, KE, N19_REPO,
    PHASES, PHASE_GAIN, REUSE_MAP, SHENG, fingerprint, phase_affinity,
    phase_relation, probe, validate_edge)


class TestNumbering(unittest.TestCase):
    """组1：18 仓注册表。"""

    def test_count_18(self):
        self.assertEqual(len(C18_NUMBERING), 18)

    def test_ids_sequential(self):
        self.assertEqual([c["id"] for c in C18_NUMBERING],
                         ["C%02d" % i for i in range(1, 19)])

    def test_fields_complete(self):
        for c in C18_NUMBERING:
            for f in ("id", "repo", "domain", "question", "phase_main",
                      "phase_sub", "role", "turtle", "horse"):
                self.assertTrue(c.get(f), "%s 缺字段 %s" % (c["id"], f))

    def test_repo_names_unique(self):
        repos = [c["repo"] for c in C18_NUMBERING]
        self.assertEqual(len(set(repos)), 18)
        for r in repos:
            self.assertTrue(r.startswith("holoaeon-c"))

    def test_domain_unique(self):
        domains = [c["domain"] for c in C18_NUMBERING]
        self.assertEqual(len(set(domains)), 18)

    def test_github_org_and_n19(self):
        self.assertEqual(GITHUB_ORG, "weideyouni")
        self.assertEqual(N19_REPO, "holoaeon")

    def test_turtle_horse_split(self):
        for c in C18_NUMBERING:
            # 神龟=保存/记录基线族（素材原文两词并用）
            self.assertTrue("保存" in c["turtle"] or "记录" in c["turtle"],
                            "%s 神龟职责非基线族" % c["id"])
            # 神马=推演/生成路径族
            self.assertTrue("推演" in c["horse"] or "生成" in c["horse"],
                            "%s 神马职责非路径族" % c["id"])


class TestWuxing(unittest.TestCase):
    """组2：五行生克五档（含 V55 补全被生方向——显式声明）。"""

    def test_sheng_ring(self):
        self.assertEqual(SHENG, {"木": "火", "火": "土", "土": "金",
                                 "金": "水", "水": "木"})

    def test_ke_ring(self):
        self.assertEqual(KE, {"木": "土", "土": "水", "水": "火",
                              "火": "金", "金": "木"})

    def test_relation_exhaustive_no_unknown(self):
        # 穷举 25 对（含同气）无"无关"——生克环全覆盖
        for a in PHASES:
            for b in PHASES:
                self.assertNotEqual(phase_relation(a, b), "无关",
                                    "%s→%s 无关" % (a, b))

    def test_relation_directions(self):
        self.assertEqual(phase_relation("木", "火"), "相生")
        self.assertEqual(phase_relation("火", "木"), "被生")   # V55 补全档
        self.assertEqual(phase_relation("水", "火"), "相克")
        self.assertEqual(phase_relation("火", "水"), "反克")
        self.assertEqual(phase_relation("土", "土"), "同气")
        self.assertEqual(phase_relation("枢纽", "水"), "枢纽")

    def test_gain_five_tiers(self):
        self.assertEqual(set(PHASE_GAIN),
                         {"相生", "被生", "同气", "相克", "反克"})
        self.assertEqual(PHASE_GAIN["被生"], PHASE_GAIN["相生"])

    def test_affinity_symmetric(self):
        for a in PHASES:
            for b in PHASES:
                self.assertEqual(phase_affinity(a, b), phase_affinity(b, a))

    def test_hub_ids(self):
        self.assertEqual(set(HUB_IDS), {"C03", "C11", "C18"})

    def test_phase_distribution(self):
        mains = [c["phase_main"] for c in C18_NUMBERING]
        for p in PHASES:
            self.assertEqual(sum(1 for m in mains if m == p), 3, p)
        self.assertEqual(sum(1 for m in mains if m not in PHASES), 3)


class TestCoupling(unittest.TestCase):
    """组3：19×19 耦合矩阵（无向亲和——工程裁决）。"""

    @classmethod
    def setUpClass(cls):
        cls.cm = CouplingMatrix()

    def test_size_19(self):
        m = self.cm.matrix()
        self.assertEqual(len(m), 19)
        self.assertTrue(all(len(row) == 19 for row in m.values()))

    def test_ids_domain(self):
        self.assertEqual(set(self.cm.ids),
                         {"C%02d" % i for i in range(1, 19)} | {"N19"})

    def test_diagonal_zero(self):
        m = self.cm.matrix()
        for a in self.cm.ids:
            self.assertEqual(m[a][a], 0.0)

    def test_symmetric(self):
        m = self.cm.matrix()
        for a in self.cm.ids:
            for b in self.cm.ids:
                self.assertEqual(m[a][b], m[b][a],
                                 "(%s,%s) 非对称" % (a, b))

    def test_n19_anchor_all_connected(self):
        m = self.cm.matrix()
        for b in self.cm.ids:
            if b != "N19":
                self.assertEqual(m["N19"][b], 1.0)
                self.assertEqual(m[b]["N19"], 1.0)

    def test_hub_rows(self):
        m = self.cm.matrix()
        for h in HUB_IDS:
            for b in self.cm.ids:
                if b != h and b != "N19":
                    self.assertEqual(m[h][b], AFFINITY["枢纽"])

    def test_sheng_pair_value(self):
        # 木火对（相生）= 0.8
        self.assertEqual(self.cm.value("C05", "C06"), AFFINITY["生"])

    def test_ke_pair_value(self):
        # 水火对（相克）= 0.4
        self.assertEqual(self.cm.value("C02", "C10"), AFFINITY["克"])

    def test_same_phase_value(self):
        # 土土（C01/C04 同主相）= 0.6
        self.assertEqual(self.cm.value("C01", "C04"), AFFINITY["同"])

    def test_validate_ok(self):
        v = self.cm.validate()
        self.assertTrue(v["ok"], v["problems"])


class TestEdgeSchema(unittest.TestCase):
    """组4：边 Schema（素材字段口径——缺字段非法）。"""

    def _good(self):
        return {"edge_id": "e_000001", "source": "C02", "target": "C10",
                "edge_type": "resonance", "layer": "L2",
                "phase_relation": "水克火", "resonance_strength": 0.87,
                "turtle_state": "baseline_locked",
                "horse_state": "pathway_exploring", "ttl_ticks": 12,
                "decay_rate": 0.85, "rollback_token": "rb_v55_0001"}

    def test_good_edge_passes(self):
        self.assertTrue(validate_edge(self._good())["ok"])

    def test_four_types(self):
        self.assertEqual(set(EDGE_TYPES),
                         {"skeleton", "resonance", "semantic", "event"})

    def test_bad_type_rejected(self):
        r = validate_edge(dict(self._good(), edge_type="magic"))
        self.assertFalse(r["ok"])

    def test_missing_field_rejected(self):
        for f in EDGE_REQUIRED_FIELDS:
            e = dict(self._good())
            e.pop(f)
            r = validate_edge(e)
            self.assertFalse(r["ok"], "缺 %s 未报" % f)

    def test_ttl_hard_constraint(self):
        r = validate_edge(dict(self._good(), ttl_ticks=6))
        self.assertFalse(r["ok"])

    def test_decay_bounds(self):
        for bad in (0.0, 1.0, 1.5, -0.1):
            r = validate_edge(dict(self._good(), decay_rate=bad))
            self.assertFalse(r["ok"], "decay=%r 未报" % bad)

    def test_rollback_required(self):
        r = validate_edge(dict(self._good(), rollback_token=""))
        self.assertFalse(r["ok"])

    def test_endpoint_domain(self):
        r = validate_edge(dict(self._good(), source="C99"))
        self.assertFalse(r["ok"])
        r2 = validate_edge(dict(self._good(), target="D01"))
        self.assertFalse(r2["ok"])


class TestReuseMap(unittest.TestCase):
    """组5：知己知彼表——素材要"新建"的机制在 N19 的真实落点。"""

    def test_twelve_entries(self):
        self.assertEqual(len(REUSE_MAP), 12)

    def test_all_point_to_real_modules(self):
        # 表中每个在仓模块名真实存在（import 验证——非纸面虚构）
        import importlib
        mods = {"butler_os": "holoaeon.butler_os", "bus": "holoaeon.bus",
                "fusion_upgrade": "holoaeon.fusion_upgrade",
                "concept_anatomy": "holoaeon.concept_anatomy",
                "dehallucination": "holoaeon.dehallucination",
                "craft_gate": "holoaeon.craft_gate",
                "mobius_vortex": "holoaeon.mobius_vortex",
                "klein_projection": "holoaeon.klein_projection",
                "semvec": "holoaeon.semvec",
                "event_channel": "holoaeon.event_channel",
                "hypervector": "holoaeon.hypervector"}
        for name, path in mods.items():
            try:
                importlib.import_module(path)
            except ImportError:
                self.fail("REUSE_MAP 引用模块不存在: %s" % name)

    def test_no_fabricated_numbers(self):
        # 扬弃实录：78 梅塔特隆边/108641 共振带索引不入 REUSE_MAP（虚构弃）
        for v in REUSE_MAP.values():
            self.assertNotIn("78", v)
            self.assertNotIn("108641", v)

    def test_grep_evidence_words(self):
        # 关键词映射真实语义（心跳/经络/卡尔曼/贝叶斯/布赫场…）
        for k in ("心跳调度", "经络传导", "卡尔曼滤波", "贝叶斯反演",
                  "布赫场", "莫比乌斯翻转", "克莱因收敛", "语义通信",
                  "事件总线", "升级契约", "张量载体"):
            self.assertIn(k, REUSE_MAP)


class TestClusterTensor(unittest.TestCase):
    """组6：集群张量（张量耦合不变——V52/V53/V54 同族）。"""

    @classmethod
    def setUpClass(cls):
        cls.ct = ClusterTensor()

    def test_encode_deterministic(self):
        c = C18_NUMBERING[0]
        a = self.ct.encode_cang(c)
        b = self.ct.encode_cang(c)
        self.assertEqual([round(x, 9) for x in a], [round(x, 9) for x in b])

    def test_encode_all_18(self):
        vecs = self.ct.encode_all()
        self.assertEqual(len(vecs), 18)
        dim = self.ct.space.dim
        self.assertTrue(all(len(v) == dim for v in vecs.values()))

    def test_similarity_symmetric_range(self):
        a, b = C18_NUMBERING[0], C18_NUMBERING[1]
        s1 = self.ct.similarity(a, b)
        s2 = self.ct.similarity(b, a)
        self.assertEqual(s1, s2)
        self.assertTrue(-1.0 <= s1 <= 1.0)

    def test_diversity_s5(self):
        # S5 反向指标（素材口径）：两两 cosine 均值 ≤0.70——同构不同质
        vecs = self.ct.encode_all()
        ids = list(vecs)
        sims = [self.ct.space.cosine(vecs[ids[i]], vecs[ids[j]])
                for i in range(len(ids)) for j in range(i + 1, len(ids))]
        mean = sum(sims) / len(sims)
        self.assertLessEqual(mean, 0.70)
        self.assertGreater(mean, 0.0)     # 非正交死系统（有共通基因）


class TestGate(unittest.TestCase):
    """组7：总闸。"""

    @classmethod
    def setUpClass(cls):
        cls.g = ClusterGate()

    def test_self_check_all_green(self):
        sc = self.g.self_check()
        self.assertTrue(sc["ok"], json.dumps(sc, ensure_ascii=False)[:400])
        for k in ("numbering", "phases", "matrix", "edge_schema", "diversity"):
            self.assertIn(k, sc["checks"])
            self.assertTrue(sc["checks"][k]["ok"], k)

    def test_repo_urls_19(self):
        urls = self.g.repo_urls()
        self.assertEqual(len(urls), 19)
        self.assertIn("N19", urls)
        self.assertTrue(urls["C01"].endswith("holoaeon-c01-source"))

    def test_probe_module_fn(self):
        p = probe()
        self.assertTrue(p["ok"])
        self.assertEqual(p["cang_count"], 18)

    def test_fingerprint(self):
        fp = fingerprint()
        self.assertEqual(fp["module"], "c18_cluster")
        self.assertEqual(fp["ring"], 19)
        self.assertEqual(fp["seal"], "潮起开门，潮落闭嘴")

    def test_cli_probe_exit0(self):
        r = subprocess.run(
            [sys.executable, "-m", "holoaeon.c18_cluster", "probe"],
            capture_output=True, text=True, cwd=os.path.dirname(
                os.path.dirname(os.path.abspath(__file__))))
        self.assertEqual(r.returncode, 0, r.stderr)
        out = json.loads(r.stdout)
        self.assertTrue(out["ok"])

    def test_cli_fingerprint(self):
        r = subprocess.run(
            [sys.executable, "-m", "holoaeon.c18_cluster", "fingerprint"],
            capture_output=True, text=True, cwd=os.path.dirname(
                os.path.dirname(os.path.abspath(__file__))))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(json.loads(r.stdout)["module"], "c18_cluster")


if __name__ == "__main__":
    unittest.main()
````

## 7. 执行步骤 A–J（不得跳步）

- **A 断线恢复**：`git log --oneline -4` 核对实时 HEAD（预期 32ee152=V54
  回执态；若另有提交以实时为准并回填）。
- **B 落盘**：第 5/6 节两文件原样落盘（全新增）。
- **C 逐字节校验**：两文件 sha256 前 16 位比对第 3 节表（c18_cluster=15e42bc50083b23b /
  test=ba2d9f7f015a9b08）；不符即停。
- **D 测试**：`python -m unittest tests.test_v55_c18_cluster -v` → 47 例；
  六套联跑 V51-V55 → 实测数字回填；全量主套 discover → 实跑回填。
- **E CLI 冒烟**：`python -m holoaeon.c18_cluster probe`（exit 0，
  分化度 0.0603）；`fingerprint`；`repos`（19 个 URL）；`run`（五检查全绿）。
- **F 集群骨架验收（素材验收第一条）**：投喂侧 `.tmp_v55_in/scaffold_c18.py`
  产物在 `.tmp_v55_cluster/`——抽 3 仓独立跑
  `python -m unittest discover -s tests`（18/18 已实测，执行侧复验）。
- **G GitHub 建仓（外部不可逆，须碳基确认）**：`.tmp_v55_in/create_repos_v55.py`
  先 `--dry-run`（计划 18 仓）→ **碳基明确确认后** `--apply`（API 建 18 repo
  +git init+push main）。未确认则本步挂起，其余步骤不受阻。
- **H redline**：`python scripts/redline_scan.py` → 0 违规。
- **I 登记升版**：version_history FED 登记 V55 条目；README 门禁行补 V55
  口径（命令回读式）；DOC_VERSION 顺延 0.9.48→0.9.49。
- **J 五地同步 + 回执**：S1-S5 按惯例；回执按下节模板（head 自指按
  D-53-02 补正惯例）。

## 8. 回执 JSON 模板

```json
{
  "batch": "V55-C18-CLUSTER-BASE",
  "seal": "潮起开门，潮落闭嘴",
  "head": "<40位SHA>",
  "doc_version": "0.9.49（顺延实值）",
  "ring": 19,
  "source": "两份外部 AI 蓝图（V3 18仓+LINK-01 连通）四人组扬弃后的可测子集：取领域本体/编号体系/五行相位/边Schema口径/反同质化，弃78边/108641索引/20项瀑布/从零重建（机制全在仓——18仓=N19正交投影）",
  "files_landed": ["holoaeon/c18_cluster.py",
                    "tests/test_v55_c18_cluster.py"],
  "byte_identity": {"expect": "2/2 逐字节命中（c18_cluster=15e42bc50083b23b/test=ba2d9f7f015a9b08）"},
  "cang_registry": {"count": 18, "fields": 9, "phases": "木3火3土3金3水3+枢纽3",
                     "n19": "唯一锚（矩阵行全连 1.0）"},
  "coupling_matrix": {"size": "19x19", "symmetric": true, "derivation": "五行无向亲和（生0.8/同0.6/克0.4/枢纽1.0）——弃素材78边虚构映射"},
  "edge_schema": {"types": 4, "required_fields": 12, "hard_constraints": "ttl>=12+decay(0,1)+rollback"},
  "wuxing": {"tiers": 5, "note": "补全素材缺的被生方向（显式声明）"},
  "reuse_map": {"entries": 12, "verified": "import 实测全真——素材待新建机制全在仓"},
  "diversity_s5": {"mean_similarity": 0.0603, "threshold": "<=0.70 同构不同质"},
  "scaffold": {"cangs": 18, "independent_run": "18/18（108 例骨架测试）",
                "location": ".tmp_v55_cluster/（交执行侧建仓推送）"},
  "github_create": {"status": "<dry-run 已跑/碳基确认后 --apply>",
                     "repos": "github.com/weideyouni/holoaeon-c01-...-c18- 共18个"},
  "tests": "<V55 47 例实测> + 六套联跑 <244 实测回填>",
  "redline": "0 违规（实数回读）",
  "dimension_check": {"VERSION": "0.9.1", "layers": 8, "PACK_ORDER": 9},
  "v56_handover": "连通件候选：event_propagator（事件传播四步实测化）/双向共演化退化判据/骨架 git submodule 引入 N19/V50 遗留两条+千问P0四条继续在队",
  "verdict": "<PASS/FAIL>"
}
```

## 9. 本包不做什么（显式边界）

1. **不在本包实际建 GitHub 仓**（外部不可逆动作——G 步须碳基确认 --apply）。
2. **不照搬素材任何纸面数字**（78 边/108641 索引/20 项维度瀑布——弃件实录在 0.5）。
3. **不重写在仓机制**（心跳/经络/卡尔曼/贝叶斯/布赫场/莫比乌斯/克莱因/语义/
   总线/契约全在 N19——REUSE_MAP 指针化）。
4. **不实现 event_propagator/共演化算子**（V56+ 候选——本批管"账本+骨架+矩阵"，
   传播留后续批按可测判据增量落地）。
5. **不改 N19 本体结构**（素材"N19 只扩展不重构"采信——本批纯新增两件）。
6. **不做 18 仓的业务逻辑**（每仓只有同构骨架+第一性原理问题——业务域
   实现是各仓自己的后续批次）。
7. **不虚构相位表穷举**（木3火3土3金3水3+枢纽3——测试穷举断言实测）。

> 封口密语：**潮起开门，潮落闭嘴**
