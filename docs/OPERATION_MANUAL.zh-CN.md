# HoloAeon 操作手册（能干什么 · 怎么用 · 边界红线）

> 版本基准：`VERSION 0.9.1`（`holoaeon/spec.py`）｜ `DOC_VERSION 0.9.103`｜ `MATRIX_ID HOLOAEON-MATRIX-0.9.1`
> 许可证：Apache-2.0 ｜ Python ≥ 3.8（本机实测 3.13.16）｜ 核心包第三方依赖：**0**
> 源码根目录：`F:\doubaowork\holoaeon` ｜ 所有命令默认在该目录下、PowerShell、UTF-8 执行
> 密令：潮起开门，潮落闭嘴 ｜ 桃花庵出品

本手册只写仓内**已存在的模块、命令与已实测口径**；未实测的能力按 `pending / untested` 标注，不把仿真结果写成真实证据。

---

## 一、一句话定位

HoloAeon 是一套**零依赖、确定性、离线优先**的多智能体认知内核（Python 库载体）。它自身**不是大模型**：负责智能体调度、技能绑定、语义路由、协作图学习、安全闸门、记忆归档与台账审计；大模型由 `ModelAdapter` / `bridges` 在外部接入，也可以完全不接模型、以本地事实包独立运行。

三条底层性质：

| 性质 | 工程落点 | 含义 |
|---|---|---|
| 零第三方依赖 | `pyproject.toml` `dependencies = []`；核心包 `holoaeon/` 纯标准库 | 无 GPU、无编译器、无数据库服务即可运行 |
| 确定性可复现 | 随机性由 `hashlib.sha256` 派生种子；同输入必同输出 | 结论可复算、可审计、可对比 |
| 离线优先 | 核心包不发网络请求、不读凭证、不写遥测 | 内网/断网环境可全程自主运行；网络被推到包外 `bridges/` |

---

## 二、能用这个项目干什么（能力清单）

### 2.1 多智能体编排（内核 Kernel）

统一入口 `holoaeon.kernel.Kernel`，公开方法（源码 `holoaeon/kernel.py`）：

| 方法 | 作用 |
|---|---|
| `register_agent(agent, connect_bus=True)` | 注册智能体并接入总线 |
| `get_agent(agent_id)` | 按 ID 取智能体 |
| `choose_agent(task)` | 按任务自动选择最匹配的智能体 |
| `resolve_external(task, k=3)` | 外部技能/槽位解析 |
| `submit(task, ...)` | 提交任务：构造信封 → 守卫检查 → 智能体处理 → 记忆写入 → 返回聚合结果 |
| `collab(task, order)` | 按指定顺序多智能体协作 |
| `tick()` | 调度器心跳推进一拍 |
| `snapshot()` | 导出当前状态快照 |
| `health()` | 返回内核健康状态 |

### 2.2 领域能力包（Packs）

领域包是自包含的能力集合：**若干技能 + 若干角色 + 一条端到端工作流**。全部安装后锁数口径为 **25 个智能体、47 个技能、9 条工作流**（自检 G15 复核）。

九大基础领域包（`PACK_REGISTRY`，`holoaeon/packs/__init__.py`）：

| 包 key | 领域 | 工作流 |
|---|---|---|
| `writing` | 文字创作：字数、可读性、提纲、标题、结构检查 | 提纲 → 起草 → 编辑 |
| `literature` | 文献梳理：关键词、摘要、引用规范化、去重、筛选 | 检索 → 阅读 → 评审 |
| `research` | 科研：假设检验、变量拆分、实验设计、样本量、复现检查 | 设计 → 执行 → 分析 |
| `data` | 数据处理：CSV 画像、缺失报告、基础统计、列归一化、离群检测 | 清洗 → 分析 → 报告 |
| `growth` | 个人成长：SMART 目标、习惯计划、任务拆解、周复盘、精力映射 | 目标 → 习惯 → 复盘 |
| `business` | 企业运营：商业模式画布、OKR、SWOT、KPI、会议议程、风险登记 | 战略 → 运营 → 风控 |
| `quant` | 量化分析：收益、波动、夏普、回撤、均线、回测 | 收益 → 研究 → 风险 |
| `optimization` | 优化求解：黄金分割、梯度下降、牛顿、共轭梯度、单纯形、惩罚、遗传算法 | 优化流水线（**只跑内置安全 benchmark，绝不计算任意表达式**） |
| `gaoyi` | 高译：自然语言 → HASM 编译 → 虚拟机执行 → 回执；识别不到如实报 `UNKNOWN`，不猜测 | 编译 → 执行 → 回执 |

