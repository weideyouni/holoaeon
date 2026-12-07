# 每日基线报告 — 2026-12-07（周一）09:17 +0800

## 结论：基线红，停工报障

**闸 1 红（A12 SHA256SUMS 复算失败），闸 2–7 全绿。**
连续第 8 轮 RED（11-30 / 12-01 / 12-02 / 12-04×2 / 12-05 / 12-06 / 12-07），A12「改元不重建」阻断自 V104 起未修复，根因治理（pre-commit/CI 钩子强制 P38-A）已 16 轮未落地。

---

## 七闸明细

| # | 闸 | 项目 | 退出码 | 状态 | 关键数据 |
|---|---|---|---|---|---|
| 1 | v3_gate.py | holoaeon | EXIT=1 | **RED** | A12 失败：`reports/gate_fusion_v4.json` listed=`c9172de52101` actual=`713165488640`（改元未重建 P38-A） |
| 2 | unittest discover | holoaeon | EXIT=0 | GREEN | Ran **2525** tests OK in 43.592s（较 12-06 的 2471 +54） |
| 3 | verify_skill_matrix.py | holoaeon | EXIT=0 | GREEN | digest 双口径：runtime=`9a565741e1f72ab7` / G2流=`38adbb82332911b7`（连续**二十轮**稳定 11-17 至 12-07）；mounted=12 core_after=12 order_len=21；F1–F7 全 OK verdict=PASS |
| 4 | redline_scan.py | holoaeon | EXIT=0 | GREEN | **167** 文件零违规（较 12-06 的 164 +3） |
| 5 | main.py | integrative-rehab-vsa | EXIT=0 | GREEN | G1–G21 **21/21 PASS**，断言 21/21 |
| 6 | unittest discover | integrative-rehab-vsa | EXIT=0 | GREEN | 16 tests OK（0.844s，3 条 ResourceWarning 非失败） |
| 7 | redline_scan.py | integrative-rehab-vsa | EXIT=0 | GREEN | py=49 e14=24 e13=12 total_hits=56 violations=0 |

---

## 当前 HEAD

- holoaeon：`4f903c8 L5 五地清单重建：V108/V109 批次 drift=[]（169 repo / 28 package）`
  - 12-06 `c08116b V107` → `09c4084 V105/V106/V108/V109 固化` → `4f903c8 L5 五地清单重建`
  - V105–V109 + L5 五地清单重建已执行
- integrative-rehab-vsa：`5fad59bb boot 复跑收据刷新 2026-11-29T09:32`（未变）

---

## 闸 1 RED 根因分析

**A12「改元不重建」第 5 次重现（跨层累计第 8 次：A12 SUMS ×5 / genome ×2 / claims ×1）。**

- 故障点：`reports/gate_fusion_v4.json` 的 SHA256SUMS 台账 listed 与 actual 不一致。
- 值链演进（gate_fusion_v4.json）：
  - 11-30 / 12-01：listed=`a9ccd404c076` actual=`a9ccd404c076`（V104 改元）
  - 12-02 ~ 12-06：listed=`a9ccd404c076` actual=`c9172de52101`（工作树部分修复 listed 但未重建）
  - **12-07：listed=`c9172de52101` actual=`713165488640`**（V108/V109/L5 五地清单重建再次改元，listed 被更新为上轮 actual，但产生新 actual 仍未触发 P38-A）
- 根因：V108/V109/L5 五地清单重建批次改动了 `gate_fusion_v4.json` 内容，但未跑 P38-A 批次重建 SHA256SUMS 台账，导致 A12 复算阻断。
- daily_gate.json 仍为 stale PASS 快照（passed=34 total=34 verdict=PASS doc_version=0.9.3），与实跑 RED 矛盾——v3_gate 在 A12 失败 raise 前已写入 json 或为上次绿时残留，**不可信**。

> 注：闸 2 自 11-30 起持续绿，genome/claims 层无残留断点（FG-V3 重钉 genome + V104 重钉 claims 均已闭环）。阻断**仅**在 A12 SUMS 层。

---

## 阻断待办

- **[阻断] 闸 1 A12**：跑 P38-A 批次重建 SHA256SUMS，使 `gate_fusion_v4.json`（actual=`713165488640`）回写台账，重跑 v3_gate 确认 PASS（预期 34/34）。**修复前不得推进批次。** 修复后即可推进（闸 2 已绿，genome/claims 无残留）。
- **[根因治理] pre-commit/CI 钩子强制重建（16 轮未落地，强烈建议本轮上线）**：凡触碰 `spec.py` / `DOC_VERSION` / `gate_fusion_v4.json` / `asset_census.json` / `README` / 清单 / claim 源，强制触发 P38-A + genome spec_sha256 重钉 + claims source_sha16/verified_at 重钉。

---

## 非阻断待办（沿用）

- `eda_pipeline.py:69/143/144` 改 with（ivsa G6 仍 3 条 ResourceWarning）
- `test_v12_v17_integration.py:203` 改 with
- `daily_gate.json` doc_version 字段陈旧（=0.9.3，实际以 VERSION 锁为准）
- digest 台账口径（`38adbb82332911b7` 二十轮稳定，建议正式纳为合法 digest）
- FileNotFoundError nope.json（v75_claims 路径 negative-case 打印，建议核查静默）

---

## 规模演进对比

| 维度 | 12-06 | 12-07 | 变化 |
|---|---|---|---|
| holoaeon unittest | 2471 | 2525 | +54 |
| holoaeon redline 文件 | 164 | 167 | +3 |
| holoaeon HEAD | c08116b V107 | 4f903c8 L5 | V108/V109/L5 执行 |
| ivsa HEAD | 5fad59bb | 5fad59bb | 未变 |
| A12 状态 | RED | RED | 阻断未修复（actual 漂移 c9172de52101→713165488640） |
| digest (G2流) | 38adbb82332911b7 | 38adbb82332911b7 | 持平（二十轮稳定） |
