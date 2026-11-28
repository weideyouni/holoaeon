# AGENT_FEED_V11_CITY_STATE_FUSION — 城邦架构融合升级投喂包

> **编号**：V11（接续 V8/V9/V10）
> **日期**：2026-11-03 16:30
> **总监**：WorkBuddy 技术执行总监（四人组：P1探微/P2筑基/P3构弦/P4持衡）
> **执行**：豆包程序员突击队
> **终审**：潘老师（碳基终审）
> **封口密语**：潮起开门，潮落闭嘴

---

## 使用说明

本投喂包是**一键复制粘贴**的完整信息包。豆包收到后：
1. 通读全文，理解基线红线、城邦词汇、方法论、V8-V10历程
2. 按"第七章 执行指令"操作
3. 每步完成后跑 selftest，确认 25/25 PASS + diff0 不漂
4. 产出回执 JSON

---

## 第一章 基线声明与红线

### 1.1 项目身份

| 项 | 值 |
|---|---|
| 项目 | HoloAeon（好嘞预案） |
| 路径 | F:\doubaowork\holoaeon\ |
| GitHub | weideyouni/holoaeon |
| HEAD | 2c9a394 (V6.1-B5) |
| VERSION | 0.9.1（**冻结**） |
| DOC_VERSION | 0.9.10 |
| diff0 黄金值 | 2fc892cf9af6e755 |
| selftest | 25/25 PASS |
| PACK_ORDER | 9（25agents / 47skills） |
| EXTRA_PACK_ORDER | 12（含 topology_resonance） |
| Guard | L1-L8 内置 + L9(path_gate,已挂载) + L10(bayesian,**待实现**) |

### 1.2 内核能力（C1-C12）

| 编号 | 能力 | 工程概念 |
|------|------|----------|
| C1 | envelope | 统一信封/消息原语 |
| C2 | bus | 发布/订阅/路由消息总线 |
| C3 | agent | 智能体原语（role+inbox+step） |
| C4 | skill | 技能契约与注册 |
| C5 | memory | 记忆存储与持久化 |
| C6 | scheduler | 时钟/节拍（健康检查+快照） |
| C7 | guard | 守卫/策略边界 |
| C8 | kernel | 内核（生命周期/装配/恢复） |
| C9 | graph | 自适应协作图（投影/路由/根因） |
| C10 | cluster | 多线程 Actor 邮箱集群 |
| C11 | hypervector | VSA/HDC 超维表示（可选） |
| C12 | model_adapter | 模型适配（可选） |

### 1.3 矩阵配置

```python
MatrixConfig: rows=1331, cols=1331, sparse=True, node_capacity=108641
  → design_grid = 1331×1331 = 1,771,561（逻辑节点，稀疏实例化，不预分配）

SchedulerConfig: tick_interval_ms=500, sync_mode="adaptive"
  → body_count=70, state_dim=768, alpha=0.18

GuardConfig: layers=8, product_layer_guard=True
  → L1-L8 内置串联 + L9 走 extra_layers 通道

AdaptiveGraphConfig: node_count=17, learning_rate=0.12, decay=0.99
  → geometry_radius=2（六边形邻域19圆）
```

### 1.4 红线（不可触碰）

| 红线 | 规则 | 原因 |
|------|------|------|
| BUILTIN_LAYERS | L1-L8 函数一个字符不改 | 参与 diff0 黄金值 |
| VERSION | "0.9.1" 冻结 | 写进回执参与 ReproHash |
| layers | =8 不改 | GuardConfig.layers 参与维度锁 |
| PACK_ORDER | 9 不动 | G15 断言 n_agents==25/n_skills==47 |
| graph.py | 不碰 | 核心运行时 |
| scheduler.py | 不碰 | 核心运行时 |
| hypervector.py | 不碰 | 核心运行时 |
| kernel.py submit | 不改 | 签发逻辑参与 diff0 |

### 1.5 可改范围

| 可改项 | 方式 | 约束 |
|--------|------|------|
| 扩展包 | EXTRA_PACK_ORDER 追加 | G15 不断言 EXTRA 数量（下界检查 ≥7） |
| Guard 附加层 | extra_layers 通道 | 不计入 layers=8 维度锁 |
| 新文件 | 全新 .py | 不导入旧模块即不漂移 diff0 |
| DOC_VERSION | 可升级 | 不参与 diff0 计算 |
| spec.py 新字段 | GuardConfig 追加字段 | 不改已有字段值 |

---

## 第二章 城邦架构九层词汇表

> 来源：城邦视角的多智能体架构术语体系
> 用途：作为 V11 升级的**基础词汇表**，每个术语都与 HoloAeon 现有组件建立映射

### 2.1 图结构层：Graph / Topology

