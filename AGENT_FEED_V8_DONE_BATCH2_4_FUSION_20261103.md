# AGENT_FEED_V8_BATCH2_4_FUSION_20261103

> **封口密语**：潮起开门，潮落闭嘴
>
> **diff0 黄金值**：`2fc892cf9af6e755`（永不漂移，贯穿全批次校验锚点）
>
> **tamper**：`f42c8229ee5acd73`
>
> **角色分工**：
> - **WorkBuddy（技术执行总监）**：策略定调 + 源码动态监控 + 全量验证，**不碰源码**
> - **豆包（程序员突击队）**：按本投喂包贯序执行，每批完成后出回执
> - **潘老师（碳基终审）**：最终裁决权

---

## 四人组定调

| 透镜 | 排名 | 本批角色 | 核心关切 |
|------|------|----------|----------|
| P2 筑基 / Jeff Dean | **① 主导** | 工程卓越 | BUILTIN_LAYERS 不动、diff0 不漂、新增代码纯标准库 |
| P3 构弦 / Kavukcuoglu | **② 协导** | 架构分离 | L9 是附加层不是第9层、TCM 是旗舰包不是分支、产品层与内核层解耦 |
| P1 探微 / Hassabis | ③ 顾问 | 长期愿景 | 产品层为商用铺路、权限粒度对标 NMPA 合规 |
| P4 持衡 / Sutskever | ④ 风险 | 平衡守底 | 不破坏既有行为、L9 默认 True 但可关、新增包不破坏 EXTRA_PACK_ORDER 既有断言 |

**四人组共识**：批2-批4 融合贯序执行，核心纪律三条——
1. **L1-L8 锁死**：BUILTIN_LAYERS 列表不动一个字符，L9 走 `extra_layers` 通道
2. **新文件优先**：产品层三件套全是新文件，TCM 旗舰包是新文件，不侵入既有源码
3. **diff0 贯穿校验**：每批结束跑 selftest，diff0 必须保持 `2fc892cf9af6e755`

---

## 贯序执行总览

```
批2 L9路径闸门 ──→ 批3 产品层三件套 ──→ 批4 领域化解耦
  (guard+spec)       (3新文件+toml)       (新包+删词+审计)
      ↓                    ↓                    ↓
   selftest            selftest            selftest
   diff0校验           diff0校验           diff0校验
```

| 批次 | 目标 | 改动文件 | 新增文件 | diff0风险 |
|------|------|----------|----------|-----------|
| 批2 | L9路径闸门 | guard.py, spec.py | 0 | 低（extra_layers通道，BUILTIN_LAYERS不动） |
| 批3 | 产品层三件套 | pyproject.toml | install.sh, install.bat, frontend_adapter.py, demo_product.py | 零（全新文件+toml加scripts段） |
| 批4 | 领域化解耦 | packs/__init__.py, data/skill_matrix_index.json, scripts/runtime_audit.py | packs/tcm_rehab_pack.py | 中低（EXTRA_PACK_ORDER从10→11，需验证selftest下界断言） |

---

## 批2：L9 路径闸门（Permission Path Gate）

### 2.0 问题根因

```
千问 275 次 Bash 全 allow 的根因：
  L4 权限是整数级（need vs have），permission=1 → 全部 Bash 命令放行
  没有路径级粒度：无法区分"读 /tmp/log.txt"与"写 /etc/passwd"
  没有写授权闸门：写操作不需要额外授权
```

### 2.1 设计原则

- **L9 是产品层附加层**，不计入 `guard_layers=8` 维度锁
- **走 `extra_layers` 通道**：Guard 类已有 `extra_layers: List[LayerFn]` 字段（guard.py:173）
- **Guard.__post_init__ 条件挂载**：根据 `GuardConfig.product_layer_guard` 开关决定是否挂载 L9
- **BUILTIN_LAYERS 不动**：L1-L8 列表（guard.py:157-166）不改一个字符
- **kernel.py 不动**：submit() 已调用 `self.guard.inspect(env)`（kernel.py:135），L9 作为 extra_layer 自动被调用

### 2.2 具体改动

#### 文件1：`holoaeon/spec.py` — GuardConfig 新增字段

**定位**：`GuardConfig` 类（spec.py:117-125）

**当前代码**：
```python
@dataclass
class GuardConfig:
    """守卫/策略边界（原"皮肤"）。"""
    layers: int = 8                      # L1-L8 串联守卫
    default_action: str = "block"        # allow | advise | block
    audit_enabled: bool = True
    # 输入校验：越权 / 失真双轨（对应早期 E14/E13，名称中性化）
    block_unauthorized: bool = True
    block_garbled: bool = True
```

