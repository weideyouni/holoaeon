# AGENT_FEED_V50 — 千问 V49 评估 P0/P1/P2 采纳批（MCP 双版本 + MLPS3 诚实化 + 一致性修正）（2026-11-09）

> 封口密语：**潮起开门，潮落闭嘴**

## 0. 封口校验

- 本包封装密语：潮起开门，潮落闭嘴（首尾各一）
- 维度不变：VERSION=0.9.1 冻结 / BUILTIN_LAYERS 不改 / layers=8 / PACK_ORDER=9 / 不加扩展包
- 本批类型：补丁批（既有模块升级 3 件 + 新增文档 1 件 + 新增测试 1 件 + README/文件位修正指令）
- DOC_VERSION：0.9.43 → **0.9.44**
- 执行顺序：V49 已收口（HEAD=f5e9fcf）→ V50（本包）

## 1. 千问报告核实结论（总监独立复核，2026-11-09）

评估源：`F:\doubaowork\HoloAeon_V49功能解析_标准对标与同类项目评测_20261109.md`（千问第六轮）。
七项关键指控**逐项独立核实，全部属实**：

| # | 千问指控 | 总监核实 | 结论 |
|---|---|---|---|
| P0-1 | README 三处数字矛盾（131 行红线 129 vs 实际 130；291 行徽章口径 431 vs 实际 550；289 行最新批次栏 V47 vs 实际 V49） | sed 实测三行原文 | **属实**（V47/V41 时点残留，违反 A1 三处同源细则） |
| P0-2 | MCP 适配器落后国际规范约 21 个月（2024-11-05 vs 2026-07-28 第 5 版） | docstring 实测"2024-11-05 规范"+initialize 握手在位；**官方博客与 SEP-2575 外部核实**：2026-07-28 规范转无状态核心、握手移除（SEP-2575）、会话 ID 移除（SEP-2567）、治理移交 Linux Foundation AAIF | **属实**（且官方给出双版本兼容 MAY 路径） |
| P1-2 | "MLPS3 七项检查表"有被误读为已认证风险 | MLPS3 出现 3 次实测在位 | **属实**（开源项目不能声明"通过等保三级"） |
| P1-3 | ModelAutoCouple 耦合后备案责任转移边界未声明 | V47/V49 模块实测无 compliance 声明 | **属实** |
| P2-1 | forge_gate ring16 未用 CHAIN_POSITION 常量（与前 15 环不一致） | grep 实测 0 次（craft_gate 有标准声明） | **属实**（V49 投喂侧真实遗漏） |
| P2-2 | test_v49_forge_gate.py 在 tests/ 却非 unittest（discover 容错风险） | 文件实测在位、非 TestCase | **属实** |
| P2-4 | 五地同步回执不在仓内（A8 判据缺可复算入口） | reports/five_site_sync.json 实测不存在 | **属实** |

千问报告本轮自身修正（手算 90.2→脚本 82.2、撤回双重惩罚折扣口径）与其"单一来源待校验"标注均为诚实做法，予以采信。

## 2. 四人组五步裁决（扬弃）

**道（P4 持衡）**：评估-采纳闭环第六轮。本质：**可复算 ≠ 可采信**——A1 公理解决数字复算，
解决不了第三方采信；但本批只修"机器可办"的诚实性问题（文档自洽/协议时效/合规表述），
不冒进做"机器不可办"的资质申报。红线：修文档不得引入新的时点数字（用命令回读式表述）。

**法（四人合议）**：扬弃裁决——
**取**：P0-1（README 三处修正）、P0-2（MCP 双版本，官方 SEP-2575 MAY 路径）、P1-2（MLPS3 诚实化+映射表）、
P1-3（compliance_note 三处）、P2-1（CHAIN_POSITION）、P2-2（test_v49 移位）、P2-4（五地回读命令）。
**缓（下批）**：P1-1（SBOM/SLSA——生成脚本+双格式文件，V51）、P1-e（语义三通道对照实验，V51）。
**弃（机器不可办，记待办）**：P0-3 信通院申报/BFCL（外部流程须碳基决断）、P1-4 信创真机实测（无真机）、
P2-d 工程论文（长期）。**弃且不改**：临床数据宣传口径（已有诚实标注，宣传纪律属运营侧）。

**术（P3 构弦）**：五件套装配——
①mcp_adapter.py 双版本升级（legacy initialize 保留 + server/discover 新 RPC + 无握手直通 +
通知帧静默 + _meta 直通；docstring 记录 SEP-2575 官方双版本路径原文与核实日期）。
②forge_gate.py 两处小改（CHAIN_POSITION 补齐对齐 V43-V45 同构；ModelSplitRules 拒绝消息
引用备案责任条款）。
③bridges/model_base_registry.py 一处小改（coupling_plan 增 compliance_note 字段）。
④phc_chronic_engine.py MLPS3 docstring 诚实化 + 新增 docs/MLPS3_MAPPING.md
（GB/T 22239-2019 三级安全计算环境 9 类控制点三态映射：天然不适用/已对齐/须运营主体补）。
⑤tests/test_v50_mcp_dual.py 28 例（**真 unittest 主套用例**——反身遵守 P2-2 纪律，
mcp_adapter 由此获得首个主套测试覆盖）。