| 术语 | 定义 | HoloAeon 映射 |
|------|------|---------------|
| Graph Engineering | 把多个 Agent、工具、规则组织成可执行图的工程方法 | HoloAeon AdaptiveGraph（C9） |
| Graph | 多智能体执行图：节点+边+状态+运行时 | AdaptiveGraph（node_count=17） |
| Topology | 智能体连接结构（星型/树型/网状/流水线/蜂群） | topology_resonance_pack 的 resonance_node |
| DAG | 有向无环图，无循环依赖的工作流 | HoloAeon 工作流（线性执行） |
| Cyclic Graph | 带回边的图，支持重试/反思/辩论 | 莫比乌斯边（mobius_edge，回边自指） |
| Subgraph | 子图，可嵌套的局部图结构 | 曼陀罗扇出（mandala_fanout，一拖八子图） |

### 2.2 节点层：Node / Agent / Role

| 术语 | 定义 | HoloAeon 映射 |
|------|------|---------------|
| Node | 图中执行单元（Agent/模型调用/代码/工具/审批点） | Agent（C3）+ Skill（C4） |
| Agent | 具备感知/推理/行动能力的智能体 | Agent 原语（role+inbox+step） |
| Sub-Agent | 主 Agent 调用的子智能体 | Worker Agent 角色 |
| Orchestrator | 拆解任务/路由子任务/聚合结果/处理异常 | Scheduler（C6）+ Router |
| Supervisor | 层级式架构中的监督者 | Guard（C7） |
| Router | 根据任务类型路由到合适节点 | Bus（C2）地址路由 |
| Planner | 任务规划/步骤拆解/路径生成 | optimization_pack 的 dao_define_problem |
| Validator | 对节点输出校验/评审/质量把关 | bayesian_guard + redline 扫描 |
| Human-in-the-loop | 需人工确认/审批/反馈的节点 | product_layer_guard（L9 路径闸门） |

### 2.3 边层：Edge / Handoff / Routing

| 术语 | 定义 | HoloAeon 映射 |
|------|------|---------------|
| Edge | 连接两节点的边，承载控制流/数据流/依赖 | AdaptiveGraph 边（learning_rate=0.12） |
| Conditional Edge | 条件边，根据状态决定走向 | Guard Verdict（allow/advise/block） |
| Parallel Edge | 并行边，触发多节点同时执行 | cluster（C10）多线程 Actor |
| Merge Edge | 汇合边，合并并行分支结果 | kernel.submit 聚合 |
| Back Edge | 回边，回到前序节点（重试/修正/迭代） | mobius_edge（莫比乌斯翻转） |
| Handoff | 控制权交接（任务/上下文/责任转移） | Envelope（C1）消息传递 |
| Routing Contract | 路由契约（数据格式/触发条件/权限边界） | GuardConfig + metadata permission |

### 2.4 状态层：State / Memory / Context

| 术语 | 定义 | HoloAeon 映射 |
|------|------|---------------|
| State | 共享状态（任务目标/中间结果/进度/约束） | Memory（C5）working/longterm |
| Shared State | 多节点共同读写的全局状态 | Bus（C2）发布订阅 |
| Local State | 节点内部状态（执行期间有效） | Agent.inbox |
| State Reducer | 把增量更新合并到全局状态 | kalman_state（卡尔曼滤波+快照） |
| Memory | 短期上下文 + 长期知识库 | Memory（C5）archive |
| Context | 当前执行所需上下文 | Envelope.metadata |
| Checkpoint | 状态快照（中断恢复/断点续跑） | SchedulerConfig.snapshot_enabled=True |

### 2.5 运行时层：Runtime / Harness / Runner

| 术语 | 定义 | HoloAeon 映射 |
|------|------|---------------|
| Runtime | 调度节点/传递状态/条件判断/并行/失败处理/轨迹 | Kernel（C8）+ Scheduler（C6） |
| Harness | 运行底座（模型调用/上下文/工具网关/权限/异常） | Kernel 装配 |
| Runner | 实际执行节点逻辑的运行器 | Agent.step() |
| Scheduler | 调度器（何时启动/顺序/并行） | Scheduler（C6）tick=500ms |
| Guardrail | 安全约束（限制行为边界/防越权/幻觉/危险） | Guard（C7）L1-L9 |
| Trace | 执行轨迹（输入/输出/耗时/状态/决策路径） | audit（L7 审计层） |
| Audit | 审计机制（事后回放/责任追踪/合规检查） | L7 + redline 扫描 |
| Replay | 回放能力（基于历史轨迹/CHECKPOINT 重新执行） | Memory replay + snapshot |

### 2.6 通信与协议层

| 术语 | 定义 | HoloAeon 映射 |
|------|------|---------------|
| A2A | Agent-to-Agent 协议（发现/分发/同步/对等通信） | Bus 地址路由 + Envelope |
| ACP | Agent Communication Protocol（跨框架互操作） | Envelope PROTOCOL_ID |
| MCP | Model Context Protocol（工具/数据源/上下文访问） | model_adapter（C12） |
| Message Flow | 消息流（节点间传递的数据载荷） | Envelope.payload |
| Control Flow | 控制流（执行顺序/分支/循环/终止信号） | Guard Verdict + Scheduler tick |
| State Flow | 状态流（图层级传播的共享上下文） | Memory + Bus pub-sub |
| Event Bus | 事件总线/发布订阅（解耦异步通信） | Bus（C2） |