**改为**（在 `block_garbled` 之后追加，不改动既有字段）：
```python
@dataclass
class GuardConfig:
    """守卫/策略边界（原"皮肤"）。"""
    layers: int = 8                      # L1-L8 串联守卫（锁死，不计 L9）
    default_action: str = "block"        # allow | advise | block
    audit_enabled: bool = True
    # 输入校验：越权 / 失真双轨（对应早期 E14/E13，名称中性化）
    block_unauthorized: bool = True
    block_garbled: bool = True
    # --- L9 产品层附加闸门（不计入 layers=8 维度锁） ---
    product_layer_guard: bool = True     # True=挂载 L9 路径闸门；False=开发者模式跳过
    write_authorization: bool = True     # True=写操作需显式授权；False=不额外拦写
    readonly_paths: tuple = ()           # 禁止写入的路径前缀（如 ("/etc", "/sys", "/proc")）
```

**注意**：`layers: int = 8` 不改。config 摘要中 `"guard_layers": cfg.guard.layers` 仍报 8。

#### 文件2：`holoaeon/guard.py` — 新增 L9 函数 + Guard.__post_init__ 条件挂载

**改动点A**：在 `l8_consistency` 函数（guard.py:151-154）之后、`BUILTIN_LAYERS`（guard.py:157）之前，插入 L9 函数：

```python
# --- L9 产品层路径闸门（附加层，不计入 BUILTIN_LAYERS） ---
# 写操作模式：检测任务/参数中的文件写入意图
WRITE_PATTERNS = (
    "open(", "'w'", '"w"', "'a'", '"a"', "w+", "a+",
    "shutil.copy", "shutil.move", "shutil.rmtree",
    "os.remove", "os.rename", "os.rmdir",
    "Path(", ".write_text", ".write_bytes",
    "mkdir", "makedirs", ".touch(",
)


def l9_product_path(env: Envelope) -> Optional[Verdict]:
    """L9 产品层路径闸门：写操作授权 + 只读路径保护。

    挂载条件：GuardConfig.product_layer_guard == True（经 extra_layers 通道）
    不计入 guard_layers=8 维度锁。
    """
    cfg = GuardConfig()  # 默认配置取默认值；Guard 挂载时由 __post_init__ 保证
    # 从 env.metadata 读取运行时配置（由 Guard 挂载时注入）
    plg_enabled = env.metadata.get("_product_layer_guard", True)
    if not plg_enabled:
        return None  # 开发者模式：跳过 L9

    write_auth = env.metadata.get("_write_authorization", True)
    readonly = env.metadata.get("_readonly_paths", ())

    # 提取任务文本与参数文本
    task_str = str(env.payload.get("task", ""))
    args_str = str(env.payload.get("args", ""))
    combined = task_str + " " + args_str

    # 归一化后检测写模式（复用 L3 的 NFKC 归一逻辑）
    import unicodedata
    normalized = unicodedata.normalize("NFKC", combined)
    # 剥离零宽字符
    for zwc in ("\u200b", "\u200c", "\u200d", "\ufeff", "\u00ad"):
        normalized = normalized.replace(zwc, "")
    # 拼接折叠（只留字母数字）
    compact = "".join(c for c in normalized if c.isalnum())

    # 检测写意图
    write_detected = False
    for pat in WRITE_PATTERNS:
        pat_compact = "".join(c for c in pat if c.isalnum())
        if pat in normalized or (len(pat_compact) >= 4 and pat_compact in compact):
            write_detected = True
            break

    if not write_detected:
        return None  # 非写操作：放行

    # 写操作检测到 → 检查只读路径
    if readonly:
        for rp in readonly:
            if rp in combined:
                return Verdict(BLOCK, "L9",
                    f"写操作命中只读路径：{rp}")

    # 写操作 → 检查显式授权
    if write_auth:
        authorized = env.metadata.get("write_authorized", False)
        if not authorized:
            return Verdict(BLOCK, "L9",
                "写操作未授权（需 metadata.write_authorized=True）")

    return None
```

**改动点B**：修改 `Guard.__post_init__`（guard.py:175-179）

**当前代码**：
```python
    def __post_init__(self) -> None:
        self.audit_log: List[dict] = []
        self.layers: List[Tuple[str, LayerFn]] = list(BUILTIN_LAYERS)
        for fn in self.extra_layers:
            self.layers.append((f"LX", fn))
```

**改为**：
```python
    def __post_init__(self) -> None:
        self.audit_log: List[dict] = []
        self.layers: List[Tuple[str, LayerFn]] = list(BUILTIN_LAYERS)
        for fn in self.extra_layers:
            self.layers.append((f"LX", fn))
        # L9 产品层附加闸门（条件挂载，不计入 BUILTIN_LAYERS）
        if self.config.product_layer_guard:
            self.layers.append(("L9", l9_product_path))
```

**改动点C**：修改 `Guard.inspect`（guard.py:181-189），在 L9 挂载时向 env.metadata 注入配置

**当前代码**（guard.py:181-189）：
```python
    def inspect(self, env: Envelope) -> Verdict:
        verdict = Verdict(ALLOW, "L0", "通过")
        for name, fn in self.layers:
            v = fn(env)
            if v is None:
                continue
            if v.action == BLOCK:
                verdict = v
                break
```

