# 每日基线 7 闸报告 — 2026-12-02

**运行时间**：2026-12-02 09:16+0800（自动定时）
**结论**：**基线红，停工报障。闸 1 红（A12 SHA256SUMS 复算失败），闸 2–7 全绿。**

---

## 7 闸状态总表

| # | 闸 | 项目 | 退出码 | 状态 | 关键数值 |
|---|----|------|--------|------|----------|
| 1 | v3_gate.py | holoaeon | **1** | **RED** | A12 失败：gate_fusion_v4.json listed=`a9ccd404c076` actual=`c9172de52101` |
| 2 | unittest discover | holoaeon | 0 | GREEN | 三段全 OK：35 + 37 + 2471 = **2543 tests**（主段 73.462s）；verdict=PASS，digest=`38adbb82332911b7`，F1–F7 全 OK |
| 3 | verify_skill_matrix.py | holoaeon | 0 | GREEN | selftest 17/17；digest 双口径 runtime=`9a565741e1f72ab7` / G2流=`38adbb82332911b7`（连续十五轮稳定）；order_len=21，mounted=12，F1–F7 全 OK，verdict=PASS |
| 4 | redline_scan.py | holoaeon | 0 | GREEN | **164 文件**零违规（较 12-01 的 162 +2） |
| 5 | main.py | integrative-rehab-vsa | 0 | GREEN | G1–G21 **21/21 PASS**，断言 21/21 |
| 6 | unittest discover | integrative-rehab-vsa | 0 | GREEN | 16 tests OK（0.995s，3 条 ResourceWarning 非失败） |
| 7 | redline_scan.py | integrative-rehab-vsa | 0 | GREEN | py=49 e14=24 e13=12 total_hits=56 violations=0 |

**红闸**：闸 1（A12）。

---

## 闸 1 RED 明细（A12 SHA256SUMS 复算）

```
AssertionError: SHA256SUMS 复算不通过（改元文件后必须先跑批次重建 P38-A；闸只阻断不重建）：
[{'file': 'reports/gate_fusion_v4.json', 'listed': 'a9ccd404c076', 'actual': 'c9172de52101'}]
```

- 本轮仅 **1 处漂移**（gate_fusion_v4.json），较 11-30/12-01 的 2 处减少——`asset_census.json` 漂移已修复。
- gate_fusion_v4.json 值链演变：
  - 12-01：listed=`dccde4c1b3d5` actual=`a9ccd404c076`
  - 12-02：listed=`a9ccd404c076` actual=`c9172de52101`
  - listed 已更新为昨日 actual（工作树内做过部分 P38-A 重建），但 gate_fusion_v4.json 再次被改元，产生新 actual `c9172de52101`，仍漂移。

---

## HEAD 与工作树状态

- **holoaeon HEAD**：`957e340 V104: 方剂速查手册1331x1331插件落地(fangji_speedlook_pack)+SUMS复归441+门禁全绿(v3 34/34, v44 13/13, 五地零漂移, claims PASS)`
  - **与 11-30/12-01 完全相同，HEAD 未变**（连续三轮 RED 同 HEAD）。
  - 提交信息自称"v3 34/34 门禁全绿"，但实跑 RED——**提交后改元未重建，且工作树有未提交的部分修复改动**。
  - `reports/daily_gate.json` 为旧 PASS 记录（passed=34/total=34/verdict=PASS/failed=[]），属 stale，不代表当前实跑结果。
- **integrative-rehab-vsa HEAD**：`5fad59bb boot 复跑收据刷新 2026-11-29T09:32`（与 12-01 相同，未变）。

---

## 对比 12-01

| 指标 | 12-01 | 12-02 | 变化 |
|------|-------|-------|------|
| 结论 | RED（闸1） | RED（闸1） | 连续第 3 轮 RED |
| holoaeon HEAD | 957e340 V104 | 957e340 V104 | 未变 |
| A12 漂移文件数 | 2（asset_census + gate_fusion） | 1（gate_fusion） | asset_census 已修复 |
| gate_fusion_v4 actual | a9ccd404c076 | c9172de52101 | 改元后新值（仍未重建） |
| unittest 总数 | 2516 | 2543 | +27 |
| redline 文件数 | 162 | 164 | +2 |
| verify order_len | 19 | 21 | +2（G3 verdict=PASS 非漂移） |
| digest (G2流) | 38adbb82332911b7 | 38adbb82332911b7 | 稳定（连续十五轮） |
| ivsa 各闸 | 全绿 | 全绿 | 持平 |

---

## 故障演进与根因

- **A12「改元不重建」跨层累计第 7 次重现**（A12 SUMS ×4：11-14/11-16/11-20/11-30-12-02 / genome ×2：11-27/11-28 / claims ×1：11-29）。
- 本轮为 A12 SUMS 第 4 次同型故障，且**连续第 3 天 RED（11-30/12-01/12-02），HEAD 始终未动**。
- 工作树出现"部分修复"痕迹（asset_census 已重建、gate_fusion listed 已更新），但未完成全部重建即又改元，说明 P38-A 重建流程仍无强制钩子，靠手工执行易漏。
- **根因治理仍未落地**：pre-commit/CI 钩子强制 P38-A 自 11-20 提出至今 **12 轮未上线**，故障周期性重现。

---

## 阻断待办

- **[阻断] 闸 1 A12**：跑 P38-A 批次重建 SHA256SUMS，使 `gate_fusion_v4.json`（actual=`c9172de52101`）回写台账，重跑 v3_gate 确认 PASS（预期 34/34）。修复前不得推进批次。修复后即可推进（闸 2 已绿，genome/claims 层无残留断点）。
- **[根因治理] pre-commit/CI 钩子强制重建（12 轮未落地，强烈建议本轮上线）**：凡触碰 spec.py/DOC_VERSION/gate_fusion_v4.json/asset_census.json/README/清单/claim 源强制触发 P38-A + genome spec_sha256 重钉 + claims source_sha16/verified_at 重钉。

## 非阻断待办（沿用）

- eda_pipeline.py:69/143/144 改 with（ivsa G6 仍 3 条 ResourceWarning）
- test_v12_v17_integration.py:203 改 with
- daily_gate.json doc_version 字段陈旧（=0.9.3，实际以 VERSION 锁为准）
- digest 台账口径（`38adbb82332911b7` 连续十五轮稳定 11-17 至 12-02，建议正式纳为合法 digest）
- FileNotFoundError nope.json（v75_claims 路径 negative-case 打印，建议核查静默）