### 2.7 组织与协作模式

| 术语 | 定义 | HoloAeon 映射 |
|------|------|---------------|
| Orchestrator-Worker | 中心化编排（一个分发，多个执行） | Scheduler + Agent 矩阵 |
| Hierarchical | 层级式（顶层→Supervisor→Worker） | Guard L1-L9 层级 + PACK_ORDER |
| Swarm | 蜂群（对等协作，局部规则自主交接） | topology_resonance 自组织节点分配 |
| Pipeline | 流水线（固定顺序依次经过多节点） | 工作流（workflow）线性执行 |
| Fan-out/Fan-in | 扇出扇入（拆给多Agent并行→聚合） | mandala_fanout（一拖八）+ kernel聚合 |
| Group Chat | 群聊（多Agent同一对话空间协商） | Bus 广播 + 多 Agent inbox |
| Blackboard | 黑板（共享黑板读写，间接协作） | Memory shared state |
| Agent Registration | 注册与发现（Orchestrator 知道有哪些可用 Agent） | PACK_REGISTRY + EXTRA_PACK_REGISTRY |
| Agent Card | 能力描述卡片（职责/接口/约束/认证） | Skill manifest + DomainPack.key |

### 2.8 可观测与治理层

| 术语 | 定义 | HoloAeon 映射 |
|------|------|---------------|
| Observability | 可观测性（监控节点状态/延迟/错误率/资源） | selftest G1-G25 + Scheduler 健康检查 |
| Traceability | 可追溯性（每步决策/数据/状态都有记录） | L7 审计 + L8 一致性 |
| Loop Detection | 循环检测（防止无限 handoff/死循环） | klein_convergence（克莱因收敛+熔断） |
| Timeout Control | 超时控制（限制节点/任务最大执行时间） | SchedulerConfig.tick_interval_ms |
| Retry Policy | 重试策略（失败后是否重试/次数/退避） | mobius_edge（回边重试） |
| Circuit Breaker | 熔断（持续失败时暂时隔离） | klein_convergence 熔断机制 |
| Permission/Policy | 权限策略（控制节点访问哪些工具/数据） | L4 权限匹配 + L9 路径闸门 |

### 2.9 城邦隐喻对应表

| 城邦隐喻 | 多智能体术语 | HoloAeon 组件 |
|----------|-------------|---------------|
| 城邦版图 | Graph / Topology | AdaptiveGraph（C9） |
| 城市/职能机构 | Node / Agent | Agent（C3）+ Skill（C4） |
| 道路与法令 | Edge / Routing Contract | Bus（C2）+ Guard（C7） |
| 城邦档案 | State / Memory / Checkpoint | Memory（C5）+ Snapshot |
| 市政运行系统 | Runtime / Harness | Kernel（C8）+ Scheduler（C6） |
| 外交协议 | A2A / ACP / MCP | Envelope（C1）+ Bus（C2）+ model_adapter（C12） |
| 治理规则 | Guardrail / Policy / Audit | Guard（C7）L1-L9 + redline |

---

## 第三章 方法论五章：机械优化→城邦张量映射

> 来源：《多智能体城邦架构设计白皮书》方法论篇
> 核心思维主线：**张量与向量的转换**
> 双重视角：左手钥匙（数学原始意图）+ 右手钥匙（架构组织隐喻）

### 第一章：道——优化问题的本体论与城邦世界观

**城邦的"宪法"**：
- **设计变量 X** → 智能体参数空间（角色定义/权限等级/通信带宽/记忆容量）→ 高维张量
- **目标函数 f(X)** → 全局效用函数（生存率/任务完成率/能耗最低化）→ 城邦健康度
- **约束条件 g(X),h(X)** → 协议与伦理边界（通信限制/安全红线/资源上限）→ 硬约束

**几何解释**：可行域 = 高维流形（Manifold），最优解位于边界或曲率极值点 → Graph 拓扑结构限制

**建模步骤**：明确问题 → 确定变量 → 建立函数 → 简化假设
**张量视角**：将复杂业务逻辑"向量化"（审批流程 → 状态转移矩阵）
**自组织相似性**：模型必须保留原系统核心动力学特征，非过度简化

**HoloAeon 落地**：MatrixConfig(rows=1331, cols=1331) 即城邦参数空间；GuardConfig 即约束条件；selftest G16(7/7优化收敛) 即目标函数验证

### 第二章：法——微积分基石与梯度流动的拓扑意义

**方向导数与梯度**：
- 梯度 = "价值导向" → 告诉 Agent 往哪个方向调整参数获最大奖励 → 隐形指挥棒
- 梯度是一阶张量（向量），定义损失曲面的局部几何形态