**器（P2 筑基）**：实验田全量包闭包实测（import OK + 28/28 discover OK + CLI 双会话冒烟：
legacy initialize→通知静默→tools/list 两行响应；新式无握手 _meta 直通+discover 双版本 stateless）。
py38 语法 5 文件 ast.parse 全过。

**升维（P1 探微）**：诚实性从"自律"升维为"可检查"——MLPS3 映射表把合规表述从一句话
变成三态标注的逐控制点证据表；MCP docstring 把"版本滞后"变成"双版本声明+官方路径引用"。
**把局限写成可审计的结构，比把能力写成一句宣称更值钱。**

## 3. 交付物清单

| # | 路径 | 类型 | 对应 |
|---|---|---|---|
| 1 | `holoaeon/mcp_adapter.py` | 既有模块升级（163→196 行） | P0-2 |
| 2 | `holoaeon/forge_gate.py` | 既有模块小改×2 | P2-1 + P1-3 |
| 3 | `bridges/model_base_registry.py` | 既有模块小改×1 | P1-3 |
| 4 | `holoaeon/phc_chronic_engine.py` | docstring 诚实化×1 | P1-2 |
| 5 | `docs/MLPS3_MAPPING.md` | 新增文档 | P1-2 |
| 6 | `tests/test_v50_mcp_dual.py` | 新增测试（28 例，主套） | 全批回归 |
| 7 | README.zh-CN.md 三处修正 + git mv 指令 | 执行指令（见第 9 节） | P0-1 + P2-2 + P2-4 |

## 4. 红线对账表

| 红线 | 本包遵守情况 |
|---|---|
| 零网络 | mcp_adapter 仍纯标准库零 socket；stdio 传输选型在新规范下依然正确 |
| 零依赖 | 5 个改动文件全部纯标准库 |
| 零虚构 | MCP 新规范特征经官方博客+SEP-2575 外部核实（2026-11-09）；MLPS3 映射表三态如实 |
| 维度不变 | 补丁批；kernel/layers/PACK_ORDER 零触碰；EXTRA_PACK_ORDER 不变 |
| 封口密语 | 改动模块 SEAL 不变；测试断言；回执必填 |
| 测试纪律 | test_v50 为真 unittest（反身遵守 P2-2，不重蹈 test_v49 覆辙） |

## 5. 交付物一：`holoaeon/mcp_adapter.py`（整文件替换，原样落盘）

