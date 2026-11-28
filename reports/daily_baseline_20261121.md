# 每日基线 7 闸检查 — 2026-11-21

**检查时间**：2026-11-21 10:36 +0800（automation 触发）
**结论**：**今日基线 OK，可推进批次。** 7/7 全绿。

## 7 道闸结果

| # | 闸门 | 项目 | 退出码 | 状态 | 关键数值 |
|---|------|------|--------|------|----------|
| 1 | v3_gate.py --json | holoaeon | 0 | GREEN | 34/34 PASS，SUMS 362 条复算一致，A12 PASS |
| 2 | unittest discover | holoaeon | 0 | GREEN | Ran 2415 tests OK (skipped=3) 67.642s |
| 3 | verify_skill_matrix.py | holoaeon | 0 | GREEN | digest 双值并存（见下），mounted=12 core_after=12，selftest 17/17，F1–F7 全 OK，verdict=PASS |
| 4 | redline_scan.py | holoaeon | 0 | GREEN | 160 文件零违规（较 11-20 的 159 +1） |
| 5 | main.py | integrative-rehab-vsa | 0 | GREEN | G1–G21 21/21 PASS，断言 21/21 |
| 6 | unittest discover | integrative-rehab-vsa | 0 | GREEN | 16 tests OK (0.792s，3 条 ResourceWarning 非失败) |
| 7 | redline_scan.py | integrative-rehab-vsa | 0 | GREEN | py=49 e14=24 e13=12 total_hits=56 violations=0 |

## 当前 HEAD

- holoaeon：`9789abc V89-A 双语济世主旨块：README zh/en 插入愿景段（零数字零承诺），claims 回读面复绿（PHC-2025 重钉 + self_digest 刷）+ 回执自带 verification`
  - 11-20 `d7cda13 PA-V1-REMOTE` → 11-21 `9789abc V89-A`（中间 `1394655 V89` / `c8d6828 v89 回执 S5_hf`，V89 + V89-A 已执行）
- integrative-rehab-vsa：`85ca14f5 PA-V1 收口`（与 11-20 一致，未变）

## 重大进展

**A12 第 4 次同型故障已由 V89-A 修复。** 昨日（11-20）闸 1 红：A12 复算失败（gate_fusion_v4.json listed=`fc02b0f7ea89` actual=`dccde4c1b3d5`，PA-V1-REMOTE 改元不重建）。今日 V89-A 通过「claims 回读面复绿 + PHC-2025 重钉 + self_digest 刷」重建台账，SUMS 358→362 条（+4），daily_gate.json `passed=34 total=34 verdict=PASS failed=[]`。

A12 同型故障"改元不重建"值链（第 4 次修复闭环）：
- 11-14：actual=`19d157b6d2c8`（V79 改元不重建）→ V84 修复 GREEN
- 11-16：actual=`e9b4a97b3dd5`（README 改元不重建）→ V85 修复 GREEN
- 11-20：actual=`dccde4c1b3d5`（PA-V1-REMOTE 清单 digest 重算不重建）→ V89-A 修复 GREEN
- 11-21：PASS

**根因治理仍未落地**：A12 改元不重建已 4 次重现（11-14/11-16/11-20 各 1 次故障，对应 V84/V85/V89-A 3 次修复）。建议 pre-commit / CI 钩子强制触发 P38-A 批次重建，否则下一轮改元仍会回归。

## digest 口径观察（非阻断）

- G2 unittest 流程输出 digest=`38adbb82332911b7`（连续 11-17/18/19/20/21 第五轮稳定）
- G3 verify_skill_matrix runtime.digest=`9a565741e1f72ab7`
- 两值并存，G3 verdict=PASS 且 F1–F7 全 OK，与 11-18/11-19 模式一致。G3 自判非漂移告警。建议下一投喂包正式纳 `38adbb82332911b7` 为合法 digest 并对齐两处口径。

## 对比 11-20

- unittest 2392 → 2415（+23，V89/V89-A 新增套件）
- redline 159 → 160（+1）
- SUMS 358 → 362（+4，V89-A 重建）
- A12：RED → GREEN（阻断已关闭）
- ivsa 各闸、digest、runtime skills/order_len/mounted 均持平，结构稳定无回归
- runtime skills=1199，order_len=19，mounted=12 core_after=12（与历史一致）

## 待办

### 阻断待办
- 无（今日全绿，昨日 A12 阻断已由 V89-A 关闭）

### 根因治理（强烈建议，非阻断）
- [治理] A12 改元不重建已 4 次重现（11-14/11-16/11-20），建议 pre-commit/CI 钩子强制触发 P38-A 批次重建 SHA256SUMS，杜绝下一轮回归

### 非阻断待办（沿用）
- eda_pipeline.py:69/143/144 open().read() 改 with（ivsa G6 仍 3 条 ResourceWarning）
- test_v12_v17_integration.py:203 改 with
- daily_gate.json doc_version 字段陈旧（=0.9.3，实际以 VERSION 锁为准）
- digest 台账口径核查（`38adbb82332911b7` 已连续五轮稳定，建议正式纳为合法 digest）

---
_本报告由每日基线 automation（0cc19816）自动生成，落 holoaeon/reports/ 与 daily_gate.json 同目录。_