其余横切扩展包（认知主权、代谢层、肾单位账本、数字分身、技能矩阵、冷热插拔协议、康复中医包、拓扑共振、向量海、去幻觉、超级智能体、概念解剖、工程技能、群体智能、方剂速查等）以旁挂文件方式挂载，不改基础包锁数。

### 2.3 总线、信封与语义路由

- `holoaeon/bus.py`：线程安全（`RLock`）发布订阅总线，支持主题订阅、直接寻址、路由规则。
- `holoaeon/envelope.py`：任务文本与权限元数据打包为信封，所有消息与回执带 `mode` 字段（默认 `simulated`）。
- `holoaeon/router_layer.py` / `bus_channel.py` / `event_channel.py` / `event_filter.py`：路由与事件通道。

### 2.4 自适应协作图（赫布学习）

`holoaeon/graph.py` `AdaptiveGraph`：六边形拓扑、共激活强化（`hebbian_step`）、瓶颈识别、根因定位。集群 `holoaeon/cluster.py` 把智能体作为带邮箱的 Actor，在屏障后并发执行，结果可重复。

### 2.5 安全守卫（Guard，语义级边界）

`holoaeon/guard.py`，所有进出信封经 L1–L8 串联检查；每个检查返回 `Verdict`：`allow`（放行）/ `advise`（放行但记审计）/ `block`（拦截）。任一 `block` 即拦截该信封。

| 层 | 职责 | 失败动作 |
|---|---|---|
| L1 | 结构完整：sender / topic / recipient 非空 | block |
| L2 | 体积限制：payload 可序列化且不超限 | block |
| L3 | 危险模式：注入 / 危险调用 / 密钥读取 | block |
| L4 | 权限匹配：所需权限 ≤ 主体权限 | block |
| L5 | 越权 / 失真：身份冒用、消息失真 | block |
| L6 | 元数据：必要字段与 mode 合法 | block |
| L7 | 审计：记录出入站 | advise |
| L8 | 一致性：trace 与消息体一致 | advise |

### 2.6 模型适配层（ModelAdapter，只决策不联网）

`holoaeon/model_adapter.py`：

- **后端登记**：`ModelBackend(name, provider, family, context_window, input_cost, output_cost, latency_ms, modalities, ...)`；provider 分 `local / private / cloud`。
- **八种路由策略**：`cheapest`、`largest_context`、`fastest`、`capability_match`、`round_robin`、`load_balance`、`modality_match`、`fallback`。
- **十种消息格式**：`openai_chat`、`anthropic`、`gemini`、`llama`、`completion`、`embedding`、`function_call`、`vision`、`tool_use`、`batch`。
- **八项用量指标**：prompt/completion/total tokens、延迟、输入/输出/总成本、请求次数；`record_usage` 记账、`usage_report` 汇总。
- **边界**：适配层本身不发起网络请求，只做后端注册、路由决策、格式转换与用量核算；真实调用由外部后端实现完成。

### 2.7 本地向量检索（离线事实包）

`holoaeon/deploy_gate.py` `VectorStore`：嵌入为字符 3-gram → sha256 派生向量（逐位可复现，非神经嵌入）；检索为混合通道 `0.6×trigram 余弦 + 0.4×bigram Dice`。基线：字面查询 Top-1/Top-5 = 100%（毫秒级）；同义改写 Top-5 ≈ 33.3%——跨词汇语义召回需共现语料（semvec 路线）或包外神经旁挂。

