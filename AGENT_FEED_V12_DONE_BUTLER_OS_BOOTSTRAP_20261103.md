# AGENT_FEED_V12_BUTLER_OS_BOOTSTRAP — 管家操作系统引导模块

> **编号**：V12（接续 V11 城邦架构融合）
> **日期**：2026-11-03 22:40
> **总监**：WorkBuddy 技术执行总监（四人组）
> **执行**：豆包程序员突击队
> **终审**：潘老师（碳基终审）
> **封口密语**：潮起开门，潮落闭嘴

---

## 第一部分：论述

### 1.1 HoloAeon 的底层逻辑：大模型与人之间的"管家"

**用户洞察**：如果说豆包Work/WorkBuddy等AI对话窗口是"前端"，那么HoloAeon的底层逻辑是什么？

**答案**：HoloAeon 是**确定性管家引擎**——它不是大模型，而是大模型和人之间的"翻译+管家+守卫"。

```
用户（碳基）
    ↓ 自然语言
对话前端（WorkBuddy/豆包Work/千问/元宝）  ← UI 层
    ↓ JSON 请求
frontend_adapter（桥接层）              ← 翻译层
    ↓ Envelope 信封
HoloAeon Kernel（管家引擎）              ← 核心层
    ├─ Scheduler（调度：决定谁来做）
    ├─ Guard L1-L10（守卫：决定能不能做）
    ├─ Agent×25 + Skill×47（执行：具体怎么做）
    ├─ Memory（记忆：记住做过什么）
    ├─ AdaptiveGraph（协作图：谁和谁配合）
    └─ ModelAdapter（模型适配：需要时调外部模型）
    ↓ JSON 回执
frontend_adapter（桥接层）
    ↓ JSON 响应
对话前端（展示结果）
    ↓ 自然语言
用户（碳基）
```

**管家角色的工程实现**：
- **翻译**：frontend_adapter 把对话前端的自然语言/JSON 翻译成 Envelope 信封
- **管家**：Kernel 装配25个Agent+47个技能+12扩展包，自动选择合适的Agent执行任务
- **守卫**：Guard L1-L10 八层内置+L9路径闸门+L10贝叶斯，防止AI乱动源码/越权/幻觉
- **记忆**：Memory 记录每次执行的输入/输出/耗时/决策路径
- **确定性**：同输入→同输出（diff0逐位复现），这是其他框架没有的

### 1.2 当前已有的产品化组件

| 组件 | 文件 | 功能 | 状态 |
|------|------|------|------|
| 桥接适配器 | holoaeon/frontend_adapter.py | stdin JSON→Kernel→stdout JSON | ✅ 已有 |
| 安装脚本 | install.sh / install.bat | 校验+selftest+demo | ✅ 已有 |
| 本地启动器 | scripts/launch_local.py | status/demo/run/hotplug/selftest | ✅ 已有 |
| 产品Demo | holoaeon/demo_product.py | 一键体验 | ✅ 已有 |
| 命令注册 | pyproject.toml [project.scripts] | holoaeon-demo / holoaeon-bridge | ✅ 已有 |

### 1.3 缺失的关键组件

| 缺失 | 影响 | 解决方向 |
|------|------|----------|
| **EXE引导模块** | 用户无法双击启动，必须命令行操作 | 新建 holoaeon_os.py（OS式菜单引导） |
| **四人组集成** | quartet_toolkit是独立工具包，未集成到HoloAeon | 新建 quartet_director_pack.py（扩展包） |
| **技能一键加载引导** | 用户不知道加载了什么技能 | OS引导模块显示技能清单+状态 |
| **Windows快捷方式** | 没有.lnk/.exe可以双击 | PyInstaller打包或.py关联 |

### 1.4 这个方向有没有搞头？

**结论：非常有搞头。** 理由：

1. **市场空白**：当前所有AI框架（LangChain/AutoGPT/MetaGPT/AgentScope）都把"接大模型"当核心，输出必然带LLM随机性。HoloAeon是唯一把"同输入同输出"做成可逐位验证工程事实的——这在医疗/法律/合规等需要确定性的场景是刚需。

