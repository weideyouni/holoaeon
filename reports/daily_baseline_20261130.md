# 每日基线 7 闸报告 — 2026-11-30

**结论：基线红，停工报障。闸 1 红（A12 SHA256SUMS 复算失败），闸 2–7 全绿。**

- 触发时间：2026-11-30 09:17 +0800（automation 0cc19816）
- 当前 HEAD：holoaeon `957e340 V104: 方剂速查手册1331x1331插件落地(fangji_speedlook_pack)+SUMS复归441+门禁全绿(v3 34/34, v44 13/13, 五地零漂移, claims PASS)`

> 注：HEAD 提交信息自称"v3 34/34 门禁全绿"，但实跑闸 1 为 RED——提交后有改元（asset_census.json + gate_fusion_v4.json）未跑 P38-A 批次重建，导致台账漂移。属典型"改元不重建"。

## 7 闸退出码汇总

| 闸 | 项目 / 脚本 | 退出码 | 状态 | 备注 |
|----|-------------|--------|------|------|
| 1 | holoaeon `v3_gate.py` | **1** | **RED** | A12 失败：2 处改元不重建 |
| 2 | holoaeon `unittest` | 0 | GREEN | PASS（claims 层已修复，11-29 RED→11-30 GREEN） |
| 3 | holoaeon `verify_skill_matrix.py` | 0 | GREEN | digest=`38adbb82332911b7`（十三轮稳定），F1–F7 全 OK，verdict=PASS |
| 4 | holoaeon `redline_scan.py` | 0 | GREEN | 162 文件零违规（较 11-26 的 160 +2） |
| 5 | ivsa `main.py` | 0 | GREEN | G1–G21 21/21 PASS，断言 21/21 |
| 6 | ivsa `unittest` | 0 | GREEN | 16 tests OK（0.687s，3 条 ResourceWarning 非失败） |
| 7 | ivsa `redline_scan.py` | 0 | GREEN | py=49 e14=24 e13=12 total_hits=56 violations=0 |

## 闸 1 RED 明细（A12 SHA256SUMS 复算失败）

```
AssertionError: SHA256SUMS 复算不通过（改元文件后必须先跑批次重建 P38-A；闸只阻断不重建）：
[{'file': 'reports/asset_census.json',  'listed': '1b696b3469a4', 'actual': '32ebeac6cfa9'},
 {'file': 'reports/gate_fusion_v4.json','listed': 'dccde4c1b3d5', 'actual': 'a9ccd404c076'}]
```

- `reports/asset_census.json`：listed=`1b696b3469a4` → actual=`32ebeac6cfa9`（**本轮新增漂移文件**，历史 A12 故障从未涉及此文件）
- `reports/gate_fusion_v4.json`：listed=`dccde4c1b3d5` → actual=`a9ccd404c076`
  - 值链追踪：11-20 actual=`dccde4c1b3d5` → V89-A 修复后将 `dccde4c1b3d5` 写入 listed → 本轮改元后 actual 漂移至 `a9ccd404c076`

## 根因

**A12 "改元不重建"第 5 次重现**（跨层累计第 6 次）。

历史故障链：
| 日期 | 层 | actual 值 | 修复 |
|------|-----|-----------|------|
| 11-14 | A12 SUMS | 19d157b6d2c8 | V84 |
| 11-16 | A12 SUMS | e9b4a97b3dd5 | V85 |
| 11-20 | A12 SUMS | dccde4c1b3d5 | V89-A |
| 11-27 | genome/dna spec_sha256 | — | FG-V3 |
| 11-28 | genome/dna spec_sha256 | — | FG-V3 |
| 11-29 | claims PHC-2025 source_sha16 | 08c5fffdd26e0d4b | V104（本轮已转绿） |
| **11-30** | **A12 SUMS（asset_census + gate_fusion）** | **32ebeac6cfa9 / a9ccd404c076** | **未修复** |

本轮特点：
1. 闸 2 claims 层阻断已关闭（V104 修复 PHC-2025 source_sha16 漂移，11-27/28/29 连续三轮 RED → 11-30 GREEN），是正向进展。
2. 但 A12 SUMS 层"改元不重建"回归——且首次出现 `asset_census.json` 漂移（历史仅 gate_fusion_v4.json），说明 V104 落地方剂速查手册批次时改动了 asset_census/gate_fusion 但未触发 P38-A 重建。
3. 根因治理（pre-commit/CI 钩子强制 P38-A）自 11-20 提出至今 10 轮未落地，故障持续周期性重现。

## 阻断待办

- [阻断] **闸 1 A12 修复**：跑 P38-A 批次重建 SHA256SUMS，使以下两处 actual 回写台账，重跑 `v3_gate` 确认 PASS（预期 34/34）：
  - `reports/asset_census.json`：actual `32ebeac6cfa9` 回写
  - `reports/gate_fusion_v4.json`：actual `a9ccd404c076` 回写
  - 修复前不得推进批次。
- [根因治理] **pre-commit/CI 钩子强制重建**（10 轮未落地，强烈建议本轮强制上线）：凡触碰 `spec.py`/`DOC_VERSION`/`gate_fusion_v4.json`/`asset_census.json`/`README`/`清单`/`claim 源` 强制触发 P38-A SHA256SUMS 重建 + genome_dna.json spec_sha256 重钉 + claims source_sha16/verified_at 重钉。

## 非阻断待办（沿用）

- `ivsa/eda_pipeline.py:69/143/144` open().read() 改 with（ivsa G6 仍 3 条 ResourceWarning）
- `holoaeon tests/test_v12_v17_integration.py:203` 改 with
- `daily_gate.json` doc_version 字段陈旧（=0.9.3，实际以 VERSION 锁为准）
- digest 台账口径：`38adbb82332911b7` 连续十三轮稳定（11-17 至 11-30），建议正式纳为合法 digest
- `FileNotFoundError nope.json`（Temp\v75_claims_... 路径，negative-case 打印，建议核查静默）

## 对比 11-29

| 维度 | 11-29 | 11-30 | 变化 |
|------|-------|-------|------|
| 闸 1 v3_gate | GREEN 34/34 | **RED**（A12） | 回归（改元不重建） |
| 闸 2 unittest | RED（5 FAIL+1 ERROR） | GREEN | **修复**（claims PHC-2025 已重钉） |
| 闸 3 digest | 38adbb82332911b7 | 38adbb82332911b7 | 持平（十三轮稳定） |
| 闸 4 redline | 160 文件 | 162 文件 | +2 |
| 闸 5–7 ivsa | 全绿 | 全绿 | 持平 |
| HEAD | 6e0a493 FG-V3 | 957e340 V104 | +多批（FG-V3→…→V104） |

**一句话**：claims 层阻断已清，A12 SUMS 阻断回归且新增 asset_census 漂移文件；根因治理（CI 钩子）10 轮未落地，故障仍周期性重现。修复闸 1 后即可推进批次（闸 2 已绿，genome/claims 均无残留断点）。