### 2.8 台账、回执与质量闸门

| 模块 / 脚本 | 作用 |
|---|---|
| `holoaeon/claims_gate.py` | 口径闸：声明与回读一致性、基线锁数、监管钉、自摘要哈希、批次顺序、CI 步骤名等 13 面校验 |
| `holoaeon/audit/` | 审计回执、字段、诚实性、变异、判定策略、跨度树、复核 |
| `holoaeon/redline.py` / `scripts/redline_scan.py` | 红线扫描：禁用调用、越界路径；AST 区分词表定义与实际调用，不误报 |
| `holoaeon/tautology_scan.py` | 同义反复 / 写死数字扫描 |
| `scripts/check_sums.py` | SHA256SUMS 清单复算闸（LF 归一化文本哈希、二进制原字节口径） |
| `holoaeon/fusion_upgrade/` | 卡槽注册、插件运行时、契约、快照、冷热插拔、语义族、双仓同步等升级机制 |

### 2.9 可选宿主桥（`bridges/`，包外、允许网络）

核心包承诺零网络；真实模型调用放在包外 `bridges/`，删除即回滚核心包。三后端：

| 后端 | 默认地址 | 需要 key | 说明 |
|---|---|---|---|
| `ollama` | `http://127.0.0.1:11434` | 否 | 探活 `/api/tags` 列本机模型 |
| `openai_compat` | `http://127.0.0.1:8080` | 本地可空 | llamafile / LM Studio / vLLM 兼容 |
| `echo` | `echo://local` | 否 | 离线自检后端，不发请求、不写审计，回执 `mode="echo"` |

远程门禁 fail-closed：本机回环放行；非本机需环境变量 `HOLOAEON_ALLOW_REMOTE=1` + `allow_remote=True` + 白名单三者齐备才放行，缺一即拒。审计追加到 `bridges/.live_audit.jsonl`（已 gitignore），只记序号、后端、模型、提示/响应哈希前 16 位、延迟、token；**禁记**提示明文、响应明文、密钥、Authorization 头、messages 数组。

---

## 三、不能干什么（边界红线，不得为回绿放宽）

1. **核心包不发网络请求、不读凭证、不写遥测**；密钥只从环境变量读、只在内存进请求头，不写文件、日志、账本。
2. **医疗红线**：不出剂量（zero_dose）、不承诺疗效（c0_not_efficacy）、不替代急救（emergency_120）、不做诊断（no_diagnosis）；决策权归执业医师，保持教学 / 科研 / 管理工具定位。
3. **优化包只跑内置安全 benchmark 题**，不接收任意表达式求值。
4. **回执必须自带 `mode`**：`live`（真实调用）/ `echo`（离线自检）/ `simulated`（框架内离线路由）；无 mode 的回执不得对外表述；失败分支也如实标 `ok=False` 并附 note，不重试、不伪造。
5. **未实测项标 `pending / untested`**，不把未测路径折叠成"已可用"的结论。
6. **出站白名单为空集**（结构性零出站，不可配置）；内网数据不出内网，需要上报走人工导出 + 审批。
7. **不内置模型价目表**：目录成本字段为占位 0.0；本地延迟 50ms、云端 800ms 仅排序经验值，非实测。
8. 重建台账只重算哈希 / 计数登记，**不改红线口径、不放宽 Guard、不改核心包算法**。

---

## 四、环境准备与安装

### 4.1 要求

- Python ≥ 3.8（本机实测 3.13.16）；无 GPU、无编译器、无第三方运行时要求。
- Windows PowerShell；路径含中文时注意脚本按 `core.quotepath=false` 处理。

### 4.2 两种安装方式

```powershell
cd F:\doubaowork\holoaeon

# 方式 A：源码可编辑安装（零依赖，秒装）
pip install -e .

# 方式 B：纯拷贝——把 holoaeon/、bridges/、scripts/ 三目录拷入项目，sys.path 指向仓库根即可
```

### 4.3 安装自检