**改为**：
```python
    def inspect(self, env: Envelope) -> Verdict:
        verdict = Verdict(ALLOW, "L0", "通过")
        # 向 env 注入 L9 运行时配置（产品层附加，不影响 L1-L8）
        if self.config.product_layer_guard:
            env.metadata.setdefault("_product_layer_guard", True)
            env.metadata.setdefault("_write_authorization", self.config.write_authorization)
            env.metadata.setdefault("_readonly_paths", self.config.readonly_paths)
        for name, fn in self.layers:
            v = fn(env)
            if v is None:
                continue
            if v.action == BLOCK:
                verdict = v
                break
```

#### 不改动的文件（红线）

| 文件 | 不改原因 |
|------|----------|
| `guard.py` BUILTIN_LAYERS (line 157-166) | L1-L8 锁死，改即漂 diff0 |
| `guard.py` l1-l8 所有函数 | 既有守卫不动 |
| `kernel.py` submit() | 已调用 guard.inspect，L9 自动生效 |
| `spec.py` VERSION | "0.9.1" 冻结 |
| `spec.py` `layers: int = 8` | 维度锁不改 |

### 2.3 批2验证清单

```
□ git diff guard.py → 确认 BUILTIN_LAYERS 无变化
□ git diff guard.py → 确认 l1_structure~l8_consistency 无变化
□ git diff spec.py → 确认 VERSION="0.9.1" 无变化
□ git diff spec.py → 确认 layers: int = 8 无变化
□ python -m holoaeon.selftest → 全量 PASS
□ diff0 == 2fc892cf9af6e755 → 不漂移
□ 手测：submit(task="open('/tmp/test.txt', 'w')") → L9 BLOCK（未授权写）
□ 手测：submit(task="open('/tmp/test.txt', 'w')", metadata={"write_authorized": True}) → 通过 L9
□ 手测：GuardConfig(product_layer_guard=False) → L9 不挂载，写操作放行（开发者模式）
```

### 2.4 批2回执要求

```json
{
  "batch": "B2-L9-PATH-GATE",
  "seal": "潮起开门，潮落闭嘴",
  "changes": {
    "guard.py": ["+l9_product_path函数", "+WRITE_PATTERNS常量", "Guard.__post_init__条件挂载", "Guard.inspect注入配置"],
    "spec.py": ["GuardConfig+product_layer_guard/write_authorization/readonly_paths"]
  },
  "builtin_layers_unchanged": true,
  "diff0": "2fc892cf9af6e755",
  "selftest": "ALL_PASS",
  "l9_tests": {
    "unauthorized_write_blocked": true,
    "authorized_write_passed": true,
    "developer_mode_skip": true
  }
}
```

---

## 批3：产品层三件套（Product Layer Trio）

### 3.0 目标

新手小白在无 GPU 老机器上，安装后一键运行，通过大模型对话界面（豆包/WorkBuddy/千问/元宝）使用 holoaeon 干大型亚专业复杂辅助工程。

### 3.1 新增文件1：`holoaeon/frontend_adapter.py`

**职责**：大模型对话界面 ↔ holoaeon kernel 的桥接适配器

**设计**：
- stdin/stdout JSON 协议（零依赖，任何终端可用）
- 接收 `{"task": "...", "to": "...", "args": {...}}` → 调用 kernel.submit() → 返回 `{"status": "...", "results": [...]}`
- 自动安装全部 9 领域包 + 10 扩展包（含 L9 挂载后的 fusion_upgrade）
- 确定性：无网络、无 GPU、无第三方依赖

```python
# -*- coding: utf-8 -*-
"""
FrontendAdapter —— 大模型对话界面 ↔ holoaeon kernel 桥接
================================================================================
让豆包/WorkBuddy/千问/元宝等对话界面通过 stdin/stdout JSON 协议驱动 holoaeon。

用法：
  echo '{"task":"分析大黄牡丹汤"}' | python -m holoaeon.frontend_adapter
  echo '{"task":"热插拔演示","to":"fusion_engineer"}' | python -m holoaeon.frontend_adapter

纯标准库、零依赖、离线、确定性。
"""
from __future__ import annotations

import json
import sys
from typing import Any, Dict

from .kernel import Kernel
from .packs import PACK_ORDER, EXTRA_PACK_ORDER, get_pack, get_extra_pack


def build_kernel() -> Kernel:
    """构建全量内核：9 领域包 + 全部扩展包 + L9 产品层闸门。"""
    k = Kernel()
    for key in PACK_ORDER:
        get_pack(key).install(k)
    for key in EXTRA_PACK_ORDER:
        get_extra_pack(key).install(k)
    return k


def handle(request: Dict[str, Any]) -> Dict[str, Any]:
    """处理一条 JSON 请求，返回 JSON 回执。"""
    task = request.get("task", "")
    if not task:
        return {"status": "error", "error": "missing_task",
                "hint": '请提供 {"task": "你的任务描述"}'}

    to = request.get("to")
    args = request.get("args", {})
    metadata = request.get("metadata", {})

    k = build_kernel()
    result = k.submit(task, to=to, args=args, metadata=metadata)
    return result


def main() -> None:
    """stdin/stdout 循环：每行一个 JSON 请求，输出一个 JSON 回执。"""
    # 启动横幅
    banner = {"status": "ready", "version": "0.9.1",
              "packs": len(PACK_ORDER) + len(EXTRA_PACK_ORDER),
              "guard_layers": 8,
              "product_layer_guard": True}
    print(json.dumps(banner, ensure_ascii=False), flush=True)

    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except ValueError as exc:
            print(json.dumps({"status": "error", "error": "invalid_json",
                              "detail": str(exc)}, ensure_ascii=False), flush=True)
            continue
        resp = handle(req)
        print(json.dumps(resp, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
```

