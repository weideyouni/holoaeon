# HoloAeon 基线状态报告 — 2026-11-03 11:12

## 一、版本标识

| 标识 | 值 | 状态 |
|------|-----|------|
| VERSION | 0.9.1 | **冻结**（参与diff0，不可改） |
| DOC_VERSION | 0.9.10 | 未提交（HEAD为0.9.9，V9改为0.9.10） |
| MATRIX_ID | HOLOAEON-MATRIX-0.9.1 | 冻结 |
| RUNTIME_ID | HOLOAEON-RUNTIME-0.9.1 | 冻结 |
| diff0 黄金值 | 2fc892cf9af6e755 | **不漂移**（selftest 25/25 PASS） |

## 二、Git 状态

| 项目 | 值 |
|------|-----|
| HEAD commit | `2c9a394` |
| HEAD 标签 | V6.1-B5 摘要清单重建 |
| 分支 | main（推测） |

### 未提交改动（working tree）

| 文件 | 状态 | 来源 | 内容 |
|------|------|------|------|
| `holoaeon/packs/topology_resonance_pack.py` | **新增(untracked)** | V9总监直接执行 | 拓扑共振包（8技能/3角色/1工作流） |
| `holoaeon/packs/__init__.py` | **修改** | V9总监直接执行 | +TopologyResonancePack注册, EXTRA_PACK_ORDER 11→12 |
| `holoaeon/spec.py` | **修改** | V9总监直接执行 | DOC_VERSION 0.9.9→0.9.10 |
| `benchmarks/README.md` | 修改 | 不明（可能豆包） | 轻微改动 |
| `benchmarks/results-0.9.1.json` | 修改 | 不明（可能豆包） | 轻微改动 |

### 未跟踪文件（untracked）

- AGENT_FEED_V5~V10 共6个投喂包文件
- COMMERCIAL_FEASIBILITY_REPORT / COMMERCIAL_LANDING_SOP / STANDARD_BASED_EVALUATION
- reports/ 下2个daily_gate JSON + 1个daily_baseline MD

## 三、维度锁

| 维度 | 值 | 锁定状态 | 说明 |
|------|-----|----------|------|
| PACK_ORDER | 9 | **锁死** | 9领域包（writing~gaoyi） |
| agents (PACK_ORDER) | 25 | **锁死** | G15断言 25 |
| builtin_skills | 47 | **锁死** | G15断言 47 |
| domain_packs | 9 | **锁死** | PACK_ORDER长度 |
| guard_layers | 8 | **锁死** | BUILTIN_LAYERS长度 |
| EXTRA_PACK_ORDER | 12 | 可增 | V9新增topology_resonance（第12） |
| agents (全量) | 39 | 派生 | PACK_ORDER(25) + EXTRA_PACK(14) |
| CAPABILITIES | 12 (C1-C12) | 锁死 | 内核能力横切正交 |

## 四、Guard 守卫链

| 层 | 函数名 | 状态 | 挂载方式 |
|----|--------|------|----------|
| L1 | l1_structure | **锁死** | BUILTIN_LAYERS |
| L2 | l2_size | **锁死** | BUILTIN_LAYERS |
| L3 | l3_danger | **锁死** | BUILTIN_LAYERS |
| L4 | l4_permission | **锁死** | BUILTIN_LAYERS |
| L5 | l5_unauthorized_garbled | **锁死** | BUILTIN_LAYERS |
| L6 | l6_metadata | **锁死** | BUILTIN_LAYERS |
| L7 | l7_audit | **锁死** | BUILTIN_LAYERS |
| L8 | l8_consistency | **锁死** | BUILTIN_LAYERS |
| L9 | l9_path_gate | ✅ 已挂载 | extra_layers条件挂载（product_layer_guard=True） |
| L10 | — | ❌ 未实现 | V10批B目标（bayesian_guard） |