2. **前端复用**：不需要自己做对话UI，直接用WorkBuddy/豆包Work/千问/元宝当前端，HoloAeon当后端。省去前端开发成本。

3. **零依赖优势**：纯标准库，任何有Python的机器直接跑。医疗内网/气隙部署/老机器都能用。

4. **install时代用户**：潘老师说的"从install成长出来的一代人"——这批用户需要的是双击安装+菜单引导+一键启动，不是pip install+命令行。

5. **商业落地**：install.exe + 对话前端 + 确定性后端 = 可销售的软件产品形态。

---

## 第二部分：策划

### 2.1 架构设计：管家操作系统（Butler OS）

```
┌─────────────────────────────────────────────────┐
│              HoloAeon Butler OS                  │
│         (holoaeon_os.py — 引导模块)               │
├─────────────────────────────────────────────────┤
│  ┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐ │
│  │ 1.   │ │ 2.   │ │ 3.   │ │ 4.   │ │ 5.   │ │
│  │ 安装  │ │ 自检  │ │ 技能  │ │ 桥接  │ │ 四人  │ │
│  │ 引导  │ │ 装配  │ │ 清单  │ │ 服务  │ │ 组    │ │
│  └──────┘ └──────┘ └──────┘ └──────┘ └──────┘ │
├─────────────────────────────────────────────────┤
│  Kernel + Scheduler + Guard + Memory + Graph     │
│  25 Agents + 47 Skills + 12 ExtraPacks           │
│  + quartet_director_pack（四人组，第13扩展包）     │
├─────────────────────────────────────────────────┤
│  frontend_adapter（桥接层）                       │
│  stdin JSON ←→ stdout JSON                       │
├─────────────────────────────────────────────────┤
│  WorkBuddy / 豆包Work / 千问 / 元宝（对话前端）    │
└─────────────────────────────────────────────────┘
```

### 2.2 新增文件清单

| 文件 | 类型 | 功能 |
|------|------|------|
| holoaeon/butler_os.py | 新建 | OS式引导模块（菜单交互） |
| holoaeon/packs/quartet_director_pack.py | 新建 | 四人组扩展包（第13扩展包） |
| holoaeon/packs/__init__.py | 修改 | 注册第13扩展包 |
| holoaeon/spec.py | 修改 | DOC_VERSION 0.9.11→0.9.12 |
| holoaeon_os.bat | 新建 | Windows双击启动入口 |
| holoaeon_os.sh | 新建 | Linux/macOS启动入口 |

### 2.3 butler_os.py 设计

```python
# holoaeon/butler_os.py — 管家操作系统引导模块
#
# 启动后显示菜单：
# ╔════════════════════════════════════╗
# ║   HoloAeon Butler OS v0.9.12      ║
# ║   确定性管家引擎 · 零依赖          ║
# ╠════════════════════════════════════╣
# ║  [1] 安装引导（校验+装配）         ║
# ║  [2] 自检（25/25 PASS）            ║
# ║  [3] 技能清单（25Agent/47Skill）   ║
# ║  [4] 四人组加载（14技能+涌现链）   ║
# ║  [5] 启动桥接服务（对话前端模式）  ║
# ║  [6] 提交任务（直接输入）          ║
# ║  [7] 状态快照（健康检查）          ║
# ║  [0] 退出                          ║
# ╚════════════════════════════════════╝
#
# 纯标准库，零依赖，菜单式交互
```

### 2.4 quartet_director_pack.py 设计

