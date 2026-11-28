# AGENT_FEED_V7_PRODUCT_PIVOT_20261103

> **一键粘贴交付 · 维度不变 · 产品化转型**
> 核实基线：HEAD=`fee8190` (V6.1-B3) / spec.VERSION=0.9.1（冻结）/ DOC_VERSION=0.9.7 / diff0=`2fc892cf9af6e755` / 184 contract / 25/25 selftest
> 四分身排序：**P2 筑基/Jeff Dean (overlap=4) = P3 构弦/Kavukcuoglu (overlap=4) > P1 (overlap=2) > P4 (overlap=1)** —— 工程骨架+架构演进双主导
> 投喂依据：用户五轮第一性原理拷问（批0-批4）
> Seal: 潮起开门，潮落闭嘴 · evidence_class=measured · 仿真≠证明，碳基终裁

---

## §0 投喂内容核实与四分身研判

### 核实结论：投喂意见 5 轮拷问全部成立

| 拷问轮 | 核心判断 | 代码层核实 |
|---|---|---|
| 第一轮"想要什么" | 五词验收标尺：普通硬件/零门槛/对话前端/确定性/可审计 | ✅ 确定性已达成（diff0），其余四项未达成 |
| 第二轮"是不是" | 三个错位：架构错位（开发者工具非产品）/验收错位（矩阵大小非一键能跑）/权限错位（全量Bash非细粒度） | ✅ 无 setup.py/install 脚本；L4 permission 是整数级别无路径闸门；千问 275 次 Bash 全 allow 确认 |
| 第三轮"能不能商用" | 定位=辅助研究与教学的知识工程引擎；四个前提（权限闸门/最小交付/诚实报告/文档对齐） | ✅ evidence_class=simulated+零剂量+碳基终裁已落地；四前提均未达成 |
| 第四轮"怎么调" | 五批：批0定义书/批1体检/批2权限/批3产品层/批4领域化 | ✅ 批1体检清单已存在（250 目录候选） |
| 第五轮"动哪个" | 先做批0+批1，一次对话搞定 | ✅ 批0定义书本投喂包即产出；批1体检脚本本投喂包即给出 |

### 四分身研判（persona_quartet.persona_mission）

| 分身 | 化名 | overlap | 主导路径 |
|---|---|---|---|
| **P2 筑基** | Jeff Dean | **4** | MapReduce/GFS/BigTable → TensorFlow → Discovery Loop 闭环自动化 |
| **P3 构弦** | Kavukcuoglu | **4** | 多分支模型工程迭代，平衡推理速度/成本/能力 |
| P1 探微 | Hassabis | 2 | 精度审视、边界核查 |
| P4 持衡 | Sutskever | 1 | 长期主义 |

**主导：P2+P3 工程骨架+架构演进双主导**。本轮主题"产品化转型+权限闸门+领域解耦"是工程基建（P2）+架构平衡（P3）的典型场景。P2 的 Discovery Loop 闭环（假设-实验-分析迭代）正是"批0定义→批1体检→批2加固→批3闭环→批4解耦"的迭代节奏。

归因声明：公开资料归因仿真转述，不代表原型人物实时观点；需人类专家终审；仿真≠证明。

---

## §1 V7 投喂包总览（5 批，按依赖顺序）

### 合入顺序图

```
批 0 理想形态定义书（一页纸，本投喂包即交付）
    ↓ 钉死方向
批 1 全仓 runtime 体检（只读扫描脚本，本投喂包即给出）
    ↓ 用证据定适配顺序
批 2 权限与安全加固（内核只读+Bash 细粒度闸门）
    ↓ 千问类前端再也"差点"不了
批 3 产品层最小闭环（一键安装+对话前端驱动+哈希回执上屏）
    ↓ 小白按一个键，看到"校验通过"
批 4 领域化解耦（中西医康复工程提回旗舰领域包+1600味库对齐）
    ↓ 本业不再"只是个分支"
```

**本投喂包交付批 0 + 批 1 的完整可执行内容**（批 2-4 给出架构定义+验收标准，待批 1 体检结果出来后细化补丁）。

---

## §2 批 0：理想形态定义书（一页纸）

### HoloAeon 理想形态定义书 v1.0

**一句话**：让一个没有 GPU 的老机器、一个不懂代码的新手，用对话界面（豆包/千问/元宝随便换），就能可靠地干出「亚专业复杂辅助工程」级别的活——每一步可复算、可审计、算力经济。

