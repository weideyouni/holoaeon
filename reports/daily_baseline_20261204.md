# 每日基线 7 闸 — 2026-12-04 09:08 +0800（当日复核）

## 结论：基线红，停工报障

**闸 1 红（A12 SHA256SUMS 复算失败），闸 2–7 全绿。**

阻断未修复，HEAD 始终 `957e340 V104` 未动。本轮为当日复核（07:42 首跑已 RED），结果与 07:42 完全一致——同 HEAD、同 1 处漂移、同 actual 值。自 11-30 起连续 RED，HEAD 连续 5 轮未动（11-30 / 12-01 / 12-02 / 12-04×2）。

---

## 7 闸明细

| # | 闸 | 仓库 | 退出码 | 状态 | 关键数据 |
|---|----|------|--------|------|----------|
| 1 | v3_gate.py | holoaeon | **1** | **RED** | A12 失败：`gate_fusion_v4.json` listed=`a9ccd404c076` actual=`c9172de52101`（改元不重建） |
| 2 | unittest | holoaeon | 0 | GREEN | 三段全 OK：35 + 37 + 2471 = **2543 tests**；verdict=PASS digest=`38adbb82332911b7` F1–F7 OK；1× FileNotFoundError nope.json（negative-case 打印，非失败） |
| 3 | verify_skill_matrix.py | holoaeon | 0 | GREEN | digest=`38adbb82332911b7`（G2流，连续十七轮稳定 11-17 至 12-04）/ runtime.digest=`9a565741e1f72ab7`（双口径）；order_len=21；mounted=12 core_after=12；F1–F7 全 OK verdict=PASS |
| 4 | redline_scan.py | holoaeon | 0 | GREEN | 164 文件零违规（与 12-02 持平） |
| 5 | main.py | ivsa | 0 | GREEN | G1–G21 **21/21 PASS**，断言 21/21 |
| 6 | unittest | ivsa | 0 | GREEN | Ran 16 tests OK（0.678s，3 条 ResourceWarning 非失败） |
| 7 | redline_scan.py | ivsa | 0 | GREEN | py=49 e14=24 e13=12 total_hits=56 violations=0 |

---

## 闸 1 RED 根因

- **A12 SHA256SUMS 复算失败**：`reports/gate_fusion_v4.json` 台账 listed=`a9ccd404c076`，实算 actual=`c9172de52101`，漂移未重建。
- **与 07:42 / 12-02 完全相同**：同 1 处漂移文件、同 actual 值。V104 落地方剂速查手册批次时改动了 gate_fusion_v4.json 但未跑 P38-A 批次重建 SHA256SUMS。
- **daily_gate.json 为 stale PASS 记录**：json 内 passed=34/total=34/verdict=PASS/failed=[]，但实跑 v3_gate.py exit=1 RED。提交信息自称"v3 34/34 门禁全绿"与实跑不符——json 是上次成功运行的陈旧快照，非本次实跑结果。
- **A12「改元不重建」跨层累计第 7 次**（A12 SUMS ×4 / genome ×2 / claims ×1），本轮为 A12 第 4 次，连续 5 轮 RED 同 HEAD。

---

## HEAD 与工作树

- holoaeon HEAD：`957e340 V104: 方剂速查手册1331x1331插件落地(fangji_speedlook_pack)+SUMS复归441+门禁全绿(v3 34/34, v44 13/13, 五地零漂移, claims PASS)`
  - 与 11-30 / 12-01 / 12-02 / 12-04(07:42) 相同，连续 5 轮未变，阻断未修复未推进。
- ivsa HEAD：`5fad59bb boot 复跑收据刷新 2026-11-29T09:32`
  - 与 12-01 / 12-02 / 12-04(07:42) 相同，未变。

---

## 阻断待办

- **[阻断] 闸 1 A12**：跑 P38-A 批次重建 SHA256SUMS，使 `gate_fusion_v4.json`(actual=`c9172de52101`) 回写台账，重跑 v3_gate 确认 PASS（预期 34/34）。**修复前不得推进批次。** 修复后即可推进（闸 2 已绿，genome/claims 无残留断点）。
- **[根因治理] pre-commit/CI 钩子强制重建**（13 轮未落地，强烈建议本轮上线）：凡触碰 `spec.py` / `DOC_VERSION` / `gate_fusion_v4.json` / `asset_census.json` / `README` / 清单 / claim 源 → 强制触发 P38-A SHA256SUMS 重建 + genome spec_sha256 重钉 + claims source_sha16/verified_at 重钉。

---

## 非阻断待办（沿用）

- `eda_pipeline.py:69/143/144` 改 with（ivsa G6 仍 3 条 ResourceWarning）
- `test_v12_v17_integration.py:203` 改 with
- `daily_gate.json` doc_version 字段陈旧（=0.9.3，实际以 VERSION 锁为准）
- digest 台账口径：`38adbb82332911b7` 连续十七轮稳定（11-17 至 12-04），建议正式纳为合法 digest
- FileNotFoundError nope.json（v75_claims 路径 negative-case 打印，建议核查静默）

---

## 趋势对比

| 维度 | 12-02 | 12-04(07:42) | 12-04(09:08) | 变化 |
|------|-------|--------------|--------------|------|
| 结论 | RED（闸1） | RED（闸1） | RED（闸1） | 持平，阻断未修复 |
| A12 漂移 | gate_fusion_v4 (a9ccd404c076→c9172de52101) | 同 | 同 | 完全相同 |
| holoaeon unittest | 2543 | 2543 | 2543 (verdict PASS) | 持平 |
| holoaeon redline | 164 | 164 | 164 | 持平 |
| digest (G2流) | 38adbb82332911b7 | 38adbb82332911b7 | 38adbb82332911b7 | 持平（十七轮稳定） |
| ivsa 各闸 | 21/21 · 16 · 0 | 21/21 · 16 · 0 | 21/21 · 16 · 0 | 持平 |
| HEAD | 957e340 V104 | 957e340 V104 | 957e340 V104 | 未变 |