```powershell
python scripts\install_check.py     # 期望 7/7 项通过 / 安装就绪
python -m holoaeon.selftest        # G1–G25 自检组，期望全 PASS
```

---

## 五、目录结构导览

```
F:\doubaowork\holoaeon
├── holoaeon/                 核心包（零网络、零第三方、确定性；红线扫描盯着这里）
│   ├── kernel.py             统一内核门面 / 编排
│   ├── agent.py             智能体
│   ├── skill.py             技能注册表
│   ├── bus.py / envelope.py 总线 + 信封
│   ├── graph.py              自适应协作图（赫布学习）
│   ├── guard.py              安全守卫 L1–L8
│   ├── memory.py             三层记忆
│   ├── scheduler.py          调度器心跳
│   ├── model_adapter.py      模型适配（路由 / 格式 / 用量，不联网）
│   ├── cluster.py            Actor 集群
│   ├── packs/                领域能力包注册表与各包实现
│   ├── audit/                回执、审计、诚实性、复核
│   ├── fusion_upgrade/        卡槽、插件运行时、契约、快照、双仓同步
│   ├── skill_matrix/          技能矩阵索引 / 运行时 / 自检
│   └── spec.py               版本号、矩阵 ID、运行时 ID（唯一权威版本源）
├── bridges/                  可选宿主桥（有网络、允许非确定、留痕；不在红线扫描目标内）
│   ├── live_client.py / transport.py / backends.py
│   ├── local_model_probe.py  本地模型探测
│   ├── site_gateway.py       现场网关 + 网络二极管
│   └── quickstart.py         桥命令行入口
├── scripts/                  运维 / 门禁 / 构建 / 复核脚本
├── tests/                    测试套（unittest discover）
├── tests_contract/           契约测试
├── benchmarks/               内置 benchmark 与基线复算
├── examples/                 五个最小可运行示例
├── data/                     注册簿、清单、基线数据（台账口径来源）
├── reports/                  回执、批次检查 JSON、基线报告
├── docs/                     架构、部署、模型接入、卡槽、各域指南
├── PROJECT_ENTRY.json        入口索引（不提交、不进 SHA256SUMS）
└── SHA256SUMS                文件哈希清单（由重建器生成，勿手工改条目）
```

---

## 六、快速上手（五个示例）

示例位于 `examples/`，均可直接运行；`sys.path` 已在示例内插入仓库根。

| 示例 | 演示内容 | 命令 |
|---|---|---|
| `01_basic_matrix.py` | 注册确定性技能 → 创建 agent → 提交任务（自动选 agent）→ 健康检查 | `python examples\01_basic_matrix.py` |
| `02_semantic_routing.py` | 总线主题订阅、直接寻址、路由规则 | `python examples\02_semantic_routing.py` |
| `03_hebbian_collaboration.py` | 协作图拓扑、共激活强化、瓶颈与根因 | `python examples\03_hebbian_collaboration.py` |
| `04_domain_pipeline.py` | 安装领域包并运行跨领域流水线 | `python examples\04_domain_pipeline.py` |
| `05_live_model.py` | 宿主模型桥最小用法；无桥 / 无 Ollama 自动 skip 退出 0 | `python examples\05_live_model.py` |

### 6.1 最小内核用法（对应示例 01）

```python
from holoaeon.agent import Agent
from holoaeon.kernel import Kernel

k = Kernel()

# 1) 注册确定性技能
k.skills.register_fn(
    "outline", lambda task: "outline:" + task,
    description="make an outline for a task", tags=["plan"])
k.skills.register_fn(
    "summarize", lambda task: "summary:" + task,
    description="summarize the given text", tags=["summary"])

# 2) 创建 agent 并加入内核
k.register_agent(Agent("planner", "planner", k.skills,
                      skill_names=["outline", "summarize"]))

# 3) 提交任务（自动选择 agent）
rep = k.submit("please make an outline for the article")
print("结果：", rep["results"][0]["output"])
print("健康：", k.health())
```

### 6.2 安装领域包