```python
# -*- coding: utf-8 -*-
"""
mcp_adapter —— Model Context Protocol (MCP) stdio 桥接适配器（V12.1 · 未决项闭环；V50 双版本）
================================================================================
把 HoloAeon 确定性管家引擎暴露为 MCP 服务器（stdio 传输，JSON-RPC 2.0 信封），
使任意 MCP 客户端（Claude Desktop / 豆包 / Cursor 等）可将管家引擎作为工具调用。

实现双版本协议子集（MCP **2024-11-05 与 2026-07-28 双规范**，V50 升级）：
  · initialize        —— 握手（legacy 兼容分支，protocolVersion / capabilities / serverInfo）
  · server/discover   —— 无状态能力发现（2026-07-28 新 RPC，客户端可选用，非必需）
  · ping              —— 心跳
  · tools/list        —— 暴露 3 个管家工具（task 通用提交 / status 状态快照 / quartet 四人组涌现）
  · tools/call        —— 转译参数 → frontend_adapter.handle_request（或直达便捷工具）→ JSON-RPC result
  · notifications/*   —— 通知帧静默吞掉（不回响应，JSON-RPC 通知语义）

V50 双版本依据（2026-11-09 官方核实：modelcontextprotocol.io SEP-2575）：
  · 2026-07-28 规范转无状态核心：initialize/initialized 握手移除（SEP-2575）、
    Mcp-Session-Id 移除（SEP-2567）、clientInfo/protocolVersion 走每请求 _meta、
    新增 server/discover RPC；治理已移交 Linux Foundation 旗下 AAIF。
  · 官方双版本路径（SEP-2575 原文）："a server that wishes to support both old and
    new clients MAY do so — continue to implement the old initialize RPC to handle
    legacy clients, while also exposing the new stateless RPCs for updated clients."
  · 本实现本就逐行独立处理（无会话状态、无 session ID、`session` 字面量 0 次），
    与新规范方向同构；V50 显式化：无握手直通 + server/discover + 通知帧静默。
  · stdio 传输选型在新规范下依然正确（离线兼容，不破坏零网络特性）。
  · _meta 中的 clientInfo 为纯登记信息，本实现不依赖、不解析（每请求自包含）。

零依赖（纯标准库）、无网络、无 GPU；与 V12 butler_os 同构——同一契约，不同运输层
（butler=本地菜单 / mcp=标准协议）。工程维度纪律不变（25/47/9，EXTRA_PACK_ORDER 不变）。
"""
from __future__ import annotations

import json
import sys

from .frontend_adapter import build_kernel, handle_request
from .spec import VERSION, RUNTIME_ID, MODE_SIMULATED, DOC_VERSION

# legacy 协商应答值（2024-11-05 客户端 initialize 握手用）
PROTOCOL_VERSION = "2024-11-05"
# 双版本支持声明（server/discover 返回；2026-07-28 为无状态规范）
SUPPORTED_PROTOCOL_VERSIONS = ("2024-11-05", "2026-07-28")
SERVER_NAME = "holoaeon-mcp"

TOOL_SCHEMA = {
    "holoaeon.task": {
        "description": "向 HoloAeon 确定性管家引擎提交一个任务。task=任务文本，to=目标领域包 key（省略=全域），args=附加参数，permission=权限位（默认 0）。返回 status/all_ok/results/receipt。",
        "inputSchema": {
            "type": "object",
            "properties": {
                "task": {"type": "string", "description": "任务文本（必填）"},
                "to": {"type": ["string", "null"], "description": "目标领域包 key，省略表示全域"},
                "args": {"type": "object", "description": "附加参数（可选）"},
                "permission": {"type": "integer", "description": "权限位，默认 0"},
            },
            "required": ["task"],
        },
    },
    "holoaeon.status": {
        "description": "管家引擎状态快照：runtime_id / VERSION / DOC_VERSION / agents / skills / guard_layers / submitted / blocked / memory。",
        "inputSchema": {"type": "object", "properties": {}},
    },
    "holoaeon.quartet": {
        "description": "四人组涌现检查：P2×P3≥0.7 ∧ P1≥0.6 ∧ P4≤0.4 ∧ order>0.30 → emergence=True。示例 (0.85,0.85,0.85,0.30) → order≈0.5237。",
        "inputSchema": {
            "type": "object",
            "properties": {
                "p1": {"type": "number", "description": "P1 视野分 0-1"},
                "p2": {"type": "number", "description": "P2 构弦分 0-1"},
                "p3": {"type": "number", "description": "P3 持衡分 0-1"},
                "p4": {"type": "number", "description": "P4 筑基分 0-1"},
            },
            "required": ["p1", "p2", "p3", "p4"],
        },
    },
}


def _dispatch(method: str, params: dict) -> dict:
    """MCP 工具调用分派：task 走 handle_request（同一契约），status/quartet 为便捷直算。"""
    if method == "holoaeon.task":
        return handle_request({
            "task": params.get("task", ""),
            "to": params.get("to"),
            "args": params.get("args") or {},
            "permission": int(params.get("permission", 0)),
        })
    if method == "holoaeon.status":
        kernel = build_kernel()
        snap = kernel.snapshot()
        return {
            "status": "ok",
            "all_ok": True,
            "receipt": {
                "runtime_id": snap["runtime_id"],
                "version": VERSION,
                "doc_version": DOC_VERSION,
                "mode": MODE_SIMULATED,
                "agents": len(snap["agents"]),
                "skills": len(snap["skills"]),
                "guard_layers": 8,
                "submitted": snap["submitted"],
                "blocked": snap["blocked"],
                "memory": snap["memory"],
            },
        }
    if method == "holoaeon.quartet":
        from .packs.quartet_director_pack import check_emergence
        r = check_emergence(
            float(params["p1"]), float(params["p2"]),
            float(params["p3"]), float(params["p4"]),
        )
        return {"status": "ok", "all_ok": bool(r["emergence"]),
                "results": [r],
                "receipt": {"check": "quartet_director.check_emergence"}}
    return {"status": "error", "error": "unknown_tool", "detail": method}


def _handle_line(raw: str):
    """单行 JSON-RPC 2.0 请求 → 响应 dict；通知帧（无 id）返回 None（不写响应）。"""
    try:
        msg = json.loads(raw)
    except ValueError:
        return {"jsonrpc": "2.0", "id": None,
                "error": {"code": -32700, "message": "Parse error"}}
    if not isinstance(msg, dict):
        return {"jsonrpc": "2.0", "id": None,
                "error": {"code": -32600, "message": "Invalid Request"}}
    method = msg.get("method")
    msg_id = msg.get("id")
    params = msg.get("params") or {}

    # JSON-RPC 通知帧（无 id）：静默吞掉，不回响应（含旧客户端 initialized 通知）
    if msg_id is None and isinstance(method, str):
        return None

    if method == "initialize":
        # legacy 兼容分支（2024-11-05 客户端握手；SEP-2575 官方双版本路径 MAY 保留）
        return {"jsonrpc": "2.0", "id": msg_id, "result": {
            "protocolVersion": PROTOCOL_VERSION,
            "capabilities": {"tools": {}},
            "serverInfo": {"name": SERVER_NAME, "version": VERSION},
        }}
    if method == "server/discover":
        # 2026-07-28 无状态规范新 RPC：能力发现（客户端可选用，非必需）
        return {"jsonrpc": "2.0", "id": msg_id, "result": {
            "protocolVersions": list(SUPPORTED_PROTOCOL_VERSIONS),
            "capabilities": {"tools": {}},
            "serverInfo": {"name": SERVER_NAME, "version": VERSION},
            "stateless": True,
        }}
    if method == "ping":
        return {"jsonrpc": "2.0", "id": msg_id, "result": {}}
    if method == "tools/list":
        tools = [{"name": n, "description": s["description"],
                  "inputSchema": s["inputSchema"]}
                 for n, s in TOOL_SCHEMA.items()]
        return {"jsonrpc": "2.0", "id": msg_id,
                "result": {"tools": tools}}
    if method == "tools/call":
        name = params.get("name")
        if name not in TOOL_SCHEMA:
            return {"jsonrpc": "2.0", "id": msg_id,
                    "error": {"code": -32602,
                              "message": "Unknown tool: %s" % name}}
        try:
            payload = _dispatch(name, params.get("arguments") or {})
        except Exception as exc:  # fail-loud：工具异常 → JSON-RPC error
            return {"jsonrpc": "2.0", "id": msg_id,
                    "error": {"code": -32603, "message": str(exc)}}
        return {"jsonrpc": "2.0", "id": msg_id, "result": {
            "content": [{"type": "text",
                         "text": json.dumps(payload, ensure_ascii=False)}],
            "isError": False,
        }}
    return {"jsonrpc": "2.0", "id": msg_id,
            "error": {"code": -32601,
                      "message": "Method not found: %s" % method}}


def main(argv=None) -> int:
    """stdio 传输：逐行读 stdin（每行一个 JSON-RPC 请求），逐行写 stdout。
    通知帧（无 id）不产生输出行（JSON-RPC 通知语义）。"""
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        resp = _handle_line(line)
        if resp is None:
            continue
        sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
        sys.stdout.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main())

```

