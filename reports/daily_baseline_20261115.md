# 每日基线 7 闸报告 — 2026-11-15

**运行时间**：2026-11-15 09:05 +0800（automation 0cc19816 触发）
**结论**：**今日基线 OK，可推进批次。**（7/7 全绿）

> 昨日（11-14）基线为红（闸1 A12 复算失败 + digest 漂移）。本轮 V84 cloud reconciliation 已修复全部阻断项，基线恢复全绿。

---

## 闸门明细

| # | 闸 | 退出码 | 状态 | 摘要 |
|---|----|-------|------|------|
| 1 | holoaeon `v3_gate.py` | 0 | 🟢 | 34/34 PASS；SUMS 340 条复算一致；A12.1 零依赖未破（昨日 A12 阻断已修复） |
| 2 | holoaeon `unittest` | 0 | 🟢 | 主段 Ran 2182 tests OK (skipped=3) + 子段 Ran 37 OK；中段 FileNotFoundError(nope.json) 为预期错误处理用例，非失败 |
| 3 | holoaeon `verify_skill_matrix.py` | 0 | 🟢 | digest=`9a565741e1f72ab7`（已恢复历史稳定值，昨日漂移 38adbb… 已由 V84 修复）；skills=1199；order_len=19；mounted=12 core_after=12；F1–F7 全 OK；verdict=PASS |
| 4 | holoaeon `redline_scan.py` | 0 | 🟢 | 157 文件零违规（较 11-14 的 156 +1） |
| 5 | integrative-rehab-vsa `main.py` | 0 | 🟢 | G1–G21 21/21 PASS，断言 21/21 通过 |
| 6 | integrative-rehab-vsa `unittest` | 0 | 🟢 | Ran 16 tests in 0.752s OK |
| 7 | integrative-rehab-vsa `redline_scan.py` | 0 | 🟢 | py=49 e14=24 e13=12 total_hits=56 safe_zone=56 violations=0 |

---

## 当前 HEAD

- **holoaeon**：`a024922 V84 cloud reconciliation`（11-14 的 `e391157` → `a024922`）
  - `eadd2a5 V84 tautology golden watch`：A-caliber AST scanner + 8-entry allowlist；A14 闸门入 v3_gate（32→34）；DOC 0.9.78；main suite 2182；redline 157
- **integrative-rehab-vsa**：`037a2d6c`（SR-20261014-28，结构稳定无变化）
- **DOC_VERSION**：0.9.78

---

## 对比 11-14（RED → GREEN 修复确认）

| 维度 | 11-14 | 11-15 | 变化 |
|------|-------|-------|------|
| 闸1 v3_gate | RED（A12 复算阻断） | GREEN（34/34，SUMS 340 一致） | **阻断已修复** |
| 闸3 digest | 漂移→38adbb82332911b7 | 恢复→9a565741e1f72ab7 | **漂移已回滚** |
| unittest | 1981(+37) | 2182(+37) | +201（V84 新增套件） |
| redline 文件 | 156 | 157 | +1 |
| v3_gate 闸数 | 32 | 34 | +2（A13.1 ci 双向对齐 / A14.1 恒真判据金哨） |
| SUMS 条目 | 250 | 340 | +90（V84 扩展） |
| ivsa 各闸 | 全绿 | 全绿 | 持平 |

**根因回溯**：11-14 闸1 红系 V79 改 `gate_fusion_v4.json` 后未跑 P38-A 重建 SHA256SUMS；V84 cloud reconciliation 已执行批次重建并重新注册 D08 parity / 关闭 D14，SUMS 复算全绿。digest 漂移系 V75–V79 临时触碰，V84 已回滚至历史稳定值 9a565741e1f72ab7。两项阻断待办均关闭。

---

## 待办（非阻断，沿用）

- `eda_pipeline.py:69/143/144` open().read() 建议改 with（ivsa G6 仍 ResourceWarning）
- `test_v12_v17_integration.py:203` open().read() 建议改 with
- `daily_gate.json` `doc_version` 字段陈旧（json=0.9.3，实际 DOC_VERSION=0.9.78，属维度锁自指已知问题，不影响 PASS）

---

*封口密语校验锚点：潮起开门，潮落闭嘴。*