### 3.2 新增文件2：`holoaeon/demo_product.py`

**职责**：`holoaeon-demo` 命令行入口，新手一键体验

```python
# -*- coding: utf-8 -*-
"""
demo_product —— holoaeon 产品演示入口（新手一键体验）
================================================================================
安装后运行 `holoaeon-demo`，自动：
  1. 构建全量内核（9 领域包 + 10 扩展包 + L9 产品层闸门）
  2. 跑一段自检（确认核心能力就位）
  3. 提交一个示例任务（展示端到端可用）
  4. 打印结果与引导

纯标准库、零依赖、离线、确定性。无 GPU 要求。
"""
from __future__ import annotations

import json
import sys

from .kernel import Kernel
from .packs import PACK_ORDER, EXTRA_PACK_ORDER, get_pack, get_extra_pack
from .spec import VERSION, DOC_VERSION


def main() -> int:
    print("=" * 60)
    print(f"  HoloAeon v{VERSION} (doc {DOC_VERSION})")
    print(f"  零依赖 · 确定性 · 离线 · 多智能体认知内核")
    print("=" * 60)

    # 1. 构建内核
    print("\n[1/4] 构建内核...")
    k = Kernel()
    for key in PACK_ORDER:
        get_pack(key).install(k)
    for key in EXTRA_PACK_ORDER:
        get_extra_pack(key).install(k)
    print(f"  ✓ {len(PACK_ORDER)} 领域包 + {len(EXTRA_PACK_ORDER)} 扩展包已装载")
    print(f"  ✓ {len(k.agents)} agents, {sum(len(a.skills) for a in k.agents.values())} skills")

    # 2. 自检
    print("\n[2/4] 核心自检...")
    from .selftest import run_all
    report = run_all()
    passed = report.get("passed", 0)
    total = report.get("total", 0)
    print(f"  ✓ 自检 {passed}/{total} 通过")
    if passed < total:
        print(f"  ⚠ {total - passed} 项未通过（详见 --verbose）")

    # 3. 示例任务
    print("\n[3/4] 示例任务：热插拔演示...")
    result = k.submit("热插拔演示", to="fusion_engineer",
                      args={"key": "fusion_upgrade", "action": "roundtrip"})
    status = result.get("status", "unknown")
    all_ok = result.get("all_ok", False)
    print(f"  任务状态: {status}")
    print(f"  全部成功: {all_ok}")
    if result.get("results"):
        for r in result["results"][:3]:
            print(f"    - {r.get('agent_id', '?')}: {r.get('status', '?')}")

    # 4. 引导
    print("\n[4/4] 下一步引导:")
    print("  · 对话界面接入: echo '{\"task\":\"你的任务\"}' | python -m holoaeon.frontend_adapter")
    print("  · 查看技能清单: python -c 'from holoaeon.kernel import Kernel; k=Kernel(); print(k.skill_summary())'")
    print("  · 完整自检: python -m holoaeon.selftest --verbose")
    print("\n" + "=" * 60)
    print("  潮起开门，潮落闭嘴")
    print("=" * 60)
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
```

### 3.3 新增文件3：`install.sh`（Linux/macOS）

```bash
#!/usr/bin/env bash
# HoloAeon 一键安装脚本（Linux/macOS）
# 零依赖 · 确定性 · 离线
set -e

echo "=========================================="
echo "  HoloAeon 安装脚本"
echo "=========================================="

# 1. 检查 Python
if ! command -v python3 &> /dev/null; then
    echo "✗ 未找到 python3，请先安装 Python 3.8+"
    exit 1
fi
echo "✓ Python: $(python3 --version)"

# 2. 安装（零依赖，仅需 setuptools）
echo ""
echo "[1/3] 安装 holoaeon..."
pip3 install -e .
echo "✓ 安装完成"

# 3. 自检
echo ""
echo "[2/3] 运行自检..."
python3 -m holoaeon.selftest && echo "✓ 自检通过" || echo "⚠ 自检有未通过项"

# 4. 演示
echo ""
echo "[3/3] 运行演示..."
holoaeon-demo || python3 -m holoaeon.demo_product

echo ""
echo "=========================================="
echo "  安装完成！潮起开门，潮落闭嘴"
echo "=========================================="
```

### 3.4 新增文件4：`install.bat`（Windows）