**泰勒展开**：
- "有限理性"的数学表达 → Agent 无法预知全局，只能基于当前状态+局部趋势短视预测
- 泰勒展开是 Agent "思维模拟"的基础算法

**凸集/凸函数/凸规划**：
- 凸优化保证局部最优即全局最优 → "可治理性"判据
- 非凸 → 局部陷阱（部门墙/信息茧房）→ 需模拟退火/遗传算法

**HoloAeon 落地**：AdaptiveGraph(learning_rate=0.12) 即梯度下降步长；fa_gradient_analysis 即梯度分析技能

### 第三章：术——约束处理与拉格朗日的"契约精神"

**拉格朗日乘子法**：
- lambda = "内部定价机制" → 资源紧缺时 lambda 升高 → 自动抑制低效需求 → 市场经济机制

**KKT 条件**：
- 互补松弛性：规则没被触犯→惩罚力度为零；资源耗尽→价格机制启动
- 对应组织中的"例外管理原则"：常规靠自律（无约束优化），临界靠他律（约束生效）
- 泛化：KKT = 状态机切换逻辑 → 设计自适应 Agent 行为模式

**惩罚函数法**：
- 不直接禁止，而是让代价巨大（降信誉分/减算力配额）→ 柔性约束

**HoloAeon 落地**：shu_constraint_handling(KKT+惩罚) 即约束处理技能；Guard L4(权限)+L9(路径闸门) 即硬约束；product_layer_guard 即惩罚机制

### 第四章：器——搜索算法与智能体进化策略

| 算法 | 城邦映射 | HoloAeon 技能 |
|------|----------|---------------|
| 一维搜索（牛顿切线/抛物线） | Agent 单点试错-修正循环 | qi_algorithm_selection |
| 最速下降法 | 沿阻力最小方向进化（峡谷震荡缺点） | fa_gradient_analysis |
| 牛顿法/共轭梯度 | 高阶认知（知道坡度变化率），经验复用 | qi_algorithm_selection(newton) |
| 变尺度法 DFP/BFGS | 动态环境适应（心理模型 H 矩阵迭代修正） | kalman_state（尺度矩阵=二阶张量） |
| 直接搜索（单纯形/鲍威尔） | 群体智能与盲搜（团队蠕动/反射/扩张） | dissipation_measure |
| 线性规划/修正单纯形 | 物流与算力分配（高维张量流实时调度） | klein_convergence |

**关键洞察**：
- 尺度矩阵 H = 二阶张量 → 定义参数空间的"度量衡" → 动态变化
- 单纯形法 = 团队在解空间中蠕动/反射/扩张 → 多智能体编队协作的几何形态
- 鲍威尔法共轭方向 = 团队长期合作形成的"默契"

### 第五章：升维——从希尔伯特空间到莫比乌斯城邦

**随机方向法/复合形法**：
- 引入随机性跳出局部最优 → 鼓励"创新"和"异见" → 防止组织僵化

**希尔伯特向量空间**：
- 完备内积空间 → 语义空间几何化 → 相似度=内积，推理=投影
- Agent 沟通不再是离散符号，而是高维希尔伯特空间中的向量运算

**莫比乌斯扩张**：
- 单侧曲面，无内外之分，无限循环 → 数据飞轮与自我指涉
- 城邦输出（行动）反成输入（感知）→ 训练数据与模型参数在同一流形上无限纠缠 → 螺旋上升

**克莱因瓶收敛**：
- 无边界高维闭合曲面 → 去中心化终极形态 → 没有中心没有边缘，任何一点都是中心
- 收敛不是静止，而是高维空间中动态的、拓扑稳定的平衡态

**贝叶斯折射衍射**：
- 所有优化算法都是确定性假设下的特例
- 真正的智能是在概率波干涉中寻找路径
- 城邦架构最终是设计一个容纳不确定性、利用不确定性创新的概率机器

**HoloAeon 落地**：
- hilbert_project(40维投影) → 希尔伯特空间
- mobius_edge(莫比乌斯翻转) → 莫比乌斯扩张
- klein_convergence(克莱因收敛+熔断) → 克莱因瓶收敛
- bayesian_guard(贝叶斯守卫) → 贝叶斯折射衍射
- dissipation_measure(耗散熵) → 自组织相似性耗散结构

---

## 第四章 V8-V10 升级历程回顾

### 4.1 V8：批2-批4融合（已执行✅）

| 批次 | 内容 | 状态 |
|------|------|------|
| 批2 | L9 路径闸门：guard.py 加 l9_product_path 函数 + Guard.__post_init__ 条件挂载（走 extra_layers）；spec.py GuardConfig 加 product_layer_guard 字段 | ✅ 已落地 |
| 批3 | 产品层三件套：frontend_adapter.py（stdin/stdout JSON协议）+ demo_product.py + install.sh/install.bat + pyproject.toml [project.scripts] | ✅ 已落地 |
| 批4 | 领域化解耦：tcm_rehab_pack.py（4技能2角色1工作流）→ 第11扩展包；skill_matrix_index.json 删词1600味；runtime_audit.py 加 medical_context | ✅ 已落地 |