**BUILTIN_LAYERS长度 = 8**（L1-L8，不改一个字符）

## 五、扩展包清单（EXTRA_PACK_ORDER = 12）

| # | key | 名称 | 技能 | 角色 | 工作流 | 状态 |
|---|-----|------|------|------|--------|------|
| 1 | sovereignty | 认知主权 | 17 | 0 | 5 | ✅ committed |
| 2 | subdistill | SD-Distill | 15 | 0 | 7 | ✅ committed |
| 3 | omnilife | 全域生活 | 18 | 0 | 6 | ✅ committed |
| 4 | omnicore | 全息纪元 | 20 | 0 | 6 | ✅ committed |
| 5 | metab | 代谢层 | 26 | 0 | 8 | ✅ committed |
| 6 | nephron | 肾单位P0 | 24 | 0 | 7 | ✅ committed |
| 7 | uplift | 补齐短板 | 24 | 0 | 7 | ✅ committed |
| 8 | persona_quartet | 四人分身 | 4 | 5 | 1 | ✅ committed |
| 9 | skill_matrix | 技能矩阵 | — | — | — | ✅ committed |
| 10 | fusion_upgrade | 冷热插拔 | 8 | 2 | 1 | ✅ committed |
| 11 | tcm_rehab | 中西医康复旗舰 | 4 | 2 | 1 | ✅ committed (V8批4) |
| 12 | topology_resonance | 拓扑共振 | 8 | 3 | 1 | ⚠️ **未提交** (V9) |

## 六、Selftest 状态

```
== HoloAeon 自检（G1-G25）==
G1  spec        ✅ config=True, design_grid=1771561
G2  envelope    ✅ roundtrip + reply
G3  bus pubsub  ✅ delivered=1
G4  bus address ✅ reply=acked
G5  skill       ✅ match=[('summarize', 0.46)]
G6  memory      ✅ stats={'total': 1, 'working': 0, 'longterm': 1, 'archive': 0}
G7  agent       ✅ ok
G8  scheduler   ✅ ticks=2
G9  guard       ✅ bad=block, good=allow
G10 kernel      ✅ all_ok=True
G11 graph       ✅ path=[0, 2], dist=1.7
G12 cluster     ✅ ok=3, faults=0
G13 hypervector ✅ bind=-0.11025, recover=0.69219
G14 model_adapter ✅ cheap=m1, large=m2
G15 packs       ✅ agents=25, skills=47
G16 optimization ✅ 7/7 优化算法收敛
G17 gaoyi       ✅ 4/4 高译编译/执行/UNKNOWN/往返
G18 sovereignty ✅ 6/6
G19 subdistill  ✅ 17/17
G20 omnilife    ✅ 21/21
G21 omnicore    ✅ 25/25
G22 metab       ✅ 52/52
G23 nephron     ✅ 62/62
G24 uplift      ✅ 46/46
G25 persona_quartet ✅ 8/8
==> 25/25 ALL PASS
```

## 七、文件清单

### 核心模块（holoaeon/*.py = 26个）

| 文件 | 职责 | 行数级 |
|------|------|--------|
| spec.py | 规格与配置 | ~240行 |
| envelope.py | 统一信封 | ~100行 |
| bus.py | 消息总线 | ~200行 |
| agent.py | 智能体原语 | ~270行 |
| skill.py | 技能契约 | ~230行 |
| memory.py | 记忆存储 | ~180行 |
| scheduler.py | 全息心跳 | ~170行 |
| guard.py | 守卫/皮肤 | ~240行 |
| kernel.py | 内核/细胞骨架 | ~190行 |
| graph.py | 自适应协作图/赫布场 | ~280行 |
| cluster.py | Actor邮箱集群 | ~220行 |
| hypervector.py | 超维表示(VSA/HDC) | ~350行 |
| model_adapter.py | 模型适配 | ~230行 |
| redline.py | 红线扫描(AST) | ~240行 |
| selftest.py | 自检G1-G25 | ~1300行 |
| semvec.py | 语义向量 | ~350行 |
| interrupt.py | 中断/恢复 | ~250行 |
| cache.py | 缓存 | ~100行 |
| event_channel.py | 事件通道 | ~85行 |
| replay_branch.py | 重放分支 | ~105行 |
| runnable.py | 可运行接口 | ~310行 |
| skill_loader.py | 技能加载器 | ~150行 |
| skill_schema.py | 技能schema | ~155行 |
| demo_product.py | 产品演示入口 | ~100行 |
| frontend_adapter.py | 前端适配器 | ~130行 |
| __init__.py | 包入口 | ~40行 |

