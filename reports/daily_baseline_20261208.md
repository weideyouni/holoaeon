# 每日基线 7 闸 · 2026-12-08

> 执行时间：2026-12-08 09:04 +0800（自动化触发）

## 结论

**7/7 全绿 → 今日基线 OK，可推进批次。**

**重大进展：连续 8 轮 RED（11-30 / 12-01 / 12-02 / 12-04×2 / 12-05 / 12-06 / 12-07）的闸 1 A12 SHA256SUMS「改元不重建」阻断已由 V110 关闭。** V110（HEAD `b9d5ac6`）执行「SHA256SUMS 与 gate_fusion_v4 复算同步，五地清单重建 drift=[]（169 repo / 28 package）」，gate_fusion_v4.json 复算一致，A12 PASS，daily_gate.json 与实跑一致（不再 stale）。

## 各闸明细（退出码均 0）

| 闸 | 项目 | 工具 | 退出码 | 结果 |
|----|------|------|--------|------|
| 1 | holoaeon | v3_gate.py | 0 | **34/34 PASS**（passed=34 total=34 verdict=PASS failed=[]，A12 复算一致，阻断已修复） |
| 2 | holoaeon | unittest | 0 | 三段全 OK：35 + 37 + 2525 = **2597 tests**（主段 73.950s，与 12-07 持平） |
| 3 | holoaeon | verify_skill_matrix.py | 0 | selftest 17/17；digest 双口径 runtime=`9a565741e1f72ab7` / G2流=`38adbb82332911b7`（连续二十一轮稳定 11-17 至 12-08）；order_len=21 mounted=12 core_after=12；F1–F7 全 OK verdict=PASS |
| 4 | holoaeon | redline_scan.py | 0 | 167 文件零违规（与 12-07 持平） |
| 5 | integrative-rehab-vsa | main.py | 0 | G1–G21 **21/21 PASS**，断言 21/21 |
| 6 | integrative-rehab-vsa | unittest | 0 | 16 tests OK（0.883s，3 条 ResourceWarning 非失败） |
| 7 | integrative-rehab-vsa | redline_scan.py | 0 | py=49 e14=24 e13=12 total_hits=56 violations=0 |

## HEAD 状态

- holoaeon：`b9d5ac6 V110 记账入账：11-30~12-07 日账7/日闸7/周账2/月账1 + legion4/mirraeon1/polisaeon1 共 23 件落册；SHA256SUMS 与 gate_fusion_v4 复算同步，五地清单重建 drift=[]（169 repo/28 package）`（12-07 `4f903c8 L5`→`b9d5ac6 V110`）
- integrative-rehab-vsa：`5fad59bb boot 复跑收据刷新 2026-11-29T09:32`（未变）

## A12 阻断修复闭环

| 日期 | gate_fusion_v4.json listed→actual | 状态 |
|------|-----------------------------------|------|
| 11-30 / 12-01 | listed=a9ccd404c076 actual=a9ccd404c076(V104) | RED |
| 12-02 ~ 12-06 | listed=a9ccd404c076 actual=c9172de52101 | RED（部分修复） |
| 12-07 | listed=c9172de52101 actual=713165488640 | RED（V108/L5 改元不重建） |
| **12-08** | **复算一致（drift=[]）** | **GREEN（V110 修复）** |

V110 同步重建 SHA256SUMS 与 gate_fusion_v4 复算，五地清单 drift=[]，A12 自 V104 起连续 8 轮的阻断正式关闭。闸 2 自 11-30 起持续绿，genome（FG-V3 重钉）/ claims（V104 重钉 PHC-2025）层均无残留断点。

## 根因治理状态

A12「改元不重建」跨层累计第 8 次（A12 SUMS ×5 / genome ×2 / claims ×1），本轮已修复但 **pre-commit/CI 钩子强制 P38-A 仍 16 轮未落地**。V110 是事后重建而非钩子前置拦截，下一轮改元若忘记重建仍会回归。强烈建议本轮上线钩子：凡触碰 spec.py / DOC_VERSION / gate_fusion_v4.json / asset_census.json / README / 清单 / claim 源强制触发 P38-A + genome spec_sha256 重钉 + claims source_sha16/verified_at 重钉。

## 待办（非阻断，沿用）

- eda_pipeline.py:69/143/144 改 with（ivsa G6 仍 3 条 ResourceWarning）
- test_v12_v17_integration.py:203 改 with
- daily_gate.json doc_version 字段陈旧（=0.9.3，实际以 VERSION 锁为准）
- digest 台账口径（38adbb82332911b7 二十一轮稳定建议正式纳为合法 digest）
- FileNotFoundError nope.json（v75_claims 路径 negative-case 打印，建议核查静默）