**diff0 保护**：BUILTIN_LAYERS 不改 / VERSION 冻结 / layers=8 不改 / PACK_ORDER 不动 / EXTRA_PACK_ORDER 10→11（下界检查不破坏）

### 4.2 V9：拓扑共振包（已执行✅）

**投喂源**：潘老师两组概念融合——
- A组（数学概念）：1331×1331共振、曼陀罗一拖八、莫比乌斯扩张、克莱因收敛、希尔伯特空间、卡尔曼滤波、贝叶斯推理、耗散结构
- B组（城邦术语）：Node-State-Edge-Runtime-Graph-Topology

**核心哲学**：自组织相似性耗散结构——每个智能体是小节点，相似性边连接，能量流入驱动熵减，共振超阈值触发涌现

**交付物**：
- topology_resonance_pack.py（第12扩展包）
- 8技能/3角色/1工作流（初始版）→ 后扩展为 14技能/5角色/2工作流
- spec.py DOC_VERSION 0.9.9→0.9.10

**8基础技能**：
1. resonance_node（1331共振）
2. mandala_fanout（一拖八扇出）
3. mobius_edge（莫比乌斯翻转回边）
4. klein_convergence（克莱因收敛+熔断）
5. kalman_state（卡尔曼滤波+快照）
6. bayesian_guard（贝叶斯守卫）
7. hilbert_project（希尔伯特投影）
8. dissipation_measure（耗散熵）

**6四人组技能**（WorkBuddy端独立固化，不碰源码）：
9. dao_define_problem（道步：设计变量+目标函数+约束）
10. fa_gradient_analysis（法步：梯度方向+泰勒预测+凸性）
11. shu_constraint_handling（术步：拉格朗日+KKT+惩罚）
12. qi_algorithm_selection（器步：梯度/牛顿/共轭/DFP/单纯形）
13. quartet_tensor（四人组张量：权重矩阵+共振+熵+涌现）
14. emergence_chain（涌现链闭环：道→法→术→器→升维→共振→涌现）

### 4.3 V10：拓扑共振集成（投喂包已设计，豆包未执行❌）

| 批次 | 内容 | 状态 |
|------|------|------|
| 批A | Graph 集成：topology_resonance_pack.py 追加 3 函数（graph_mandala_expand / graph_mobius_flip / graph_klein_convergence），不碰 graph.py | ❌ 待执行 |
| 批B | Guard L10 贝叶斯层：guard.py 加 l10_bayesian 函数 + 条件挂载（同 L9 模式走 extra_layers）；spec.py GuardConfig 加 bayesian_guard 开关。BUILTIN_LAYERS 不动 | ❌ 待执行 |
| 批C | Runtime 增强：新建 topology_runtime.py（StateReducer / Checkpoint / CircuitBreaker / DissipationMonitor），全新文件 | ❌ 待执行 |

### 4.4 当前工作树状态

```
已修改（4文件）：
  M benchmarks/README.md
  M benchmarks/results-0.9.1.json
  M holoaeon/packs/__init__.py        ← V9 注册 topology_resonance
  M holoaeon/spec.py                  ← DOC_VERSION 0.9.10

未跟踪（投喂包文档）：
  ?? AGENT_FEED_V5/V6/V7/V8/V9/V10_*.md
  ?? BASELINE_STATUS_20261103.md
  ?? QUARTET_SYSTEM_UPGRADE_20261103.md
  ?? COMMERCIAL_FEASIBILITY_REPORT_20261103.md
  ?? COMMERCIAL_LANDING_SOP_20261103.md
  ?? STANDARD_BASED_EVALUATION_20261103.md
```

---

## 第五章 四人组工具包现状

### 5.1 工具包信息

| 项 | 值 |
|---|---|
| 文件 | F:\doubaowork\quartet_toolkit.py |
| 全域加载 | site-packages/quartet_toolkit.pth → `import quartet_toolkit` |
| 依赖 | 零依赖（纯标准库，不 import holoaeon） |
| 技能数 | 14（8基础+6四人组） |
| WorkBuddy技能 | C:\Users\Administrator\.workbuddy\skills\quartet-director-toolkit\SKILL.md |

### 5.2 五步决策协议

```
道(P4持衡主导) → 定义问题：设计变量+目标函数+约束条件
    ↓
法(四人共评)   → 梯度分析：方向+泰勒预测+凸性+可治性
    ↓
术(P3构弦主导) → 约束处理：拉格朗日乘子+KKT条件+惩罚函数
    ↓
器(P2筑基主导) → 算法选择：梯度/牛顿/共轭/DFP/单纯形决策树
    ↓
升维(P1探微主导)→ 验证：希尔伯特投影+莫比乌斯自指+克莱因收敛+贝叶斯守卫
    ↓
共振检测 → 涌现判断
```