```python
# holoaeon/packs/quartet_director_pack.py — 四人组执行顾问扩展包
#
# 第13扩展包（EXTRA_PACK_ORDER 12→13）
# 把 quartet_toolkit.py 的14技能封装成 HoloAeon 扩展包
#
# 14技能：
#   8基础：resonance_node/mandala_fanout/mobius_edge/klein_convergence/
#          kalman_state/bayesian_guard/hilbert_project/dissipation_measure
#   6四人组：dao_define_problem/fa_gradient_analysis/shu_constraint_handling/
#            qi_algorithm_selection/quartet_tensor/emergence_chain
#
# 5角色：P1探微/P2筑基/P3构弦/P4持衡/Orchestrator
# 2工作流：quartet_decision_flow/emergence_verification
#
# 纯标准库，不import quartet_toolkit（内联实现，零外部依赖）
```

### 2.5 diff0 保护策略

| 保护项 | 规则 |
|--------|------|
| BUILTIN_LAYERS | L1-L8 不改 |
| VERSION | "0.9.1" 冻结 |
| layers | =8 不改 |
| PACK_ORDER | 9 不动（25agents/47skills不变） |
| graph.py / scheduler.py / hypervector.py / kernel.py | 不碰 |
| EXTRA_PACK_ORDER | 12→13（下界检查 ≥7，不破坏） |
| DOC_VERSION | 0.9.11→0.9.12（不参与diff0） |

---

## 第三部分：给豆包的执行指令（一键复制粘贴）

### 3.0 前置确认

```bash
cd F:/doubaowork/holoaeon
git rev-parse HEAD                    # 确认当前HEAD
python -m holoaeon.selftest           # 确认 25/25 PASS
grep '^VERSION' holoaeon/spec.py      # 确认 = "0.9.1"
grep '^DOC_VERSION' holoaeon/spec.py  # 确认 = "0.9.11"
```

### 3.1 步骤A：新建 quartet_director_pack.py（四人组扩展包）

**文件**：`holoaeon/packs/quartet_director_pack.py`

**要求**：
- 纯标准库，零依赖（不import quartet_toolkit，内联实现14技能的核心逻辑）
- 继承 DomainPack 基类
- 14技能 / 5角色 / 2工作流
- key = "quartet_director"

**核心技能实现要点**（每个技能是一个函数）：

```python
class QuartetDirectorPack(DomainPack):
    key = "quartet_director"
    name = "四人组执行顾问包"
    
    # 14技能（从quartet_toolkit.py内联，不import外部）
    SKILLS = [
        # 8基础技能
        {"name": "resonance_node", "desc": "1331×1331共振检测"},
        {"name": "mandala_fanout", "desc": "曼陀罗一拖八扇出"},
        {"name": "mobius_edge", "desc": "莫比乌斯翻转回边"},
        {"name": "klein_convergence", "desc": "克莱因收敛+熔断"},
        {"name": "kalman_state", "desc": "卡尔曼滤波+快照"},
        {"name": "bayesian_guard", "desc": "贝叶斯守卫"},
        {"name": "hilbert_project", "desc": "希尔伯特投影"},
        {"name": "dissipation_measure", "desc": "耗散熵度量"},
        # 6四人组技能
        {"name": "dao_define_problem", "desc": "道步：定义问题"},
        {"name": "fa_gradient_analysis", "desc": "法步：梯度分析"},
        {"name": "shu_constraint_handling", "desc": "术步：约束处理"},
        {"name": "qi_algorithm_selection", "desc": "器步：算法选择"},
        {"name": "quartet_tensor", "desc": "四人组张量+涌现判断"},
        {"name": "emergence_chain", "desc": "涌现链闭环"},
    ]
    
    # 5角色
    ROLES = [
        {"name": "P1_探微", "lens": "愿景", "weight": 0.5},
        {"name": "P2_筑基", "lens": "工程", "weight": 0.5},
        {"name": "P3_构弦", "lens": "架构", "weight": 0.5},
        {"name": "P4_持衡", "lens": "平衡", "weight": 0.5},
        {"name": "Orchestrator", "lens": "协调", "weight": 0.3},
    ]
    
    # 2工作流
    WORKFLOWS = [
        {"name": "quartet_decision_flow", 
         "steps": "道→法→术→器→升维→共振→涌现"},
        {"name": "emergence_verification",
         "steps": "P2×P3≥0.7 + P1≥0.6 + P4≤0.4 + order>0.30"},
    ]
```