### 领域包（holoaeon/packs/*.py = 23个）

- base.py（基类）+ 9领域包 + 12扩展包 + __init__.py

### 融合升级子包（holoaeon/fusion_upgrade/*.py = 18个）

### 产品层文件（V8批3，已committed）

- install.sh / install.bat — 一键安装脚本
- pyproject.toml — 含[project.scripts]（holoaeon-demo / holoaeon-serve）

## 八、已落地里程碑

| 里程碑 | 执行方 | HEAD commit | 内容 |
|--------|--------|-------------|------|
| V5.1-B1 | 豆包 | 53fcc1a | 随附清单二次对齐 |
| V5.2-B1 | 豆包 | d9a2637 | 门禁自指修复+L3归一化+兜底开关 |
| V6.0-B1 | 豆包 | f3f4bfb | 句柄清零+资源红线+路由第三态+1229→58族登记 |
| V6.1-B2 | 豆包 | 4127c2b~c59b075 | 清单不动点+纪律固化+README校正 |
| V6.1-B3 | 豆包 | fee8190 | 同步卫生+附录A+五地文件集 |
| V6.1-B4 | 豆包 | 5e2b6d8~49c8b8f | 产品化转型：批0理想形态+批1全仓runtime体检 |
| V6.1-B5 | 豆包 | 2fc1faf~2c9a394 | **批2-4融合升级**：L9路径闸门+产品层三件套+TCM旗舰包+领域化解耦 |
| **V9** | **总监直接执行** | **未提交** | 拓扑共振包（8技能/3角色/1工作流） |
| **V10** | **未执行** | — | 投喂包已生成，待豆包执行 |

## 九、待执行项

| 项目 | 状态 | 说明 |
|------|------|------|
| V9改动提交git | ⚠️ 待定 | topology_resonance_pack.py + __init__.py + spec.py 未commit |
| V10批A Graph集成 | ❌ 未执行 | 投喂包已生成，豆包待执行 |
| V10批B Guard L10 | ❌ 未执行 | 投喂包已生成，豆包待执行 |
| V10批C Runtime增强 | ❌ 未执行 | 投喂包已生成，豆包待执行 |
| benchmarks改动 | ⚠️ 待定 | README.md + results-0.9.1.json 轻微改动，来源不明 |
| 未跟踪文档 | ⚠️ 待定 | 6个AGENT_FEED + 3个报告文件未加入git |

## 十、基线结论

**当前基线**：HEAD = `2c9a394` (V6.1-B5)

**工作树实际状态**：V6.1-B5 + V9（未提交）

**核心维度**：
- 25 agents / 47 skills / 9 domain packs（G15锁死）
- 12 extra packs（含V9 topology_resonance，未提交）
- 8 guard layers + L9（已挂载）
- selftest 25/25 PASS
- diff0 = 2fc892cf9af6e755（不漂移）

**需要决策的问题**：
1. V9改动是否提交git？（topology_resonance_pack.py + __init__.py + spec.py）
2. V10是否继续执行？（投喂包已生成）
3. benchmarks改动是否保留？
4. 未跟踪文档是否加入git？

---

*报告生成时间：2026-11-03 11:12*
*生成者：WorkBuddy 技术执行总监*