### 5.3 权重矩阵

| 步骤 | P1探微 | P2筑基 | P3构弦 | P4持衡 |
|------|--------|--------|--------|--------|
| 道 | 0.3 | 0.3 | 0.3 | **0.5** |
| 法 | 0.2 | 0.3 | 0.3 | 0.3 |
| 术 | 0.2 | 0.3 | **0.5** | 0.3 |
| 器 | 0.2 | **0.5** | 0.3 | 0.3 |
| 升维 | **0.5** | 0.3 | 0.4 | 0.4 |

### 5.4 涌现条件

| 条件 | 阈值 | 含义 |
|------|------|------|
| P2×P3 共振 | ≥0.7 | 工程与架构高度对齐 |
| P1 愿景 | ≥0.6 | 愿景足够清晰 |
| P4 风险 | ≤0.4 | 风险可控（持衡不主导） |
| order 秩序 | >0.30 | 四人分歧低，秩序高 |

**验证结果**（emergence_chain "技术执行总监就位"）：
- P1=0.85, P2=0.85, P3=0.85, P4=0.30
- order=0.52, emergence=**True** ✅

---

## 第六章 融合升级方案

### 6.1 核心融合：城邦术语 × 方法论 × V9/V10 技能 交叉映射

将第二章九层词汇表、第三章方法论五章、V9的14技能做三维交叉映射，形成**升级路线矩阵**：

| 城邦层 | 方法论章 | V9/V10 技能 | 升级方向 |
|--------|---------|-------------|----------|
| Graph/Topology | 道（流形/可行域） | resonance_node | 1331×1331 共振 → Graph 拓扑初始化 |
| Node/Agent | 器（单纯形编队） | mandala_fanout | 一拖八扇出 → Agent 注册发现 |
| Edge/Handoff | 升维（莫比乌斯） | mobius_edge | 回边翻转 → Conditional+Back Edge |
| State/Memory | 术（KKT 状态机） | kalman_state | 卡尔曼滤波 → State Reducer+Checkpoint |
| Runtime/Harness | 法（梯度调度） | klein_convergence | 克莱因收敛 → Circuit Breaker+熔断 |
| Guardrail | 升维（贝叶斯） | bayesian_guard | 贝叶斯守卫 → **L10 层（V10批B）** |
| Observability | 器（收敛度量） | dissipation_measure | 耗散熵 → Trace+Audit 增强 |
| Protocol(A2A/MCP) | 道（约束=协议） | — | Envelope+Bus 已有，无需新增 |
| Org Pattern | 器（算法=模式） | quartet_tensor | 四人组张量 → Orchestrator-Worker 权重 |

### 6.2 Node-State-Edge-Runtime 四核心概念矩阵化

将城邦四个核心概念转成矩阵化表示（方法论第五章的"张量视角"）：

```
Node（节点）→ 1331×1331 矩阵中的逻辑单元
  属性向量 = [role, permission, bandwidth, memory_capacity, ...]
  → MatrixConfig.node_capacity = 108641

State（状态）→ 沿图流动的结构化对象
  状态向量 = [task_goal, intermediate_result, progress, constraints, ...]
  → SchedulerConfig.state_dim = 768

Edge（边）→ 节点间连接
  边权重 = similarity × learning_rate × decay
  → AdaptiveGraphConfig.learning_rate = 0.12, decay = 0.99

Runtime（运行时）→ 调度+传递+判断+并行+失败+轨迹
  运行时向量 = [tick, schedule_order, parallel_count, retry_policy, trace, ...]
  → SchedulerConfig.tick_interval_ms = 500
```

### 6.3 自组织相似性耗散结构的工程实现

**核心哲学**（V9 已确立）：每个智能体是小节点，相似性边连接，能量流入驱动熵减，共振超阈值触发涌现

**工程映射**：
```
能量流入 = 任务输入（Envelope payload）
相似性边 = AdaptiveGraph 边权重（learning_rate × decay）
熵减 = dissipation_measure 计算的 order 值上升
共振超阈值 = resonance_node 检测的共振对数
涌现 = emergence_chain 的 emergence=True（四条件全满足）
```

**耗散结构条件**：
1. 开放系统（有外部输入）← Envelope 接收任务
2. 远离平衡态（有能量流入）← Scheduler tick 持续驱动
3. 非线性相互作用 ← AdaptiveGraph 边权重非线性（decay×learning_rate）
4. 涨落放大 ← resonance_node 共振检测 + mobius_edge 回边反馈

### 6.4 V11 升级路线

**V11 定位**：城邦架构融合——将 V9 的 14 技能与城邦九层词汇表深度映射，补齐 V10 未执行的 3 批，并新增城邦治理层。