## 6. 交付物二：`docs/MLPS3_MAPPING.md`（新文件，原样落盘）

````markdown
# MLPS3 设计对齐映射表（GB/T 22239-2019 三级 · 安全计算环境）

> V50 新增 · 依据：千问 V49 评估 P1-2（2026-11-09）
> **诚实边界**：本表为**设计对齐自查表，非等保测评结论**。等保定级备案与每年一次
> 等级测评须由**系统运营主体（医疗机构）**作为责任单位向公安备案的测评机构申请；
> 开源项目自身不能声明"通过等保三级"。本表的价值＝投标时提供一份诚实的
> "设计对齐 + 责任边界"说明（比一句"通过等保三级"更可信也更安全）。

三态标注：**天然不适用**（因离线架构无网络边界）／**已对齐**（代码级证据在仓）／
**须运营主体补**（部署方责任）。

## 一、安全计算环境（GB/T 22239-2019 三级 · 9 类控制点）

| 控制点 | 状态 | 仓内证据 / 责任边界 |
|---|---|---|
| 身份鉴别 | 已对齐（对接） | `phc_chronic_engine.MLPS3.CHECKLIST["身份鉴别"]`：口令复杂度+失败锁定，对接机构统一认证；`forge_gate.ModelSplitRules` 的 `explicit_auth` 授权门；`path_write_authorized` 写授权标记 |
| 访问控制 | 已对齐 | RBAC Editor/Viewer 最小权限（tcm-meridian-kb 先例）；`permissions` 字段逐任务声明；L9 路径闸门（`guard.py`） |
| 安全审计 | 已对齐 | append-only 审计日志+逐行 SHA256 链（`MLPS3.audit`/`AuditTrail`/`SyncLedger`）；`craft_gate.EvidenceLedger` 证据台账 |
| 入侵防范 | 天然不适用（大半） | 核心包零网络（网络模块 import 0 处）→ 远程入侵面结构性不存在；`NetDiode` 出站白名单=空集消除 C2 回连路径；最小安装原则=零依赖 19MB |
| 恶意代码防范 | 天然不适用（大半） | 纯标准库零第三方包 → PyPI 投毒面结构性不存在（OWASP Agentic ASI04 不适用）；`redline_scan.py` 禁 eval/exec/compile |
| 可信验证 | 已对齐 | 双冻结哈希（V1 规格黄金 + bench 实测）+ `check_sums.py` 复算闸 250 条 0 不匹配 + `SHA256SUMS` 全量清单 |
| 数据完整性 | 已对齐 | SHA256SUMS + 存档 SHA256 指针校验（`FeedEnvelope` 七模态信封零像素）+ `SyncLedger` 版本化同步台账 |
| 数据保密性 | 须运营主体补（主体） | 引擎留接口、密钥不出引擎；静态加密/传输加密由部署层负责（内网段 HTTPS 属部署侧） |
| 备份恢复 | 已对齐（机制）+须运营主体补（演练） | 五地同步台账（本地→Gitee→GitHub→HF→向量海）+ `archive_sync` SHA 校验入档；**灾备演练与恢复时效须运营主体执行** |