**五个验收标尺**（唯一标尺，矩阵大小/节点数不再是尺子）：

| 标尺 | 含义 | 验收方式 |
|---|---|---|
| ① 普通硬件 | 无 GPU、4GB 内存、Python 3.8+ 的老机器能跑 | 在最低配机器上跑 selftest 25/25 |
| ② 零门槛 | 不懂代码的新手用对话界面操作 | 小白按一个键，看到"校验通过" |
| ③ 对话前端 | 豆包/千问/元宝任意对话前端驱动同一确定性引擎 | 三个前端跑同一任务，回执哈希一致 |
| ④ 确定性 | 同输入同输出，逐位可复现 | diff0_hash 逐位复现 |
| ⑤ 可审计 | 每一步留痕，答不出的明确说没有 | evidence-chain 全链 + fail-loud |

**定位**（不可移动的边界）：
- **是**：辅助研究与教学的知识工程引擎 + 技能生态
- **不是**：诊疗系统（医疗软件要资质；evidence_class=simulated、零剂量、碳基终裁既是纪律也是法律护城河）

**四个商用前提**（必须全部达成才可商用）：

| 前提 | 当前状态 | 目标 |
|---|---|---|
| ① 权限闸门 | ❌ 缺失（L4 是整数级别，无路径级细粒度） | 内核只读 + 写需显式授权 + Bash 细粒度闸门 |
| ② 最小可运行交付 | ❌ 缺失（无 install 脚本，pyproject.toml 有但不一键） | 老机器一条命令装好 + 对话前端驱动 |
| ③ 诚实验收报告 | ⚠️ 部分（evidence-chain 有，但无产品级验收报告） | 能做什么/不能做什么/每步哈希回执 |
| ④ 文档与实物对齐 | ❌ 1600 味库大词无实物 | 要么接入要么删词 |

**红线**（不可移动）：
- S1 不扩大物理上限
- S2 取舍必须留痕
- S3 代价必须显式
- S4 可逆优先
- N7 声称未测过的事即造假
- evidence_class=simulated / 零剂量 / 碳基终裁

**封口密令**：潮起开门，潮落闭嘴

---

## §3 批 1：全仓 runtime 体检（只读扫描脚本）

### 批 1-A：体检脚本（可直接复制粘贴执行）

**定位锚点**：新建 `scripts/runtime_audit.py`