| 步骤 | 内容 | 依赖 |
|------|------|------|
| V11-A | 执行 V10 批A：topology_resonance_pack.py 追加 3 Graph 函数 | 无（追加函数，不碰 graph.py） |
| V11-B | 执行 V10 批B：guard.py 加 L10 bayesian 层 | V11-A（bayesian_guard 技能已存在） |
| V11-C | 执行 V10 批C：新建 topology_runtime.py | V11-A（Runtime 依赖 Graph 函数） |
| V11-D | 城邦治理增强：topology_resonance_pack.py 追加 2 治理技能 | V11-B（依赖 L10） |
| V11-E | 文档升级：DOC_VERSION 0.9.10→0.9.11 | 全部完成后 |

### 6.5 V11-D 新增 2 治理技能设计

基于城邦第八层（可观测与治理）和第二章方法论，新增：

1. **city_state_governance**（城邦治理）
   - 功能：Loop Detection（循环检测防止无限 handoff）+ Circuit Breaker（熔断）+ Retry Policy（重试策略）
   - 实现：纯标准库，基于 klein_convergence 的熔断机制扩展
   - 城邦映射：治理规则 → Guardrail/Policy/Audit

2. **dissipation_emergence_monitor**（耗散涌现监控）
   - 功能：Observability（节点状态/延迟/错误率）+ Traceability（决策追溯）+ 耗散熵趋势
   - 实现：纯标准库，基于 dissipation_measure 扩展为时间序列监控
   - 城邦映射：可观测性 → Observability/Traceability

---

## 第七章 给豆包的执行指令

### 7.0 前置确认（执行前必做）

```bash
cd F:/doubaowork/holoaeon
git rev-parse HEAD          # 确认 = 2c9a394
python -m holoaeon.selftest  # 确认 25/25 PASS
grep VERSION holoaeon/spec.py  # 确认 = "0.9.1"
grep DOC_VERSION holoaeon/spec.py  # 确认 = "0.9.10"
```

### 7.1 V11-A：Graph 集成（执行 V10 批A）

**操作**：在 `holoaeon/packs/topology_resonance_pack.py` 末尾追加 3 个函数

**函数1 graph_mandala_expand**：
```python
def graph_mandala_expand(graph, center_node_id: int, fanout: int = 8):
    """曼陀罗扇出：以 center_node 为中心，向 graph 添加 fanout 个子节点。
    不修改 graph.py，仅调用 graph.add_edge()。
    城邦映射：Fan-out/Fan-in 模式 → Subgraph 嵌套"""
    # 纯标准库，调用 AdaptiveGraph 已有接口
```

**函数2 graph_mobius_flip**：
```python
def graph_mobius_flip(graph, node_a: int, node_b: int):
    """莫比乌斯翻转：在两个节点之间建立双向回边（Back Edge）。
    城邦映射：Cyclic Graph → 重试/反思/迭代循环"""
```

**函数3 graph_klein_convergence**：
```python
def graph_klein_convergence(graph, max_iter: int = 100, threshold: float = 0.3):
    """克莱因收敛：迭代收敛图权重直到拓扑稳定，含熔断。
    城邦映射：克莱因瓶 → 无边界动态平衡态 → Circuit Breaker"""
```

**约束**：
- 不碰 graph.py / scheduler.py / hypervector.py
- 只在 topology_resonance_pack.py 内追加函数
- 函数调用 AdaptiveGraph 已有接口（add_edge/get_edges 等）

**验证**：
```bash
python -c "from holoaeon.packs.topology_resonance_pack import TopologyResonancePack; p=TopologyResonancePack(); print('OK')"
python -m holoaeon.selftest  # 25/25 PASS
```

### 7.2 V11-B：Guard L10 贝叶斯层（执行 V10 批B）

**操作1**：guard.py 追加 l10_bayesian 函数
```python
def l10_bayesian(env: Envelope) -> Optional[Verdict]:
    """L10 贝叶斯守卫：基于先验概率+似然比做贝叶斯决策。
    走 extra_layers 通道，不计入 layers=8。
    城邦映射：贝叶斯折射衍射 → 不确定性终极处理"""
    # 纯标准库，计算 P(block|evidence) 与阈值比较
```

**操作2**：Guard.__post_init__ 条件挂载 L10（同 L9 模式）
```python
# 在 Guard.__post_init__ 中：
if config.bayesian_guard:
    self.layers.append(l10_bayesian)  # 追加到 extra_layers
```

**操作3**：spec.py GuardConfig 追加字段
```python
# GuardConfig 追加：
bayesian_guard: bool = False  # L10 贝叶斯层（默认关，可开）
```

**约束**：
- BUILTIN_LAYERS(L1-L8) 一个字符不改
- layers=8 不改
- L9 不改
- L10 走 extra_layers 通道

**验证**：
```bash
python -c "from holoaeon.guard import l10_bayesian; print('L10 OK')"
python -m holoaeon.selftest  # 25/25 PASS
```

### 7.3 V11-C：Runtime 增强（执行 V10 批C）

**操作**：新建 `holoaeon/topology_runtime.py`（全新文件）