```batch
@echo off
REM HoloAeon 一键安装脚本（Windows）
REM 零依赖 · 确定性 · 离线

echo ==========================================
echo   HoloAeon 安装脚本
echo ==========================================

REM 1. 检查 Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [X] 未找到 python，请先安装 Python 3.8+
    exit /b 1
)
for /f "tokens=*" %%i in ('python --version') do set PYVER=%%i
echo [OK] Python: %PYVER%

REM 2. 安装
echo.
echo [1/3] 安装 holoaeon...
pip install -e .
if errorlevel 1 (
    echo [X] 安装失败
    exit /b 1
)
echo [OK] 安装完成

REM 3. 自检
echo.
echo [2/3] 运行自检...
python -m holoaeon.selftest
if errorlevel 1 (
    echo [!] 自检有未通过项
) else (
    echo [OK] 自检通过
)

REM 4. 演示
echo.
echo [3/3] 运行演示...
holoaeon-demo
if errorlevel 1 python -m holoaeon.demo_product

echo.
echo ==========================================
echo   安装完成！潮起开门，潮落闭嘴
echo ==========================================
```

### 3.5 修改文件：`pyproject.toml` — 添加 console_scripts

**定位**：`pyproject.toml`（项目根），在 `[project.urls]` 段之后、`[tool.setuptools.dynamic]` 段之前

**新增**：
```toml
[project.scripts]
holoaeon-demo = "holoaeon.demo_product:main"
holoaeon-serve = "holoaeon.frontend_adapter:main"
```

**不改动的字段**：`name`、`dynamic = ["version"]`、`dependencies = []`、`requires-python`、所有 classifiers

### 3.6 批3验证清单

```
□ git diff pyproject.toml → 仅新增 [project.scripts] 段
□ ls holoaeon/frontend_adapter.py → 存在
□ ls holoaeon/demo_product.py → 存在
□ ls install.sh install.bat → 存在
□ pip install -e . → 成功（零依赖）
□ holoaeon-demo → 打印横幅、自检、示例任务、引导
□ echo '{"task":"热插拔演示","to":"fusion_engineer"}' | python -m holoaeon.frontend_adapter → JSON 回执
□ python -m holoaeon.selftest → 全量 PASS
□ diff0 == 2fc892cf9af6e755 → 不漂移（新文件不影响 selftest 输出）
```

### 3.7 批3回执要求

```json
{
  "batch": "B3-PRODUCT-LAYER",
  "seal": "潮起开门，潮落闭嘴",
  "new_files": ["holoaeon/frontend_adapter.py", "holoaeon/demo_product.py", "install.sh", "install.bat"],
  "modified_files": ["pyproject.toml (+[project.scripts])"],
  "diff0": "2fc892cf9af6e755",
  "selftest": "ALL_PASS",
  "demo_output": "横幅+自检+示例任务+引导 全部打印",
  "frontend_adapter_test": "JSON stdin/stdout 回执正常"
}
```

---

## 批4：领域化解耦（Domain Decoupling）

### 4.0 目标

中西医系统康复工程从"分支"提回"旗舰领域包"，与通用基座解耦；1600味库大词对齐；外部 TCM 项目审计分类修正。

### 4.1 新增文件：`holoaeon/packs/tcm_rehab_pack.py` — 旗舰 TCM 康复领域包

**设计**：
- 独立扩展包（第 11 个），不侵入 fusion_upgrade（fusion_upgrade 保持基础设施包定位）
- 4 个核心技能：辨证分型、方药检索、康复方案、知识库桥接
- 纯标准库、确定性、离线（内置 TCM 知识以静态数据嵌入，不依赖外部数据库）