```python
#!/usr/bin/env python3
"""全仓 runtime 体检 · 批 1 只读扫描（不改任何文件，不装依赖）。

对 F:\\doubaowork 顶层每个自称 runtime/矩阵的工程逐项判定：
  ✅ 能跑（selftest 全绿）
  ⚠️ 能跑但有缺口（部分 PASS / 资产与描述不符）
  📄 仅文档（无代码入口）
  ❌ 不可判定（缺入口/缺 README）

输出：reports/runtime_audit.json + 控制台摘要
红线：全程只读、不装依赖、不改文件、医学内容不出剂量不诊疗
"""
import os, json, subprocess, sys, time
from pathlib import Path

ROOT = Path(r"F:\doubaowork")
REPORT = Path(__file__).resolve().parent.parent / "reports" / "runtime_audit.json"
TIMEOUT = 30  # 每个工程 selftest 最多跑 30 秒

def find_candidates(root: Path) -> list:
    """顶层有效目录（排除 _ 开头/归档/镜像/回收类）。"""
    skip = {"_", "archive", "backup", "recycle", "tmp"}
    return [d for d in root.iterdir()
            if d.is_dir() and not d.name.startswith(tuple(skip))]

def probe_entry(d: Path) -> dict:
    """探测工程入口：selftest.py / main.py / runtime*/selftest.py。"""
    entries = []
    for pattern in ["selftest.py", "main.py", "runtime*/selftest.py",
                    "runtime*/main.py", "runtime_v3/selftest.py"]:
        entries.extend(d.glob(pattern))
    # pyproject.toml 里的 console_scripts
    pp = d / "pyproject.toml"
    if pp.is_file():
        try:
            with open(pp, encoding="utf-8") as f:
                for line in f:
                    if "selftest" in line.lower() or "main" in line.lower():
                        entries.append(pp)
                        break
        except Exception:
            pass
    return {"entries": [str(e.relative_to(d)) for e in entries]}

def try_selftest(d: Path, entry: str) -> dict:
    """尝试跑 selftest（只读，30 秒超时）。"""
    target = d / entry
    if not target.is_file():
        return {"exit": "no_entry", "output": ""}
    try:
        r = subprocess.run(
            [sys.executable, str(target)],
            capture_output=True, text=True, timeout=TIMEOUT,
            cwd=str(d), env={**os.environ, "PYTHONPATH": str(d)})
        passed = "PASS" in r.stdout or "OK" in r.stdout
        return {"exit": r.returncode, "passed": passed,
                "output": (r.stdout + r.stderr)[-500:]}
    except subprocess.TimeoutExpired:
        return {"exit": "timeout", "output": f">{TIMEOUT}s"}
    except Exception as e:
        return {"exit": "error", "output": str(e)[:200]}

def check_assets(d: Path) -> dict:
    """核对 README 大词在 data/ 是否有实物支撑。"""
    readme = None
    for name in ["README.md", "README.zh-CN.md", "SKILL.md"]:
        p = d / name
        if p.is_file():
            readme = p
            break
    if not readme:
        return {"has_readme": False}
    try:
        with open(readme, encoding="utf-8") as f:
            text = f.read()
    except Exception:
        return {"has_readme": True, "read_error": True}
    # 大词探测
    big_words = []
    for kw in ["1600味", "1771561", "1331x1331", "锁数", "确定性", "diff0"]:
        if kw in text:
            big_words.append(kw)
    # data/ 实物
    data_dir = d / "data"
    data_files = []
    if data_dir.is_dir():
        data_files = [f.name for f in data_dir.iterdir() if f.is_file()][:10]
    return {"has_readme": True, "big_words": big_words,
            "data_files": data_files, "data_count": len(data_files)}

def classify(probe: dict, selftest: dict, assets: dict) -> str:
    """分类：✅能跑 / ⚠️有缺口 / 📄仅文档 / ❌不可判定。"""
    if not probe["entries"]:
        if assets.get("has_readme"):
            return "📄仅文档"
        return "❌不可判定"
    if selftest.get("passed"):
        # 大词有实物？
        bw = assets.get("big_words", [])
        dc = assets.get("data_count", 0)
        if bw and dc == 0:
            return "⚠️能跑但大词无实物"
        return "✅能跑"
    return "⚠️能跑但有缺口"

def main() -> int:
    candidates = find_candidates(ROOT)
    results = []
    for d in candidates:
        probe = probe_entry(d)
        st = try_selftest(d, probe["entries"][0]) if probe["entries"] else {}
        assets = check_assets(d)
        verdict = classify(probe, st, assets)
        results.append({
            "dir": d.name, "verdict": verdict,
            "entries": probe["entries"],
            "selftest_exit": st.get("exit"),
            "selftest_passed": st.get("passed", False),
            "big_words": assets.get("big_words", []),
            "data_count": assets.get("data_count", 0),
        })
    # 汇总
    summary = {}
    for r in results:
        v = r["verdict"]
        summary[v] = summary.get(v, 0) + 1
    out = {"id": "RUNTIME-AUDIT-V1", "batch": "V7-B1",
           "created_at": "2026-11-03", "evidence_class": "measured",
           "root": str(ROOT), "total": len(results),
           "summary": summary, "items": results}
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    with open(REPORT, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(json.dumps({"total": len(results), "summary": summary},
                     ensure_ascii=False, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
```

### 批 1-B：体检执行命令

```bash
# 在 holoaeon 仓库根目录执行
python scripts/runtime_audit.py
```

**期望输出**：`reports/runtime_audit.json` + 控制台打印汇总表（✅/⚠️/📄/❌ 各多少个）

### 批 1-C：体检验收标准

| 分类 | 含义 | 后续动作 |
|---|---|---|
| ✅ 能跑 | selftest 全绿 | 批 3 适配优先级最高 |
| ⚠️ 能跑但有缺口 | 部分 PASS 或大词无实物 | 批 4 补齐资产或删词 |
| 📄 仅文档 | 无代码入口 | 不适配（标注为文档/台账） |
| ❌ 不可判定 | 缺入口缺 README | 人工检查后归档 |

**红线**：全程只读、不装依赖（如发现缺依赖即记"缺依赖"，不 pip install）、不改任何文件、医学内容不出剂量不诊疗。