## 二、安全区域边界 / 安全通信网络（三级）

| 控制点 | 状态 | 说明 |
|---|---|---|
| 边界防护 / 访问控制 | **天然不适用** | 默认离线零网络 → 无网络边界可防护；`OUTBOUND_ALLOW=()` 为架构不变量（非可配置策略项） |
| 传输加密 / 完整性 | **天然不适用**（引擎态） | 引擎零网络连接；127.0.0.1 本地 HTTP 与内网段传输属部署侧配置 |
| 入侵检测 | 天然不适用 | 无外部通信信道；`local_model_probe` 仅本机端口探测（bridges 层） |

## 三、管理要求（全部须运营主体完成）

安全管理制度／管理机构／管理人员／建设管理／运维管理五项为**组织与流程要求**，
须由运营主体（医院信息科/网络安全负责人）建立并执行，开源项目侧无对应物。
日志留存 ≥6 个月须由部署方配置（引擎侧审计日志为 append-only JSONL，留存策略属部署侧）。

## 四、汇总口径

- **天然不适用**：约 1/3 控制点因离线架构无网络边界而不适用或高风险项归零——这是
  出站白名单=空集的结构性红利（V47-B 注记：不是可配置策略项）。
- **已对齐**：安全计算环境 9 类中的 6 类有代码级证据（上表第一列）。
- **须运营主体补**：数据保密性主体、备份演练、全部管理要求、**定级备案与年度测评**
  （责任单位=系统运营主体，测评机构=公安备案机构）。

> 封口密语：潮起开门，潮落闭嘴

````

## 7. 交付物三：`tests/test_v50_mcp_dual.py`（新文件，原样落盘）