```python
# -*- coding: utf-8 -*-
"""
TCMRehabPack —— 中西医融合系统康复工程旗舰领域包（第 11 个扩展包）
================================================================================
把"中西医系统康复工程"从分支提回旗舰：辨证分型、方药检索、康复方案、知识桥接。

维度不变：只进 EXTRA_PACK_REGISTRY，不进 PACK_ORDER —— A1（25/47/9）不受影响。
纯标准库、确定性、离线。
"""
from __future__ import annotations

from typing import Any, Dict, List

from .base import DomainPack, RoleSpec, SkillSpec, WorkflowSpec

# --- 静态知识库（确定性，离线，无外部依赖） ---
# 经络系统（十二正经 + 任督二脉）
MERIDIANS = (
    ("LU", "手太阴肺经", ("中府", "尺泽", "列缺", "太渊", "鱼际", "少商")),
    ("LI", "手阳明大肠经", ("商阳", "合谷", "曲池", "肩髃", "迎香")),
    ("ST", "足阳明胃经", ("承泣", "四白", "地仓", "颊车", "天枢", "足三里", "丰隆")),
    ("SP", "足太阴脾经", ("隐白", "太白", "公孙", "三阴交", "阴陵泉", "血海")),
    ("HT", "手少阴心经", ("极泉", "少海", "神门", "少府", "少冲")),
    ("SI", "手太阳小肠经", ("少泽", "后溪", "腕骨", "支正", "天宗", "听宫")),
    ("BL", "足太阳膀胱经", ("睛明", "攒竹", "天柱", "大杼", "风门", "肺俞", "心俞",
                        "肝俞", "脾俞", "肾俞", "委中", "昆仑", "至阴")),
    ("KI", "足少阴肾经", ("涌泉", "然谷", "太溪", "复溜", "照海")),
    ("PC", "手厥阴心包经", ("天池", "曲泽", "内关", "大陵", "劳宫", "中冲")),
    ("TE", "手少阳三焦经", ("关冲", "中渚", "外关", "支沟", "天井", "翳风")),
    ("GB", "足少阳胆经", ("瞳子髎", "听会", "率谷", "风池", "肩井", "环跳",
                        "阳陵泉", "悬钟", "足临泣")),
    ("LR", "足厥阴肝经", ("大敦", "行间", "太冲", "中封", "曲泉", "期门")),
    ("RN", "任脉", ("会阴", "中极", "关元", "气海", "神阙", "中脘", "膻中", "天突")),
    ("DU", "督脉", ("长强", "命门", "至阳", "大椎", "风府", "百会", "水沟")),
)

# 康复评定维度（中西医融合）
REHAB_ASSESSMENT = (
    "运动功能", "感觉功能", "认知功能", "言语功能",
    "吞咽功能", "心肺功能", "日常生活能力", "社会参与",
)


def tcm_syndrome_diff(query: str = "", **_: Any) -> dict:
    """辨证分型：根据症状描述给出中医证型候选。"""
    # 确定性映射（非 AI 推理，静态规则）
    rules = {
        "气虚": ("乏力", "气短", "自汗", "懒言"),
        "血虚": ("面色淡", "头晕", "心悸", "失眠"),
        "阴虚": ("潮热", "盗汗", "口干", "五心烦热"),
        "阳虚": ("畏寒", "肢冷", "面色白", "腰膝酸软"),
        "气滞": ("胀痛", "胸闷", "情志不舒", "嗳气"),
        "血瘀": ("刺痛", "固定痛", "紫暗", "瘀斑"),
        "痰湿": ("胸闷", "痰多", "体胖", "苔腻"),
        "湿热": ("黄疸", "口苦", "尿赤", "苔黄腻"),
    }
    hits = []
    for syndrome, symptoms in rules.items():
        score = sum(1 for s in symptoms if s in query)
        if score > 0:
            hits.append({"syndrome": syndrome, "score": score,
                         "matched_symptoms": [s for s in symptoms if s in query]})
    hits.sort(key=lambda x: x["score"], reverse=True)
    return {"query": query, "candidates": hits[:5],
            "note": "确定性规则匹配，非 AI 推理；供临床参考，需医师终审"}


def tcm_herb_lookup(query: str = "", **_: Any) -> dict:
    """方药检索：经经络归经检索常用穴位与康复要点。"""
    results = []
    for code, name, points in MERIDIANS:
        if query and query not in name and query not in code:
            continue
        results.append({"code": code, "meridian": name,
                        "key_points": list(points),
                        "point_count": len(points)})
    if not results:
        return {"query": query, "results": [], "note": "未匹配到经络，请检查输入"}
    return {"query": query, "results": results,
            "total_meridians": len(MERIDIANS)}


def tcm_rehab_plan(query: str = "", **_: Any) -> dict:
    """康复方案：中西医结合康复评定 + 分型建议。"""
    syndrome = tcm_syndrome_diff(query)
    assessment = {dim: "待评定" for dim in REHAB_ASSESSMENT}
    return {
        "query": query,
        "syndrome_candidates": syndrome["candidates"],
        "assessment_dimensions": list(REHAB_ASSESSMENT),
        "assessment_template": assessment,
        "note": "康复方案需由康复医学主任医师终审；本输出为辅助参考",
    }


def tcm_knowledge_bridge(query: str = "", **_: Any) -> dict:
    """知识库桥接：返回知识库索引与接入指引。"""
    return {
        "query": query,
        "knowledge_base_status": {
            "meridian_system": f"{len(MERIDIANS)} 经脉（十二正经+任督）",
            "assessment_dimensions": f"{len(REHAB_ASSESSMENT)} 维度",
            "herb_database": "待接入（原 1600 味库大词已对齐为'待接入'）",
            "external_kb": "威德有你的知识库（462 项，含三态药理学文档）",
        },
        "bridge_protocol": "holoaeon-fusion-protocol-v1.0",
        "note": "知识库桥接走 fusion_upgrade 包的 external_skill_registry",
    }


class TCMRehabPack(DomainPack):
    key = "tcm_rehab"
    name = "中西医融合系统康复工程（旗舰领域包）"
    description = ("辨证分型、方药检索、康复方案、知识库桥接；"
                   "中西医结合康复工程从分支提回旗舰领域包")

    skills = [
        SkillSpec("tcm_syndrome_diff", tcm_syndrome_diff,
                  "辨证分型：根据症状描述给出中医证型候选（确定性规则匹配）",
                  tags=["tcm", "syndrome", "diagnosis"], inputs={"query": "str"}),
        SkillSpec("tcm_herb_lookup", tcm_herb_lookup,
                  "经络检索：按经络名称/代码检索穴位与康复要点",
                  tags=["tcm", "meridian", "acupoint"], inputs={"query": "str"}),
        SkillSpec("tcm_rehab_plan", tcm_rehab_plan,
                  "康复方案：中西医结合康复评定 + 分型建议（需医师终审）",
                  tags=["tcm", "rehab", "plan"], inputs={"query": "str"}),
        SkillSpec("tcm_knowledge_bridge", tcm_knowledge_bridge,
                  "知识库桥接：返回知识库索引与接入指引",
                  tags=["tcm", "knowledge", "bridge"], inputs={"query": "str"}),
    ]

    roles = [
        RoleSpec("tcm_rehab_specialist", "中西医结合康复工程专家",
                 ["tcm_syndrome_diff", "tcm_herb_lookup", "tcm_rehab_plan"]),
        RoleSpec("tcm_knowledge_curator", "知识库策展人",
                 ["tcm_knowledge_bridge", "tcm_herb_lookup"]),
    ]

    workflows = [
        WorkflowSpec("tcm_rehab_flow", ["tcm_rehab_specialist", "tcm_knowledge_curator"],
                     "辨证分型 → 经络检索 → 康复方案 → 知识库桥接"),
    ]


def pack_summary() -> Dict[str, Any]:
    p = TCMRehabPack()
    return {"key": p.key, "skills": len(p.skills), "roles": len(p.roles),
            "workflows": len(p.workflows)}
```