**涌现条件实现**（内联，不依赖quartet_toolkit）：
```python
def _check_emergence(self, p1, p2, p3, p4):
    """涌现条件：P2×P3≥0.7 + P1≥0.6 + P4≤0.4 + order>0.30"""
    scores = [p1, p2, p3, p4]
    mean = sum(scores) / len(scores)
    variance = sum((s - mean) ** 2 for s in scores) / len(scores)
    std = math.sqrt(variance)
    agreement = 1.0 - min(std / 0.5, 1.0)
    order = agreement
    emergence = (p2 * p3 >= 0.7) and (p1 >= 0.6) and (p4 <= 0.4) and (order > 0.30)
    return {"emergence": emergence, "order": order, 
            "conditions": {"P2×P3": p2*p3, "P1": p1, "P4": p4, "order": order}}
```

**约束**：
- 不import quartet_toolkit（内联实现，保持HoloAeon零外部依赖）
- 不碰 base.py / 其他已有pack文件
- 继承 DomainPack 基类，符合pack协议

### 3.2 步骤B：注册第13扩展包

**文件**：`holoaeon/packs/__init__.py`

**操作**：
```python
# 在 import 区追加：
from .quartet_director_pack import QuartetDirectorPack

# 在 EXTRA_PACK_REGISTRY 追加：
QuartetDirectorPack.key: QuartetDirectorPack,

# 在 EXTRA_PACK_ORDER 追加 "quartet_director"：
EXTRA_PACK_ORDER: List[str] = ["sovereignty", "subdistill", "omnilife", "omnicore",
                                "metab", "nephron", "uplift", "persona_quartet",
                                "skill_matrix", "fusion_upgrade", "tcm_rehab",
                                "topology_resonance", "quartet_director"]  # 12→13
```

**约束**：PACK_ORDER 不动（9不变），只追加 EXTRA_PACK_ORDER

### 3.3 步骤C：新建 butler_os.py（管家操作系统引导模块）

**文件**：`holoaeon/butler_os.py`

**要求**：
- 纯标准库，零依赖
- 菜单式交互（类似BIOS/OS启动）
- 7个菜单项 + 退出
- 自动检测Python环境
- 自动装配全部技能（9领域包+13扩展包）
- 显示技能清单和状态
- 支持直接提交任务和启动桥接服务

**菜单实现要点**：
```python
def main():
    """管家OS主入口"""
    print_banner()
    kernel = None  # 懒加载
    
    while True:
        print_menu()
        choice = input("请选择 [0-7]: ").strip()
        
        if choice == "1":
            # 安装引导：校验+装配
            kernel = do_install()
        elif choice == "2":
            # 自检
            do_selftest()
        elif choice == "3":
            # 技能清单
            show_skills(kernel)
        elif choice == "4":
            # 四人组加载
            load_quartet(kernel)
        elif choice == "5":
            # 启动桥接服务
            start_bridge()
        elif choice == "6":
            # 提交任务
            submit_task(kernel)
        elif choice == "7":
            # 状态快照
            show_status(kernel)
        elif choice == "0":
            print("潮起开门，潮落闭嘴。")
            break
```

**关键函数**：
- `do_install()`：调用frontend_adapter的build_kernel()装配全部包
- `do_selftest()`：调用 `python -m holoaeon.selftest` 或内联跑G1-G25
- `show_skills(kernel)`：打印25 agents + 47 skills + 13 extra packs
- `load_quartet(kernel)`：get_extra_pack("quartet_director")并展示14技能
- `start_bridge()`：进入stdin/stdout JSON桥接模式（调用frontend_adapter.main）
- `submit_task(kernel)`：输入任务文本，kernel.submit执行
- `show_status(kernel)`：打印run_status.txt格式的健康快照

### 3.4 步骤D：新建启动入口

**文件1**：`holoaeon_os.bat`（Windows双击启动）
```bat
@echo off
chcp 65001 >nul
echo ========================================
echo   HoloAeon Butler OS - Windows启动
echo ========================================
python -m holoaeon.butler_os
pause
```