```python
# -*- coding: utf-8 -*-
"""test_v50 —— 千问 V49 评估 P0/P1/P2 采纳批（V50）· unittest 主套用例。

覆盖：MCP 双版本（legacy 握手 / server/discover 新 RPC / 无握手直通 /
通知帧静默 / _meta 新式请求）、forge_gate CHAIN_POSITION 补齐、
ModelSplitRules 拒绝消息责任条款、model_base_registry compliance_note、
MLPS3 诚实化声明与映射表。"""
import importlib.util
import json
import os
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

from holoaeon.mcp_adapter import _handle_line, PROTOCOL_VERSION, SUPPORTED_PROTOCOL_VERSIONS
from holoaeon.forge_gate import CHAIN_POSITION, ModelSplitRules, ForgeGate, SEAL


def _rpc(method, msg_id="x", params=None, meta=False):
    p = {"jsonrpc": "2.0", "id": msg_id, "method": method, "params": params or {}}
    if meta:
        p["params"]["_meta"] = {"io.modelcontextprotocol/clientInfo":
                                {"name": "new-client", "version": "1.0"}}
    return _handle_line(json.dumps(p))


class TestMcpDualVersion(unittest.TestCase):
    """P0-2：MCP 2024-11-05 legacy + 2026-07-28 无状态双规范（SEP-2575 官方双版本路径）。"""

    def test_legacy_version_constant(self):
        self.assertEqual(PROTOCOL_VERSION, "2024-11-05")

    def test_dual_version_declaration(self):
        self.assertEqual(SUPPORTED_PROTOCOL_VERSIONS, ("2024-11-05", "2026-07-28"))

    def test_legacy_initialize_handshake(self):
        r = _rpc("initialize", 1)
        self.assertEqual(r["result"]["protocolVersion"], "2024-11-05")
        self.assertEqual(r["result"]["serverInfo"]["name"], "holoaeon-mcp")

    def test_server_discover_new_rpc(self):
        r = _rpc("server/discover", 2)
        self.assertIn("2026-07-28", r["result"]["protocolVersions"])
        self.assertIn("2024-11-05", r["result"]["protocolVersions"])
        self.assertTrue(r["result"]["stateless"])

    def test_stateless_tools_list_without_handshake(self):
        r = _rpc("tools/list", 3)
        names = [t["name"] for t in r["result"]["tools"]]
        self.assertEqual(names, ["holoaeon.task", "holoaeon.status", "holoaeon.quartet"])

    def test_ping_without_handshake(self):
        self.assertEqual(_rpc("ping", 4)["result"], {})

    def test_notification_frame_silent(self):
        r = _handle_line(json.dumps({"jsonrpc": "2.0",
                                     "method": "notifications/initialized"}))
        self.assertIsNone(r)

    def test_any_notification_silent(self):
        r = _handle_line(json.dumps({"jsonrpc": "2.0", "method": "notifications/cancelled",
                                     "params": {"requestId": 99}}))
        self.assertIsNone(r)

    def test_unknown_tool_protocol_error(self):
        r = _rpc("tools/call", 5, {"name": "no.such.tool", "arguments": {}})
        self.assertEqual(r["error"]["code"], -32602)

    def test_parse_error(self):
        r = _handle_line("not-json{{")
        self.assertEqual(r["error"]["code"], -32700)

    def test_invalid_request(self):
        r = _handle_line(json.dumps([1, 2, 3]))
        self.assertEqual(r["error"]["code"], -32600)

    def test_unknown_method_still_error(self):
        r = _rpc("roots/list", 6)
        self.assertEqual(r["error"]["code"], -32601)

    def test_meta_new_style_request_passthrough(self):
        r = _rpc("tools/list", 7, meta=True)
        self.assertEqual(len(r["result"]["tools"]), 3)

    def test_docstring_dual_version_and_sep_reference(self):
        import holoaeon.mcp_adapter as ma
        self.assertIn("2024-11-05", ma.__doc__)
        self.assertIn("2026-07-28", ma.__doc__)
        self.assertIn("SEP-2575", ma.__doc__)
        self.assertIn("MAY", ma.__doc__)  # 官方双版本路径原文引用


class TestForgeGateConsistency(unittest.TestCase):
    """P2-1：ring16 CHAIN_POSITION 补齐（与前 15 环同构）。"""

    def test_chain_position_present(self):
        self.assertEqual(CHAIN_POSITION["ring"], 16)
        self.assertEqual(CHAIN_POSITION["layer"], "assembly")

    def test_chain_position_upstream(self):
        self.assertIn("craft_gate", json.dumps(CHAIN_POSITION["upstream"]))

    def test_route_rejection_includes_compliance_note(self):
        """P1-3：platform_large 拒绝消息引用备案责任条款。"""
        r = ModelSplitRules().route("plugin_upgrade", explicit_auth=False)
        self.assertFalse(r["ok"])
        self.assertIn("备案", r["compliance_note"])
        self.assertIn("部署方", r["compliance_note"])

    def test_route_authorized_still_ok(self):
        self.assertTrue(ModelSplitRules().route("plugin_upgrade",
                                                explicit_auth=True)["ok"])

    def test_forge_run_regression(self):
        m = ForgeGate().run("回归 装配")
        for s in ("philosophy", "math", "language", "module", "code"):
            self.assertEqual(m["rail_final_state"][s], "done")
        self.assertEqual(m["frontend_brief"]["schema"], "holoaeon-frontend-brief-v1")
        self.assertEqual(m["seal"], SEAL)


class TestRegistryComplianceNote(unittest.TestCase):
    """P1-3：bridges 侧 coupling_plan 备案责任边界字段。"""

    @classmethod
    def setUpClass(cls):
        p = os.path.join(ROOT, "bridges", "model_base_registry.py")
        spec = importlib.util.spec_from_file_location("model_base_registry_v50", p)
        cls.reg = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cls.reg)

    def test_compliance_note_present(self):
        cp = self.reg.coupling_plan()
        self.assertIn("第二条第三款", cp["compliance_note"])
        self.assertIn("部署方", cp["compliance_note"])

    def test_bases_unchanged(self):
        self.assertEqual(len(self.reg.MODEL_BASES), 14)

    def test_seal_unchanged(self):
        self.assertEqual(self.reg.SEAL, SEAL)


class TestMlps3Honesty(unittest.TestCase):
    """P1-2：MLPS3 设计对齐自查表诚实化 + 映射表。"""

    def test_docstring_self_check_claim(self):
        from holoaeon.phc_chronic_engine import MLPS3
        self.assertIn("设计对齐自查表", MLPS3.__doc__)
        self.assertIn("非等保测评结论", MLPS3.__doc__)

    def test_docstring_responsibility_boundary(self):
        from holoaeon.phc_chronic_engine import MLPS3
        self.assertIn("运营主体", MLPS3.__doc__)
        self.assertIn("测评机构", MLPS3.__doc__)

    def test_docstring_mapping_table_reference(self):
        from holoaeon.phc_chronic_engine import MLPS3
        self.assertIn("MLPS3_MAPPING.md", MLPS3.__doc__)

    def test_mapping_table_three_states(self):
        t = open(os.path.join(ROOT, "docs", "MLPS3_MAPPING.md"), encoding="utf-8").read()
        for k in ("天然不适用", "已对齐", "须运营主体补"):
            self.assertIn(k, t)

    def test_mapping_table_nine_controls(self):
        t = open(os.path.join(ROOT, "docs", "MLPS3_MAPPING.md"), encoding="utf-8").read()
        for k in ("身份鉴别", "访问控制", "安全审计", "入侵防范", "恶意代码防范",
                  "可信验证", "数据完整性", "数据保密性", "备份恢复"):
            self.assertIn(k, t)

    def test_mapping_table_seal(self):
        t = open(os.path.join(ROOT, "docs", "MLPS3_MAPPING.md"), encoding="utf-8").read()
        self.assertIn("潮起开门，潮落闭嘴", t)


if __name__ == "__main__":
    unittest.main()

```