```python
# topology_runtime.py — 城邦运行时增强
# 全新文件，不导入旧模块（除 Envelope/Memory 类型提示）

class StateReducer:
    """状态归约器：把节点增量更新合并到全局状态。
    城邦映射：State Reducer → Shared State 一致性"""

class Checkpoint:
    """状态快照：中断恢复/断点续跑/时间旅行调试。
    城邦映射：Checkpoint → Replay 能力"""

class CircuitBreaker:
    """熔断器：持续失败时隔离节点。
    城邦映射：Circuit Breaker → Retry Policy + Loop Detection"""

class DissipationMonitor:
    """耗散监控：Observability + Traceability + 耗散熵趋势。
    城邦映射：可观测与治理层"""
```

**约束**：全新文件，不碰任何已有文件

**验证**：
```bash
python -c "from holoaeon.topology_runtime import StateReducer; print('Runtime OK')"
python -m holoaeon.selftest  # 25/25 PASS
```

### 7.4 V11-D：城邦治理增强

**操作**：在 topology_resonance_pack.py 追加 2 个治理技能

```python
# 技能15: city_state_governance（城邦治理）
def skill_city_state_governance(...):
    """Loop Detection + Circuit Breaker + Retry Policy
    基于 klein_convergence 扩展，纯标准库"""

# 技能16: dissipation_emergence_monitor（耗散涌现监控）
def skill_dissipation_emergence_monitor(...):
    """Observability + Traceability + 耗散熵趋势
    基于 dissipation_measure 扩展为时间序列，纯标准库"""
```

**约束**：追加到 topology_resonance_pack.py，不碰其他文件

**验证**：
```bash
python -c "from holoaeon.packs.topology_resonance_pack import TopologyResonancePack; p=TopologyResonancePack(); print(len(p.skills))"
python -m holoaeon.selftest  # 25/25 PASS
```

### 7.5 V11-E：文档升级

**操作**：spec.py DOC_VERSION 0.9.10 → 0.9.11

### 7.6 最终验证清单

```bash
cd F:/doubaowork/holoaeon

# 1. selftest
python -m holoaeon.selftest
# 期望：25/25 PASS

# 2. VERSION 冻结确认
grep '^VERSION' holoaeon/spec.py
# 期望：VERSION = "0.9.1"

# 3. DOC_VERSION 升级确认
grep '^DOC_VERSION' holoaeon/spec.py
# 期望：DOC_VERSION = "0.9.11"

# 4. diff0 不漂移
python -c "from holoaeon.selftest import *; print(checksum())"
# 期望：2fc892cf9af6e755

# 5. EXTRA_PACK_ORDER
python -c "from holoaeon.packs import EXTRA_PACK_ORDER; print(len(EXTRA_PACK_ORDER))"
# 期望：12（不变）

# 6. L10 贝叶斯层
python -c "from holoaeon.guard import l10_bayesian; print('L10 OK')"
# 期望：L10 OK

# 7. topology_runtime
python -c "from holoaeon.topology_runtime import StateReducer, Checkpoint, CircuitBreaker, DissipationMonitor; print('Runtime OK')"
# 期望：Runtime OK

# 8. 治理技能
python -c "from holoaeon.packs.topology_resonance_pack import TopologyResonancePack; p=TopologyResonancePack(); print(f'skills={len(p.skills)}')"
# 期望：skills=16（原14+新2）
```

### 7.7 回执格式

```json
{
  "batch": "V11-CITY-STATE-FUSION",
  "status": "DONE",
  "steps_completed": ["V11-A", "V11-B", "V11-C", "V11-D", "V11-E"],
  "selftest": "25/25 PASS",
  "diff0": "2fc892cf9af6e755",
  "VERSION": "0.9.1",
  "DOC_VERSION": "0.9.11",
  "EXTRA_PACK_ORDER": 12,
  "guard_layers": "L1-L8(builtin) + L9(path_gate) + L10(bayesian)",
  "new_files": ["holoaeon/topology_runtime.py"],
  "modified_files": [
    "holoaeon/packs/topology_resonance_pack.py",
    "holoaeon/guard.py",
    "holoaeon/spec.py"
  ],
  "new_skills": ["city_state_governance", "dissipation_emergence_monitor"],
  "graph_functions": ["graph_mandala_expand", "graph_mobius_flip", "graph_klein_convergence"],
  "seal": "潮起开门，潮落闭嘴"
}
```

---

## 附录：升级纪律

1. **小步慢走**：V11-A → 验证 → V11-B → 验证 → V11-C → 验证 → V11-D → 验证 → V11-E
2. **每步验证**：selftest 25/25 PASS + diff0 不漂
3. **不碰红线**：BUILTIN_LAYERS / VERSION / layers=8 / PACK_ORDER / graph.py / scheduler.py / hypervector.py / kernel.py submit
4. **封口密语**：潮起开门，潮落闭嘴

---

**投喂包结束。豆包收到后按第七章执行，每步完成跑 selftest，最终产出回执 JSON。**

**潮起开门，潮落闭嘴。**