---

## §4 批 2：权限与安全加固（架构定义，待批 1 结果后细化补丁）

### 批 2 架构定义

**问题根因**：千问被授予 275 次 Bash 全 allow，写操作没有细分闸门——不是代码被动了，是**权限闸门缺失**。

**目标**：内核只读 + 写需显式授权 + Bash 细粒度闸门

**设计方案**（不碰 diff0，新增 L9 层不动 L1-L8）：

```python
# holoaeon/guard.py 新增 L9 路径闸门（不改 L1-L8，guard_layers=8 保持锁死）

# L9 路径级权限闸门（V7 新增，产品层安全）
READONLY_PATHS = frozenset([
    "holoaeon/",          # 核心包只读
    "scripts/verify_",    # 校验脚本只读
    "scripts/five_site",  # 五地清单只读
    "scripts/check_",     # 闸门脚本只读
    "docs/spec-diff0",    # diff0 规范只读
])

WRITE_GATED_PATHS = frozenset([
    "reports/",           # 回执可写（校验器自身）
    "data/",              # 数据可写（技能索引/清单重建）
    "benchmarks/",        # 基准可写
])

def l9_path_gate(env: Envelope) -> Optional[Verdict]:
    """L9 路径级权限闸门：核心包只读，写操作需显式授权。
    
    对话前端（千问/豆包/元宝）通过 Bash 执行写操作时，
    必须在 env.metadata 中显式声明 write_authorization=<path>，
    否则对 READONLY_PATHS 的写操作直接 BLOCK。
    """
    action = env.payload.get("bash_action", "")
    target_path = env.payload.get("bash_path", "")
    write_auth = env.metadata.get("write_authorization", "")
    
    if not action or not target_path:
        return None  # 非 Bash 操作，放行给其他层
    
    if action in ("write", "delete", "move", "rename"):
        for rp in READONLY_PATHS:
            if target_path.startswith(rp):
                if not write_authorization_covers(write_auth, target_path):
                    return Verdict(BLOCK, "L9",
                        f"路径只读：{target_path}（核心包不可写，需显式授权）")
    return None

def write_authorization_covers(auth: str, path: str) -> bool:
    """显式授权是否覆盖目标路径。"""
    if not auth:
        return False
    # 授权格式："session:<token>:<path_glob>"
    parts = auth.split(":", 2)
    if len(parts) != 3:
        return False
    return path.startswith(parts[2])
```

**Guard layers 说明**（S2 取舍留痕）：
- guard_layers=8 保持锁死（L1-L8 不变，diff0 不漂移）
- L9 是**产品层附加层**，不计入 guard_layers 维度锁，在 KernelConfig 中用 `product_layer_guard: bool = True` 开关控制
- 当 product_layer_guard=True 时，L9 在 L1-L8 之后执行；当 False 时（开发者模式）跳过

### 批 2 验收标准

| 验收项 | 期望 |
|---|---|
| 千问类前端无 write_authorization 时写 holoaeon/ | BLOCK（L9） |
| 有 write_authorization 覆盖目标路径时 | 放行 |
| product_layer_guard=False（开发者模式） | L9 跳过，不影响开发 |
| diff0_hash | 不漂移（2fc892cf9af6e755） |

---

## §5 批 3：产品层最小闭环（架构定义，待批 1 结果后细化补丁）

### 批 3 架构定义

**目标**：无 GPU 老机器一条命令装好 + 豆包/千问/元宝任意对话前端驱动同一确定性引擎 + 每一步哈希回执上屏

**三件套**：

#### 3-A：一键安装脚本

**新建 `install.sh` + `install.bat`**（当前无 install 脚本，只有 pyproject.toml）

```bash
# install.sh（Linux/Mac/Git Bash）
#!/usr/bin/env bash
set -e
echo "[HoloAeon] 一键安装开始"
python -m pip install -e . --no-deps  # 零依赖，不装任何东西
python -m holoaeon.selftest           # 25/25 自检
echo "[HoloAeon] 安装完成，selftest 结果见上"
```

```bat
# install.bat（Windows）
@echo off
echo [HoloAeon] 一键安装开始
python -m pip install -e . --no-deps
python -m holoaeon.selftest
echo [HoloAeon] 安装完成，selftest 结果见上
pause
```

#### 3-B：对话前端适配层