## 8. 交付物四：三处小改（精确 diff，整块替换）

### 8.1 `holoaeon/forge_gate.py` — 补丁一（P2-1：CHAIN_POSITION）

定位 `SEAL = "潮起开门，潮落闭嘴"`（约第 34 行），其**后**插入：

```python
# 领域编排环声明（V50 补齐，与 V43/V44/V45 同构；前 15 环均用此常量，自动化盘点不漏 ring16）
CHAIN_POSITION = {
    "ring": 16,
    "layer": "assembly",
    "domain": "装配（原创组装工厂）",
    "batch": "V49",
    "upstream": ["craft_gate(ring12 工艺轨·结构同源)", "titan_evolver(能力清单)",
                 "deploy_gate(ring15 容量/分工上游)"],
}
```

### 8.2 `holoaeon/forge_gate.py` — 补丁二（P1-3：拒绝消息责任条款）

`ModelSplitRules.route` 中 platform_large 拒绝分支，把：

```python
        if r["carrier"] == "platform_large" and not explicit_auth:
            return {"ok": False, "error": "platform_large requires explicit_auth",
                    "task_type": task_type, "seal": SEAL}
```

替换为：

```python
        if r["carrier"] == "platform_large" and not explicit_auth:
            return {"ok": False, "error": "platform_large requires explicit_auth",
                    "task_type": task_type,
                    "compliance_note": "耦合生成式模型后向境内公众提供服务者，"
                                        "备案/登记义务由该服务提供者（部署方）承担"
                                        "（《生成式人工智能服务管理暂行办法》第二条第三款边界）",
                    "seal": SEAL}
```

### 8.3 `bridges/model_base_registry.py` — 补丁三（P1-3：coupling_plan 责任边界）

`coupling_plan()` 返回体中 `"boundary_rule": "出站白名单=空集（结构性零出站）；内外网不打通",` 一行**后**追加：

```python
        "compliance_note": (
            "本框架为工程与工程管理工具，不对外提供服务，依《生成式人工智能服务管理"
            "暂行办法》第二条第三款不适用该办法。若部署方将本框架与生成式模型耦合后"
            "向境内公众提供服务，备案/登记义务由该服务提供者（部署方）承担。"
        ),
```

### 8.4 `holoaeon/phc_chronic_engine.py` — 补丁四（P1-2：MLPS3 诚实化）

`class MLPS3:` 的 docstring，把：

```python
class MLPS3:
    """三级等保要求检查表（本地安全能力映射，report-only）。"""
```

替换为：

```python
class MLPS3:
    """三级等保要求检查表（本地安全能力映射，report-only）。

    V50 诚实化声明：本表为**设计对齐自查表**，非等保测评结论。等保定级备案与
    每年一次等级测评须由系统运营主体（医疗机构）作为责任单位向公安备案的
    测评机构申请，开源项目自身不能声明「通过等保三级」。逐条控制点映射（含天然
    不适用/已对齐/须运营主体补三态标注）见 docs/MLPS3_MAPPING.md（V50 新增）。
    """
```

## 9. 执行步骤 A–H（不得跳步）