### 4.2 修改文件：`holoaeon/packs/__init__.py` — 注册新包

**定位**：`holoaeon/packs/__init__.py`

**改动点A**：在 import 区域添加（在 FusionUpgradePack import 之后）：

```python
from .tcm_rehab_pack import TCMRehabPack
```

**改动点B**：在 `EXTRA_PACK_REGISTRY` 字典中添加（在 `FusionUpgradePack.key: FusionUpgradePack,` 之后）：

```python
    TCMRehabPack.key: TCMRehabPack,
```

**改动点C**：在 `EXTRA_PACK_ORDER` 列表末尾添加（在 `"fusion_upgrade"` 之后）：

```python
EXTRA_PACK_ORDER: List[str] = ["sovereignty", "subdistill", "omnilife", "omnicore",
                                "metab", "nephron", "uplift", "persona_quartet",
                                "skill_matrix", "fusion_upgrade", "tcm_rehab"]
```

**注意**：EXTRA_PACK_ORDER 从 10 项变为 11 项。selftest 中的断言是下界检查（`len(EXTRA_PACK_ORDER) >= 7`、`"xxx" in EXTRA_PACK_ORDER`），不会因新增而失败。

### 4.3 修改文件：`data/skill_matrix_index.json` — 1600味库删词

**操作**：全局搜索 `"1600味"` 和 `"1600 味"`，替换为 `"待接入"`。

**不改动的**：其他字段、digest、count 不动。

**验证**：
```bash
grep -c "1600" data/skill_matrix_index.json  # 替换前计数
# 执行替换后
grep -c "1600" data/skill_matrix_index.json  # 应为 0（或仅剩 "bytes": 1600 这类无关字段）
```

### 4.4 修改文件：`scripts/runtime_audit.py` — 审计分类修正

**定位**：`scripts/runtime_audit.py`

**改动点A**：`BIG_WORDS` 元组（line 53），在末尾添加注释说明：

```python
BIG_WORDS = ("1600", "1771561", "1331×1331", "108641", "锁数", "全息心跳",
             # 注意："1600" 在大词检测中保留，但 skill_matrix_index.json 中的
             # "1600味" 已对齐为"待接入"；此处的 BIG_WORDS 用于检测其他项目的大词声明
             )
```

**改动点B**：在审计分类逻辑中，为外部 TCM 项目添加 `medical_context` 标记。在分类判断后追加：

```python
# 外部 TCM 项目的医学上下文标记（不改变 category，仅追加 note）
MEDICAL_CONTEXT_PROJECTS = (
    "钱塘医派", "世殊医道", "开源发布_中西医融合康复工程",
)
if any(mcp in entry.get("name", "") for mcp in MEDICAL_CONTEXT_PROJECTS):
    entry["medical_context"] = True
    if entry.get("category") == "GAP":
        entry["note"] = (entry.get("note", "") +
            " | 医学上下文：illegal_dose 等红线命中可能为中医方药学术语，"
            "非代码安全问题；需人工复核确认")
```

### 4.5 批4验证清单

```
□ git diff packs/__init__.py → 确认 TCMRehabPack 注册 + EXTRA_PACK_ORDER 末尾加 "tcm_rehab"
□ git diff packs/__init__.py → 确认既有 10 包顺序不变
□ ls packs/tcm_rehab_pack.py → 存在
□ grep "1600味" data/skill_matrix_index.json → 0 命中（已替换为"待接入"）
□ python -m holoaeon.selftest → 全量 PASS
□ diff0 == 2fc892cf9af6e755 → 不漂移
□ 手测：submit("辨证分型：乏力气短自汗", to="tcm_rehab_specialist") → 返回证型候选
□ 手测：submit("经络检索：肺经", to="tcm_knowledge_curator") → 返回穴位列表
□ 手测：len(EXTRA_PACK_ORDER) == 11
□ 手测："tcm_rehab" in EXTRA_PACK_ORDER == True
```