**文件2**：`holoaeon_os.sh`（Linux/macOS启动）
```sh
#!/bin/env sh
echo "========================================"
echo "  HoloAeon Butler OS - Linux/macOS启动"
echo "========================================"
python3 -m holoaeon.butler_os
```

### 3.5 步骤E：注册命令 + 文档升级

**pyproject.toml** 追加：
```toml
[project.scripts]
holoaeon-demo = "holoaeon.demo_product:main"
holoaeon-bridge = "holoaeon.frontend_adapter:main"
holoaeon-os = "holoaeon.butler_os:main"          # 新增
holoaeon-quartet = "holoaeon.packs.quartet_director_pack:main"  # 新增（可选）
```

**spec.py** DOC_VERSION 0.9.11 → 0.9.12

### 3.6 验证清单

```bash
cd F:/doubaowork/holoaeon

# 1. selftest
python -m holoaeon.selftest
# 期望：25/25 PASS

# 2. VERSION 冻结
grep '^VERSION' holoaeon/spec.py
# 期望：VERSION = "0.9.1"

# 3. DOC_VERSION 升级
grep '^DOC_VERSION' holoaeon/spec.py
# 期望：DOC_VERSION = "0.9.12"

# 4. EXTRA_PACK_ORDER
python -c "from holoaeon.packs import EXTRA_PACK_ORDER; print(len(EXTRA_PACK_ORDER))"
# 期望：13

# 5. 四人组扩展包
python -c "from holoaeon.packs import get_extra_pack; p=get_extra_pack('quartet_director'); print(f'skills={len(p.SKILLS)} roles={len(p.ROLES)}')"
# 期望：skills=14 roles=5

# 6. Butler OS 引导模块
python -c "from holoaeon.butler_os import main; print('Butler OS OK')"
# 期望：Butler OS OK

# 7. 涌现链测试
python -c "
from holoaeon.packs import get_extra_pack
p = get_extra_pack('quartet_director')
result = p.check_emergence(0.85, 0.85, 0.85, 0.30)
print(f'emergence={result[\"emergence\"]} order={result[\"order\"]:.2f}')
"
# 期望：emergence=True order=0.52

# 8. Windows启动入口
ls holoaeon_os.bat
# 期望：存在
```

### 3.7 回执格式

```json
{
  "batch": "V12-BUTLER-OS-BOOTSTRAP",
  "status": "DONE",
  "steps_completed": ["A", "B", "C", "D", "E"],
  "selftest": "25/25 PASS",
  "VERSION": "0.9.1",
  "DOC_VERSION": "0.9.12",
  "EXTRA_PACK_ORDER": 13,
  "new_files": [
    "holoaeon/butler_os.py",
    "holoaeon/packs/quartet_director_pack.py",
    "holoaeon_os.bat",
    "holoaeon_os.sh"
  ],
  "modified_files": [
    "holoaeon/packs/__init__.py",
    "holoaeon/spec.py",
    "pyproject.toml"
  ],
  "quartet_skills": 14,
  "quartet_roles": 5,
  "butler_os_menu_items": 7,
  "emergence_test": "True, order=0.52",
  "seal": "潮起开门，潮落闭嘴"
}
```

---

## 附录：升级纪律

1. **小步慢走**：A→验证→B→验证→C→验证→D→验证→E
2. **每步验证**：selftest 25/25 PASS + diff0 不漂
3. **不碰红线**：BUILTIN_LAYERS / VERSION / layers=8 / PACK_ORDER / graph.py / scheduler.py / hypervector.py / kernel.py submit
4. **工程维度不变**：25agents / 47skills / 9packs（EXTRA_PACK_ORDER 12→13不影响G15断言）
5. **封口密语**：潮起开门，潮落闭嘴

---

**投喂包结束。豆包收到后按第三部分执行，每步完成跑 selftest，最终产出回执 JSON。**

**潮起开门，潮落闭嘴。**