- **A 断线恢复**：`git log --oneline -2` 核对实时 HEAD。账面=f5e9fcf(V49)；不符以实时为准并回填。
- **B 落盘**：第 5/6/7 节三文件原样落盘；第 8 节四处精确 diff 应用。
- **C 移位（P2-2）**：`git mv tests/test_v49_forge_gate.py scripts/exp_v49_forge_gate.py`
- **D README 修正（P0-1 + P2-2 + P2-4）**，四处精确编辑：
  1. 第 131 行：`红线 **129 文件 0 违规**` → `红线扫描回读为准：``python scripts/redline_scan.py``（V50 批次实测值见该批回执；核心包 .py 实数以 ``ls holoaeon/*.py | wc -l`` 回读）`
  2. 第 291 行末尾：删除过时口径句 `；徽章口径=主套 431 + v3 11 + verax 21 = 463`（徽章本身已是 550+11+21，正确）
  3. 第 289 行最新批次栏：`| 最新批次 | **V47 部署域闸门（...）**（长段落）` → `| 最新批次 | **V50 千问评估采纳批（MCP 2024-11-05+2026-07-28 双版本 · MLPS3 诚实化+映射表 · CHAIN_POSITION/test_v49 移位/五地回读一致性修正 · 维度不变，`DOC_VERSION 0.9.43 → 0.9.44`）** —— 本栏随批次更新，权威口径以 `git log -1 --format=%s` 回读为准 |`
  4. 门禁行 test_v49 口径：`V49 `test_v49_forge_gate` 66 例（独立实验田脚本，非 unittest 用例，不进 discover）` → `V49 `scripts/exp_v49_forge_gate.py` 66 例（独立实验田脚本，V50 已移出 tests/ 防误 discover）`；同段主套数字更新为实测值（预期 550+28=**578**，以 `python -m unittest discover -s tests` 实跑为准回填）
  5. 数字—命令对照表补一行：`五地同头 | S1: git rev-parse HEAD；S3: git ls-remote origin refs/heads/main；S2/S5 按 engine_lathe FIVE_SITE 命令 | 五地 SHA 一致才收口（A8 判据回读入口）`
- **E 测试**：`python -m unittest discover -s tests -p "test_v50*"` → 28/28；全量主套 discover → 预期 578 OK（实跑回填）；`python scripts/exp_v49_forge_gate.py` → 66/66（移位后回归）。
- **F redline + 冒烟**：`python scripts/redline_scan.py` → 0 违规；`echo '{"jsonrpc":"2.0","id":1,"method":"server/discover"}' | python -m holoaeon.mcp_adapter` → 返回双版本+stateless。
- **G 登记升版**：version_history FED 登记 V50 条目；DOC_VERSION → 0.9.44。
- **H 五地同步 + 回执**：S1-S5 按惯例；回执按下节模板。

## 10. 回执 JSON 模板

```json
{
  "batch": "V50-QIANWEN-P0-ADOPTION",
  "seal": "潮起开门，潮落闭嘴",
  "head": "<40位SHA>",
  "doc_version": "0.9.44",
  "qianwen_claims_verified": "7/7 属实（P0-1/P0-2/P1-2/P1-3/P2-1/P2-2/P2-4）",
  "mcp_dual_version": "2024-11-05 + 2026-07-28（SEP-2575 官方 MAY 路径，server/discover 新 RPC）",
  "files_landed": ["holoaeon/mcp_adapter.py", "holoaeon/forge_gate.py", "bridges/model_base_registry.py", "holoaeon/phc_chronic_engine.py", "docs/MLPS3_MAPPING.md", "tests/test_v50_mcp_dual.py"],
  "file_moves": ["tests/test_v49_forge_gate.py -> scripts/exp_v49_forge_gate.py"],
  "readme_fixes": ["131行红线回读式", "291行删431口径句", "289行最新批次栏V50", "门禁行test_v49口径", "对照表五地回读命令"],
  "tests": "28/28 OK + 主套 578 OK（实跑回填）+ exp_v49 66/66",
  "redline": "0 违规（实数回读）",
  "five_site": {"S1": "<sha>", "S2": "<sha>", "S3": "<sha>", "S4": "归档 N 件", "S5": "<sha> / N 文件"},
  "dimension_check": {"VERSION": "0.9.1", "layers": 8, "PACK_ORDER": 9, "diff0": "<hash>"}
}
```

## 11. 本包不做什么（显式边界）

1. **不申报信通院/BFCL**（千问 P0-3）：外部流程须碳基决断与材料准备，非机器可办；本批只把"机器可办的诚实性修正"做完。
2. **不生成 SBOM/SLSA**（千问 P1-1）：留 V51（生成脚本+SPDX 3.0 Lite/CycloneDX 双格式+AST 证据入 annotation）。
3. **不做语义三通道对照实验**（千问 P1-e）：留 V51（bench_semantic_tradeoff.py：字面/semvec/神经旁挂声明位）。
4. **不做信创真机实测**（千问 P1-4）：无真机；实测报告须统信 UOS/麒麟 × 鲲鹏/飞腾/龙芯环境。
5. **不声称"通过等保三级"**：MLPS3 表述改为"设计对齐自查表"，定级备案与年度测评责任=运营主体。
6. **不声称 MCP 已与新版客户端实测连通**：本包为协议层双版本实现+实验田自测；与 Claude Desktop/Cursor 新客户端的实测互通须机构端另行执行并回执。
7. **不写死任何时点数字**：README 修正一律命令回读式表述（千问 P0-1 根因即人工维护区时点残留）。

> 封口密语：**潮起开门，潮落闭嘴**