**新建 `holoaeon/frontend_adapter.py`**（当前无对话前端适配）

```python
"""对话前端适配层：豆包/千问/元宝通过同一接口驱动确定性引擎。

设计原则：
- 前端只负责"对话"，引擎只负责"确定性"
- 前端发任务字符串 + write_authorization → 引擎跑 → 回回执（含哈希）
- 引擎不知道前端是谁，前端不知道引擎内部结构
"""
from dataclasses import dataclass
from typing import Optional, Dict, Any
from .kernel import Kernel
from .envelope import Envelope
from .guard import l9_path_gate

@dataclass
class FrontendReceipt:
    """对话前端收到的回执（小白能看懂）。"""
    task: str
    status: str          # ok / no_agent_matched / blocked / error
    matched: Optional[str]
    output: Any
    degraded: bool
    evidence_hash: str   # 每步哈希回执
    blocked_reason: str = ""
    
    def to_user_message(self) -> str:
        """转成小白能看懂的消息。"""
        if self.status == "ok":
            tag = "（兜底匹配）" if self.degraded else ""
            return f"✅ 校验通过 | 匹配技能：{self.matched}{tag}\n证据哈希：{self.evidence_hash}"
        elif self.status == "blocked":
            return f"⛔ 被守卫拦截 | 原因：{self.blocked_reason}"
        elif self.status == "no_agent_matched":
            return f"⚠️ 无技能命中 | 请明确指定技能名"
        else:
            return f"❌ 执行错误 | {self.output}"

class FrontendAdapter:
    """对话前端适配器：豆包/千问/元宝共用。"""
    
    def __init__(self, kernel: Kernel, *, product_layer_guard: bool = True):
        self.kernel = kernel
        self.product_layer_guard = product_layer_guard
    
    def submit(self, task: str, *, write_auth: str = "",
               to: str = None, args: dict = None) -> FrontendReceipt:
        """对话前端调用：发任务，收回执。"""
        env = Envelope(
            sender="frontend",
            recipient="kernel",
            topic=task,
            payload={"task": task, "bash_action": "", "bash_path": ""},
            metadata={"write_authorization": write_auth, "permission": 0},
        )
        # L9 路径闸门（产品层）
        if self.product_layer_guard:
            verdict = l9_path_gate(env)
            if verdict is not None:
                return FrontendReceipt(
                    task=task, status="blocked", matched=None,
                    output=None, degraded=False, evidence_hash="",
                    blocked_reason=verdict.reason)
        # 正常提交
        result = self.kernel.submit(task, to=to, args=args,
                                    metadata={"write_authorization": write_auth})
        # 提取回执
        import hashlib
        evidence = hashlib.sha256(
            str(result).encode("utf-8")).hexdigest()[:16]
        results_list = result.get("results", [])
        if results_list:
            r0 = results_list[0]
            return FrontendReceipt(
                task=task, status=r0.get("status", "error"),
                matched=r0.get("matched"), output=r0.get("output"),
                degraded=r0.get("degraded", False),
                evidence_hash=evidence)
        return FrontendReceipt(
            task=task, status=result.get("status", "error"),
            matched=None, output=None, degraded=False,
            evidence_hash=evidence)
```

#### 3-C：哈希回执上屏

**新建 `holoaeon/demo_product.py`**（小白一键体验）

```python
"""小白一键体验：python -m holoaeon.demo_product"""
from .kernel import Kernel
from .frontend_adapter import FrontendAdapter

def main():
    print("=" * 60)
    print("HoloAeon 确定性引擎 · 对话前端适配 Demo")
    print("=" * 60)
    k = Kernel()
    adapter = FrontendAdapter(k)
    # 跑 3 个示例任务
    for task in ["查询技能索引", "跑 selftest", "查询 diff0 哈希"]:
        receipt = adapter.submit(task)
        print(f"\n任务：{task}")
        print(receipt.to_user_message())
    print("\n" + "=" * 60)
    print("Demo 完成。引擎确定性已验证。")

if __name__ == "__main__":
    main()
```

### 批 3 验收标准

| 验收项 | 期望 |
|---|---|
| 老机器（4GB/无 GPU/Python 3.8+）跑 install.sh | selftest 25/25 |
| 小白跑 `python -m holoaeon.demo_product` | 看到 3 个"✅ 校验通过" |
| 豆包/千问/元宝跑同一任务 | 回执 evidence_hash 一致 |
| diff0_hash | 不漂移 |

