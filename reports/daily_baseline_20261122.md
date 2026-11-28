# 每日基线 7 闸检查报告 — 2026-11-22

> 自动化任务 `0cc19816-b0ae-4d41-a234-c2b1ff90eab0` 触发
> 执行时间：2026-11-22 09:07 +0800

## 总判定

**7/7 全绿 → 今日基线 OK，可推进批次。**

| 闸 | 检查项 | 退出码 | 状态 |
|----|--------|--------|------|
| 1 | holoaeon v3_gate.py | 0 | 🟢 PASS 34/34 |
| 2 | holoaeon unittest | 0 | 🟢 2415 OK |
| 3 | holoaeon verify_skill_matrix.py | 0 | 🟢 PASS |
| 4 | holoaeon redline_scan.py | 0 | 🟢 160 文件零违规 |
| 5 | integrative-rehab-vsa main.py | 0 | 🟢 G1–G21 21/21 |
| 6 | integrative-rehab-vsa unittest | 0 | 🟢 16 OK |
| 7 | integrative-rehab-vsa redline_scan.py | 0 | 🟢 violations=0 |

## 各闸详情

### 闸 1 — holoaeon v3_gate.py
- 退出码：0
- 结果：**34/34 PASS**（json→reports/daily_gate.json）
- daily_gate.json：`passed=34 / total=34 / verdict=PASS / failed=[]`
- SUMS：362 条复算一致（report_only，不自动重建）
- A12 PASS（无 11-14/11-16/11-20 "改元不重建" 阻断重现）

### 闸 2 — holoaeon unittest
- 退出码：0
- 结果：**Ran 2415 tests OK (skipped=3) in 70.284s**（与 11-21 持平）
- verify_skill_matrix 输出流：verdict=PASS，digest=38adbb82332911b7，F1–F7 全 OK
- ResourceWarning（非失败）：eda/test/tautology_scan 多处 open().read() 未用 with（沿用已知待办）

### 闸 3 — holoaeon verify_skill_matrix.py
- 退出码：0
- selftest：17/17 groups OK
- digest：`38adbb82332911b7`（G3 流，连续六轮稳定：11-17/18/19/20/21/22）/ runtime.digest=`9a565741e1f72ab7`（双口径台账）
- pack：order_len=19，core_after_pack=6
- runtime：skills=1199，mounted=12，core_skills_after=12
- F1–F7 全 OK，verdict=PASS

### 闸 4 — holoaeon redline_scan.py
- 退出码：0
- 结果：**160 文件零违规**（与 11-21 持平）

### 闸 5 — integrative-rehab-vsa main.py
- 退出码：0
- 结果：**G1–G21 21/21 PASS**，断言 21/21 通过
- 红线声明：零诊疗零剂量/急症转120，仿真≠证明/不代决策/碳基终裁

### 闸 6 — integrative-rehab-vsa unittest
- 退出码：0
- 结果：**16 tests OK in 0.872s**
- ResourceWarning（非失败）：eda_pipeline.py:69/143/144 三处 open().read() 未用 with（沿用）

### 闸 7 — integrative-rehab-vsa redline_scan.py
- 退出码：0
- 结果：py=49 e14=24 e13=12 total_hits=56 safe_zone=56 **violations=0**

## HEAD 与进展

| 仓 | 日期 | HEAD | 备注 |
|----|------|------|------|
| holoaeon | 11-21 | 9789abc V89-A | DOC 0.9.79 |
| holoaeon | 11-22 | **1ca8ed3 V89-I** | DOC 0.9.88→**0.9.89** |
| ivsa | 11-21/22 | 85ca14f5 PA-V1 收口 | 未变 |

**11-21→11-22 进展**：V89-B/C/D/E/F/G/H/I 已执行（MR-V1~MR-V8 八批，最终 V89-I MR-V8 基座登记：mirraeon 短板总账 gap_audit 12 闸 + 军团席位桥 legion_slot_bridge 12 闸 + 三项回执定性 + 批总闸 168/168 + 测试 187/187）。DOC_VERSION 0.9.79→0.9.89。

V89-I 为基座登记与短板总账/军团席位桥演进，未触碰 PACK_ORDER 与维度锁，故 skill digest 不变（38adbb82332911b7 连续六轮稳定）。unittest 2415 / redline 160 / ivsa 各闸均与 11-21 持平，结构稳定无回归。

## 待办（非阻断，沿用）

- eda_pipeline.py:69/143/144 改 with（ivsa G6 仍 3 条 ResourceWarning）
- test_v12_v17_integration.py:203 改 with（holoaeon G2 ResourceWarning）
- daily_gate.json `doc_version` 字段陈旧（=0.9.3，实际 DOC_VERSION=0.9.89）
- digest 台账口径：38adbb82332911b7 连续六轮稳定，建议正式纳为合法 digest
- A12 改元不重建根因治理：已 4 次重现（11-14/11-16/11-20/...），建议 pre-commit/CI 钩子强制触发 P38-A。本轮 V89 系列未触发回归，但根因治理仍未落地
