# 每日基线 7 闸检查 — 2026-12-01

**执行时间**：2026-12-01 09:18–09:19 +0800
**结论**：**基线红，停工报障。闸 1 红（A12 SHA256SUMS 复算失败），闸 2–7 全绿。**

---

## 7 闸退出码总表

| 闸 | 项目 | 脚本 | EXIT | 状态 |
|----|------|------|------|------|
| 1 | holoaeon | v3_gate.py | **1** | **RED** |
| 2 | holoaeon | unittest discover | 0 | GREEN |
| 3 | holoaeon | verify_skill_matrix.py | 0 | GREEN |
| 4 | holoaeon | redline_scan.py | 0 | GREEN |
| 5 | ivsa | main.py | 0 | GREEN |
| 6 | ivsa | unittest discover | 0 | GREEN |
| 7 | ivsa | redline_scan.py | 0 | GREEN |

---

## 各闸明细

### 闸 1 — holoaeon v3_gate.py（RED）

**EXIT=1**，A12 SHA256SUMS 复算失败，2 处漂移（与 11-30 完全相同）：

| 文件 | listed（台账） | actual（实测） |
|------|---------------|---------------|
| `reports/asset_census.json` | `1b696b3469a4` | `32ebeac6cfa9` |
| `reports/gate_fusion_v4.json` | `dccde4c1b3d5` | `a9ccd404c076` |

报错原文：
```
AssertionError: SHA256SUMS 复算不通过（改元文件后必须先跑批次重建 P38-A；闸只阻断不重建）：
[{'file': 'reports/asset_census.json', 'listed': '1b696b3469a4', 'actual': '32ebeac6cfa9'},
 {'file': 'reports/gate_fusion_v4.json', 'listed': 'dccde4c1b3d5', 'actual': 'a9ccd404c076'}]
```

### 闸 2 — holoaeon unittest（GREEN）

**EXIT=0**，三段全 OK：35 + 37 + 2444 = **2516 tests**（主段较 11-26 的 2415 +29），70.528s。
- verify_skill_matrix 内嵌测试输出：`verdict: PASS | digest: 38adbb82332911b7`，F1–F7 全 OK。
- claims/registry 层已修复（11-27/28/29 RED → 11-30 GREEN → 12-01 持续 GREEN）。

### 闸 3 — holoaeon verify_skill_matrix.py（GREEN）

**EXIT=0**
- digest = `38adbb82332911b7`（连续十四轮稳定，11-17 至 12-01）
- mounted = 12，core_skills_after = 12
- F1–F7 全 OK，verdict = PASS

### 闸 4 — holoaeon redline_scan.py（GREEN）

**EXIT=0**，162 文件零违规（与 11-30 持平）。

### 闸 5 — ivsa main.py（GREEN）

**EXIT=0**，G1–G21 21/21 PASS，断言 21/21 通过。

### 闸 6 — ivsa unittest（GREEN）

**EXIT=0**，Ran 16 tests in 0.822s OK（3 条 ResourceWarning 非失败，沿用已知）。

### 闸 7 — ivsa redline_scan.py（GREEN）

**EXIT=0**，py=49 e14=24 e13=12 total_hits=56 violations=0。

---

## HEAD 快照

| 项目 | HEAD | 较上轮 |
|------|------|--------|
| holoaeon | `957e340 V104: 方剂速查手册1331x1331插件落地...` | 与 11-30 相同（阻断未修复，未推进） |
| ivsa | `5fad59bb boot 复跑收据刷新 2026-11-29T09:32` | 11-29 `5c24da4c` → `5fad59bb` |

---

## 阻断分析

### A12 SHA256SUMS「改元不重建」第 5 次重现（跨层累计第 6 次）

本轮 A12 漂移与 11-30 **完全相同**（同一 HEAD `957e340`，同一两处漂移文件，同一 actual 值）：

| 轮次 | 漂移文件 | actual 值 | 根因 | 修复 |
|------|---------|-----------|------|------|
| 11-14 | gate_fusion_v4.json | 19d157b6d2c8 | V79 改元不重建 | V84 重建 PASS |
| 11-16 | gate_fusion_v4.json | e9b4a97b3dd5 | README 改元不重建 | V85 重建 PASS |
| 11-20 | gate_fusion_v4.json | dccde4c1b3d5 | PA-V1-REMOTE 改元不重建 | V89-A 重建 PASS |
| 11-27 | genome_dna.json | — | FG-V1 spec.py 改元不重钉 | FG-V3 重钉 PASS |
| 11-29 | claims PHC-2025 | — | 改源不重钉 source_sha16 | V104 重钉 PASS |
| **11-30** | asset_census.json + gate_fusion_v4.json | 32ebeac6cfa9 / a9ccd404c076 | V104 落地方剂速查手册改元不重建 | **未修复** |
| **12-01** | 同 11-30 | 同 11-30 | HEAD 未变，阻断延续 | **未修复** |

**根因治理仍未落地**：pre-commit/CI 钩子强制 P38-A 自 11-20 提出至今 **11 轮未上线**，故障周期性重现。

---

## 阻断待办

- **[阻断] 闸 1 A12**：跑 P38-A 批次重建 SHA256SUMS，使 `asset_census.json`(actual=`32ebeac6cfa9`) + `gate_fusion_v4.json`(actual=`a9ccd404c076`) 回写台账，重跑 v3_gate 确认 PASS（预期 34/34）。修复前不得推进批次。修复后即可推进（闸 2 已绿，genome/claims 无残留）。
- **[根因治理] pre-commit/CI 钩子强制重建（11 轮未落地，强烈建议本轮上线）**：凡触碰 `spec.py`/`DOC_VERSION`/`gate_fusion_v4.json`/`asset_census.json`/`README`/清单/claim 源强制触发 P38-A + genome spec_sha256 重钉 + claims source_sha16/verified_at 重钉。

## 非阻断待办（沿用）

- `eda_pipeline.py:69/143/144` 改 with（ivsa G6 仍 3 条 ResourceWarning）
- `test_v12_v17_integration.py:203` 改 with
- `daily_gate.json` doc_version 字段陈旧（=0.9.3，实际以 VERSION 锁为准）
- digest 台账口径（`38adbb82332911b7` 十四轮稳定，建议正式纳为合法 digest）
- `FileNotFoundError nope.json`（v75_claims 路径 negative-case 打印，建议核查静默）