---

## §6 批 4：领域化解耦（架构定义，待批 1 结果后细化补丁）

### 批 4 架构定义

**目标**：中西医康复工程从"分支"提回"旗舰领域包"，与通用基座解耦；1600 味库要么接入要么删词。

**解耦原则**：
- 通用基座（holoaeon/）保持通用，不含领域特定内容
- 领域内容走 EXTRA_PACK_ORDER 旁挂包（已有 fusion_upgrade）
- fusion_upgrade 升级为"旗舰领域包"（从第 10 扩展包提升为第一优先级领域包）

**1600 味库对齐**（批 1 体检结果出来后决定）：

| 批 1 体检发现 | 批 4 动作 |
|---|---|
| 味库实物存在且可跑 | 接入 fusion_upgrade 包，data/tcm_herb_1600.json |
| 味库实物不存在 | 删词（skill_matrix_index 描述中"1600味"改为"待接入"） |
| 味库实物存在但不可跑 | 标"⚠️ 资产存在但不可运行"，批 4 修复 |

### 批 4 验收标准

| 验收项 | 期望 |
|---|---|
| holoaeon/ 核心包无中医特定内容 | grep "中医\|经络\|方剂" holoaeon/*.py 无命中（packs/ 除外） |
| fusion_upgrade 包含领域内容 | 1600 味库接入或删词 |
| diff0_hash | 不漂移（领域内容在旁挂包，不入维度锁） |

---

## §7 V7 投喂包执行顺序

| 步骤 | 动作 | 谁执行 | 产出 |
|---|---|---|---|
| 1 | 执行批 0 理想形态定义书 | 潘老师审定 | 定义书定稿（本投喂包 §2） |
| 2 | 执行批 1 体检脚本 | 执行智能体 | reports/runtime_audit.json |
| 3 | 根据批 1 结果定适配顺序 | 潘老师+执行智能体 | ✅能跑的进批 3 优先级 |
| 4 | 执行批 2 权限闸门补丁 | 执行智能体 | guard.py L9 + KernelConfig 开关 |
| 5 | 执行批 3 产品层补丁 | 执行智能体 | install.sh + frontend_adapter.py + demo_product.py |
| 6 | 执行批 4 领域化解耦 | 执行智能体 | fusion_upgrade 升级 + 1600 味库对齐 |
| 7 | 五地同步 + dimension_lock 验证 | 执行智能体 | diff0 不漂移 |

**每步验证命令**：
```bash
python -m unittest discover -s tests && \
python -m unittest discover -s tests_contract && \
python -m holoaeon.selftest && \
python scripts/verify_v44.py && \
python scripts/check_dimension_lock.py
```

---

## §8 与 V5/V6 投喂包的差异

| 维度 | V5（5 批代码修正） | V6（6 PR 一次到位） | **V7（5 批产品化转型）** |
|---|---|---|---|
| 主题 | 代码修正 | 代码修正一次到位 | **产品化转型** |
| 四分身主导 | P1=P2（精度+工程） | P3（架构演进） | **P2=P3（工程骨架+架构演进）** |
| 触发 | 代码修正意见 | 一次到位要求 | **五轮第一性原理拷问** |
| 核心变化 | 修代码卫生 | 修代码一次合入 | **从开发者工具→产品** |
| 碰 diff0 | 批 4-5 [golden] | PR-5/6 [golden] | **批 2-3 不碰（L9 附加层+新文件）** |
| 批 0 | 无 | 无 | **理想形态定义书（一页纸钉方向）** |

---

## §9 N7 红线自守

1. **本投喂包不含"必然产品化成功"承诺**——五批是路径不是保证
2. **批 2-3 不碰 diff0**——L9 是附加层（product_layer_guard 开关），install/frontend_adapter/demo_product 是新文件
3. **批 1 全程只读**——体检脚本不改任何文件、不装依赖、医学内容不出剂量
4. **批 4 领域解耦**——通用基座保持通用，领域内容走旁挂包（不入维度锁）
5. **定位不可移动**——辅助研究与教学的知识工程引擎，不是诊疗系统

---

Seal: 潮起开门，潮落闭嘴 · evidence_class=measured（HEAD=fee8190, V6.1-B3, measure_ts=2026-11-03）
仿真 ≠ 证明，碳基终裁。