```python
from holoaeon.kernel import Kernel
from holoaeon.packs import get_pack, all_packs

k = Kernel()
get_pack("data").install(k)        # 安装单个包
for p in all_packs():              # 安装全部基础包
    p.install(k)
```

### 6.3 守卫检查（对应 docs/guard.md）

```python
from holoaeon.guard import Guard

g = Guard()
verdict = g.check_text("os.system('rm -rf')")
print(verdict.action)   # block
print(verdict.layer)    # L3
```

### 6.4 模型适配路由（对应 docs/model-adapter.md）

```python
from holoaeon.model_adapter import ModelAdapter, ModelBackend

ma = ModelAdapter()
ma.register_backend(ModelBackend("local", "local", input_cost=0.0))
ma.register_backend(ModelBackend("cloud", "cloud",
                                 context_window=100000, input_cost=0.02))
print(ma.route("x", strategy="cheapest"))        # local
print(ma.route("x", strategy="largest_context")) # cloud
```

### 6.5 命令行入口（`scripts/launch_local.py`）

```powershell
python scripts\launch_local.py selftest   # 自检
python scripts\launch_local.py demo        # 内部 + 外部融合全链路演示
python scripts\launch_local.py run <task> # 提交一条任务
python scripts\launch_local.py hotplug <pack>  # 旁挂一个包
```

`pyproject.toml` 另登记了若干控制台脚本（安装后可用）：`holoaeon-demo`、`holoaeon-os`、`holoaeon-quartet`、`holoaeon-mcp`、`holoaeon-explore`、`holoaeon-lathe`、`holoaeon-dehallucinate`、`holoaeon-router`、`holoaeon-watchdog`、`holoaeon-anatomy`、`holoaeon-eng`、`holoaeon-swarm-intel`、`holoaeon-bridge`。

---

## 七、门禁命令（验收口径，以 `PROJECT_ENTRY.json` `gate_cmds` 为准）

在仓库根目录依次执行：

```powershell
# 1) 自检组（G1–G25，含 packs 锁数复核）
python -m holoaeon.selftest

# 2) 核心闸（矩阵算子、机制、领域闸门）
python scripts\v3_gate.py

# 3) 全量单元测试
python -m unittest discover -s tests

# 4) 哈希清单复算（只阻断、不自动重建）
python scripts\check_sums.py

# 5) 口径闸 13 面校验
python -m holoaeon.claims_gate verify
```

### 7.1 常用补充脚本

| 命令 | 用途 |
|---|---|
| `python scripts\install_check.py` | 安装就绪 7 项检查 |
| `python scripts\bench_vector_baseline.py` | 向量检索基线命中率 / 延迟复算 |
| `python scripts\redline_scan.py` | 红线调用与越界路径扫描 |
| `python scripts\verify_v44.py` | 19 家 provider / 5 协议形状配对校验（A1–A13） |
| `python scripts\five_site_dna.py` | 五地同步清单与漂移核对 |
| `python scripts\ci_preflight.py` | CI 预检与解释器对账 |
| `python scripts\build_b8_dual_sync.py` | 批次重建：重算 SHA256SUMS 与双仓同步票据（勿手改清单条目） |

### 7.2 台账漂移处置顺序

1. 先跑 `check_sums.py` / `claims_gate verify` 定位是哈希漂移、计数过期还是回读失配；
2. 台账类漂移走 `build_b8_dual_sync.py` 重建清单与票据；
3. 重建后重跑第 4、5 条门禁确认转绿；
4. 红线口径、Guard 规则、核心算法不在重建范围内。

---

## 八、接入真实模型（配置口径）

### 8.1 三件套

1. 总开关：`HOLOAEON_REAL_MODELS=1`（不开则全部 provider disabled，适配层只剩本地事实包）；
2. 某 provider 的地址与键：`HOLOAEON_<PROVIDER>_BASE_URL`（可选）+ `HOLOAEON_<PROVIDER>_API_KEY`（必填，本地运行时可空）；
3. 型号在调用时传入；目录内 `models` 仅代表性示例，不写死。