### 4.6 批4回执要求

```json
{
  "batch": "B4-DOMAIN-DECOUPLE",
  "seal": "潮起开门，潮落闭嘴",
  "new_files": ["holoaeon/packs/tcm_rehab_pack.py"],
  "modified_files": ["packs/__init__.py (+TCMRehabPack注册)", "data/skill_matrix_index.json (1600味→待接入)", "scripts/runtime_audit.py (+medical_context)"],
  "extra_pack_order_count": 11,
  "tcm_rehab_registered": true,
  "big_word_1600_cleaned": true,
  "diff0": "2fc892cf9af6e755",
  "selftest": "ALL_PASS",
  "tcm_tests": {
    "syndrome_diff": true,
    "herb_lookup": true,
    "rehab_plan": true,
    "knowledge_bridge": true
  }
}
```

---

## 贯序执行纪律

### 执行顺序（严格遵守）

```
1. 批2 先行 → selftest → diff0 校验 → 回执
2. 批2 回执 green → 批3 启动 → selftest → diff0 校验 → 回执
3. 批3 回执 green → 批4 启动 → selftest → diff0 校验 → 回执
```

**禁止跨批执行**：批3 不得在批2 diff0 未校验前启动；批4 同理。

### diff0 保护红线

| 红线 | 说明 |
|------|------|
| BUILTIN_LAYERS 不动 | guard.py:157-166 的 L1-L8 列表不改一个字符 |
| VERSION 不动 | spec.py:30 `VERSION = "0.9.1"` 冻结 |
| layers=8 不动 | spec.py:120 `layers: int = 8` 不改 |
| PACK_ORDER 不动 | packs/__init__.py 中 PACK_ORDER 不加不减 |
| 25/47/9 不动 | 25 agents、47 内置 skills、9 领域包（PACK_ORDER）不变 |

### DOC_VERSION 升级

批2-批4 全部完成后，DOC_VERSION 从 `0.9.8` 升级为 `0.9.9`（spec.py:35）。

**注意**：DOC_VERSION 不参与 diff0 计算（注释明确说明），可安全升级。

---

## 总验证清单（三批合并后）

```
□ git log --oneline -3 → 三批 commit 纪录
□ git diff HEAD~3 --stat → 确认改动范围
□ python -m holoaeon.selftest → 全量 PASS
□ diff0 == 2fc892cf9af6e755 → 不漂移
□ holoaeon-demo → 产品演示可跑
□ echo '{"task":"辨证分型：乏力气短"}' | python -m holoaeon.frontend_adapter → TCM 技能回执
□ GuardConfig(product_layer_guard=False) → L9 不挂载（开发者模式）
□ submit("open('/tmp/x', 'w')") → L9 BLOCK（未授权写）
□ submit("open('/tmp/x', 'w')", metadata={"write_authorized": True}) → L9 通过
□ len(EXTRA_PACK_ORDER) == 11
□ "tcm_rehab" in EXTRA_PACK_ORDER
□ grep "1600味" data/skill_matrix_index.json → 0 命中
□ BUILTIN_LAYERS 长度 == 8（L1-L8 不变）
```

---

## 总回执格式（三批合并）

```json
{
  "feed": "V8-BATCH2-4-FUSION",
  "seal": "潮起开门，潮落闭嘴",
  "executed_by": "豆包",
  "verified_by": "WorkBuddy（技术执行总监）",
  "approved_by": "潘老师（碳基终审）",
  "batches": {
    "B2": {"status": "DONE", "diff0_ok": true, "selftest": "ALL_PASS"},
    "B3": {"status": "DONE", "diff0_ok": true, "selftest": "ALL_PASS"},
    "B4": {"status": "DONE", "diff0_ok": true, "selftest": "ALL_PASS"}
  },
  "diff0_final": "2fc892cf9af6e755",
  "doc_version": "0.9.9",
  "new_files": [
    "holoaeon/frontend_adapter.py",
    "holoaeon/demo_product.py",
    "install.sh",
    "install.bat",
    "holoaeon/packs/tcm_rehab_pack.py"
  ],
  "modified_files": [
    "holoaeon/guard.py",
    "holoaeon/spec.py",
    "pyproject.toml",
    "holoaeon/packs/__init__.py",
    "data/skill_matrix_index.json",
    "scripts/runtime_audit.py"
  ],
  "dimensions": {
    "guard_layers": 8,
    "product_layer_guard": "L9附加层(条件挂载)",
    "extra_pack_order": 11,
    "agents": 25,
    "builtin_skills": 47,
    "domain_packs": 9
  },
  "quartet_consensus": "P2主导+P3协导，L9走extra_layers通道，TCM独立旗舰包，diff0不漂移"
}
```

---

**投喂结束。豆包端按批2→批3→批4贯序执行，每批出回执。总监端逐批验证：git diff逐行 + selftest全量 + diff0校验。**

**潮起开门，潮落闭嘴。**