```powershell
$env:HOLOAEON_REAL_MODELS = "1"
$env:HOLOAEON_DEEPSEEK_BASE_URL = "https://api.deepseek.com/v1"
$env:HOLOAEON_DEEPSEEK_API_KEY  = "<你的 key>"
```

### 8.2 本地运行时（不出网、不花钱）

| 运行时 | 默认 BASE_URL | 启动 |
|---|---|---|
| Ollama | `http://localhost:11434/v1` | `ollama serve` |
| vLLM | `http://localhost:8000/v1` | `vllm serve <模型>` |
| llama.cpp server | `http://localhost:8080/v1` | `llama-server -m <gguf>` |
| LM Studio | `http://localhost:1234/v1` | 桌面端开启本地服务 |

### 8.3 桥命令（`bridges/quickstart.py`）

```powershell
python bridges\quickstart.py --check                 # 探本机 Ollama，列出模型
python bridges\quickstart.py --ask "用一句话解释递归" # 默认 ollama + 本机第一个模型
python bridges\quickstart.py --backend openai_compat --base-url http://127.0.0.1:8080
```

### 8.4 验证配对

```powershell
python scripts\verify_v44.py
python -c "import sys; sys.path.insert(0,'.'); from holoaeon.fusion_upgrade.model_gateway import build_gateway; g=build_gateway('.'); print(g.state()); print(g.plan('deepseek', prompt='ping'))"
```

### 8.5 回滚

```powershell
Remove-Item Env:\HOLOAEON_REAL_MODELS   # 关总开关，所有 provider 立刻回到 disabled
```

> 本仓只拼请求、不发请求；真实 HTTP 调用在你自己的运行环境用官方 SDK 或 curl 完成，不要在核心包内加网络代码。

---

## 九、扩展开发（卡槽流程）

新能力一律**旁挂**：加文件，不改锁数、不碰他人模块、不动已有协议形状。

### 9.1 自定义领域包

继承 `DomainPack`，定义 `key`、`skills`（SkillSpec 列表）、`roles`（RoleSpec 列表）、`workflows`（WorkflowSpec 列表），在 `packs/__init__.py` 注册；技能函数保持确定性、纯标准库。

### 9.2 五步认领法

1. **认领**：票据写 `slot_id` + 契约（改哪个文件、加什么判据、失败回滚点）；
2. **实现**：只加旁挂文件；不改锁数、不碰他人模块；
3. **自检**：`v3_gate` + `unittest tests` + `tests_contract` + `redline_scan` 全绿；
4. **签字**：实名 / 密令签字后才启用；未签字即未启用；
5. **出票**：批次票据 + 检查 JSON + 清单同步 + README 追加一段。

卡槽状态四档：`open`（可认领）/ `reserved`（预留）/ `occupied`（已占）/ `blocked`（等拍板）。

---

## 十、典型工作流示例

### 10.1 多智能体任务编排

`Kernel.submit` 路径：构造信封 → Guard 逐层检查 → Agent 按签名绑定技能并调用 → 三层记忆写入 → 返回 `all_ok`、逐目标结果与运行时 ID。需要指定协作顺序时用 `collab(task, order)`；逐拍推进用 `tick()`；状态导出用 `snapshot()`。

### 10.2 离线知识库检索

```python
from holoaeon.deploy_gate import VectorStore

vs = VectorStore(dim=256, store_path="mykb.jsonl")
vs.batch_add([
    ("k1", "高血压患者应定期测量血压", {}),
    ("k2", "糖尿病饮食指导", {}),
])
print(vs.search("血压", top_k=2))
vs.save()
print(vs.stats())
```

### 10.3 安全前置检查

任何外部输入先过 `Guard.check_text`；命中危险模式 / 越权 / 失真即 `block`，不进入技能调用。医学类问句在 Guard 层先拦，任何模型都拿不到剂量类请求。

### 10.4 批次验收与台账归档

改完代码 → 跑五条门禁 → 台账漂移走重建脚本 → 回执写入 `reports/` → 清单与票据按批次同步；每条对外结论都应能由一条回读命令复算出来。

---

## 十一、故障排查表

| 现象 | 定位 | 处置 |
|---|---|---|
| 核心模块 import FAIL | 缺文件 / 路径 | 确认 `holoaeon/` 完整；`sys.path` 指向仓库根 |
| install_check 零依赖 FAIL | detail 列出文件与 import 名 | 检查是否误装了带第三方依赖的分支 |
| 向量检索空 | store 未 load | `vs.load()` 或重新 `batch_add` |
| 模型探测全 down | 未装本地模型 | 装 Ollama 或放置 GGUF；确认服务已启动 |
| `05_live_model.py` 打印 skip | 无桥 / 无 Ollama | 属预期分支，退出码 0；先跑 `quickstart.py --check` |
| SHA256SUMS 漂移 | 改了包内文件未走批次流程 | 走 `build_b8_dual_sync.py` 重建，勿手改清单 |
| 测试套红 | 环境差异 / 台账漂移 | 对比失败用例名与批次说明；先区分运行时回归与基线计数过期 |
| 远程模型被拒 | 门禁 fail-closed | 核对 env 开关、`allow_remote` 标志、白名单三者是否齐备 |
| provider 401/403 | key 未注入当前进程 | `$env:` 只活当前会话；重新注入后重试 |
| provider 404 | BASE_URL 缺版本段 / Azure 缺 deployment | 对照协议形状逐字段核 |

---

## 十二、能力状态标签（对外承诺口径）

| 标签 | 含义 | 能否对外承诺 |
|---|---|---|
| 【基线锁止点】 | 已过全部闸门、有回执、五地同源、可复现 | 可承诺、可演示 |
| 【迭代中】 | 已可用，但接口 / 目录仍会演进 | 可演示，不承诺接口冻结 |
| 【在建】 | 代码与骨架已在，验收链未闭合 | 可披露范围，不承诺时点 |
| 【悬置】 | 等碳基决断或外部条件（伦理审批 / 法人主体 / 硬件） | 不承诺、不代办 |
| 【不采纳】 | 评估后放弃，留痕在案 | 不承诺，避免误解 |

---

## 十三、与外部宿主对接的现状（供耦合参考）

- **包内**：`ModelAdapter` 提供后端登记、路由与格式转换；`mcp_adapter.py`、`frontend_adapter.py`、`gap_bridge.py`、`gap_adapters.py` 提供对接适配面。
- **包外**：`bridges/` 承担真实模型调用、本地模型探测与现场网关；网络、线程、非确定性都归宿主侧，核心包保持零依赖与确定性。
- **本地调度中枢**：`F:\doubaowork\holoaeon_hub`（独立目录，不在本仓、不在五地同步链），以工单文件 + claim/report 信封方式连接 doubao / workbuddy / qwen / holoaeon 四节点；holoaeon 节点只读跑 `Guard.check_text` 与门禁回执，不改仓。
- 对接形态可分四层：技能包挂载（进程内）→ Python 侧车 Kernel + JSON 契约 → ModelAdapter 接外部模型 → 工作流编排与事件回流；具体形态由宿主侧选定后再落地，本手册不预设已接通。

---

### 附：本手册引用的仓内文件

`holoaeon/spec.py`、`holoaeon/kernel.py`、`holoaeon/guard.py`、`holoaeon/model_adapter.py`、`holoaeon/packs/__init__.py`、`holoaeon/deploy_gate.py`、`holoaeon/claims_gate.py`、`bridges/`、`scripts/`、`examples/`、`docs/architecture.md`、`docs/guard.md`、`docs/packs.md`、`docs/bridges.md`、`docs/model-adapter.md`、`docs/DEPLOY_GUIDE.zh-CN.md`、`docs/接入真实模型_配置指南.md`、`docs/扩展卡槽与协作开发指南.md`、`PROJECT_ENTRY.json`、`pyproject.toml`。

—— 手册完。安装有问题先跑 `python scripts\install_check.py`。潮起开门，潮落闭嘴。
