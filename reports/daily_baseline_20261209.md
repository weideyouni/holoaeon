# 每日基线 7 闸检查 — 2026-12-09 09:11 +0800

## 结论

**7/7 全绿 → 今日基线 OK，可推进批次。**

连续 2 轮 GREEN（12-08 / 12-09），A12 阻断自 V110（12-08）关闭后保持绿，未重现"改元不重建"故障。

## 各闸退出码

| # | 闸 | 项目 | 退出码 | 结果 |
|---|----|------|--------|------|
| 1 | v3_gate.py | holoaeon | 0 | 34/34 PASS |
| 2 | unittest | holoaeon | 0 | 2525 + 37 = 2562+ OK |
| 3 | verify_skill_matrix.py | holoaeon | 0 | digest 稳定，F1–F7 全 OK |
| 4 | redline_scan.py | holoaeon | 0 | 167 文件零违规 |
| 5 | main.py | integrative-rehab-vsa | 0 | G1–G21 21/21 PASS |
| 6 | unittest | integrative-rehab-vsa | 0 | 16 tests OK |
| 7 | redline_scan.py | integrative-rehab-vsa | 0 | py=49 violations=0 |

## 各闸明细

### 闸 1 · holoaeon v3_gate.py — EXIT=0
- passed=34 / total=34 / verdict=PASS / failed=[]
- json 已写 `reports/daily_gate.json`，与实跑一致（非 stale 快照）
- A12（SHA256SUMS 复算）PASS —— gate_fusion_v4.json 复算一致，V110（12-08）重建台账后连续 2 轮保持绿，未重现"改元不重建"
- A12.1 零依赖未破；A13.1 ci.yml↔ci_preflight 双向对齐（ci_steps=16/claimed=16）；A14.1 恒真判据金哨 drift=[] actual=expected=e69a8ce5b6d9c8df
- doc_version 字段=0.9.3（陈旧，实际以 VERSION 锁为准，已知非阻断）

### 闸 2 · holoaeon unittest — EXIT=0
- 主段 Ran 2525 tests OK (68.188s, skipped=3) + 子段 Ran 37 tests OK (1.553s)
- verdict: PASS | digest: 38adbb82332911b7
- F1_base_readonly_equal OK / F2_bridge_rerun_equal OK / F3_attribution_traceable OK / F4_vacuum_registered OK / F5_deterministic_digest OK / F6_totals_consistent OK / F7_self_digest OK
- 1× FileNotFoundError nope.json（Temp\v75_claims_… 路径，negative-case 打印，非失败）

### 闸 3 · holoaeon verify_skill_matrix.py — EXIT=0
- digest 双口径：G2流=`38adbb82332911b7`（连续**二十二轮**稳定 11-17 至 12-09）/ runtime=`9a565741e1f72ab7`
- mounted=12 / core_skills_before=0 / core_skills_after=12
- F1–F7 全 OK，verdict=PASS

### 闸 4 · holoaeon redline_scan.py — EXIT=0
- 扫描文件数 167（与 12-08 持平）
- 结果：干净（零违规）

### 闸 5 · integrative-rehab-vsa main.py — EXIT=0
- G1–G21 全 PASS（21/21），断言 21/21 通过
- 红线声明：零诊疗零剂量/急症转120、仿真≠证明/不代决策/碳基终裁、经络穴位气血仅隐喻、VHDL 仅软件参考仿真未上板

### 闸 6 · integrative-rehab-vsa unittest — EXIT=0
- Ran 16 tests in 0.806s — OK
- 3 条 ResourceWarning（eda_pipeline.py:69/143/144 open().read() 未用 with，已知非阻断）

### 闸 7 · integrative-rehab-vsa redline_scan.py — EXIT=0
- py=49 e14=24 e13=12 total_hits=56 safe_zone=56 violations=0
- 第六机制红线合规：不调用 GHDL/Vivado/Quartus/yosys、不上板不烧录、不联网不开端口、临床零诊疗/E13 零剂量/E14 急症熔断

## HEAD 状态

- holoaeon：`b9d5ac6 V110 记账入账：11-30~12-07 日账7/日闸7/周账2/月账1 + legion4/mirraeon1/polisaeon1 共 23 件落册；SHA256SUMS 与 gate_fusion_v4 复算同步，五地清单重建 drift=[]（169 repo/28 package）`（与 12-08 相同，连续 2 轮未变）
- integrative-rehab-vsa：`5fad59bb boot 复跑收据刷新 2026-11-29T09:32`（未变）

## 对比 12-08

- 全部 7 闸数值与 12-08 完全持平：unittest 2525+37 / redline 167 / digest 双口径 / ivsa 21+16+56 均不变
- HEAD 两项目均未动（b9d5ac6 / 5fad59bb），结构稳定无回归
- A12 SUMS 复算连续 2 轮绿（V110 重建台账后未再改元漂移）

## 待办（非阻断，沿用）

- eda_pipeline.py:69/143/144 open().read() 改 with（ivsa 闸 6 仍 3 条 ResourceWarning）
- test_v12_v17_integration.py:203 open().read() 改 with（holoaeon unittest 内）
- daily_gate.json doc_version 字段陈旧（=0.9.3，实际以 VERSION 锁为准）
- digest 台账口径（38adbb82332911b7 连续二十二轮稳定，建议正式纳为合法 digest）
- FileNotFoundError nope.json（v75_claims 路径 negative-case 打印，建议核查静默）
- **根因治理仍未落地**：pre-commit/CI 钩子强制 P38-A 自 11-20 提出至今 18 轮未上线。V110 是事后重建而非钩子前置拦截，下一轮改元若忘记重建仍会回归。建议上线钩子：凡触碰 spec.py/DOC_VERSION/gate_fusion_v4.json/asset_census.json/README/清单/claim 源强制触发 P38-A + genome spec_sha256 重钉 + claims source_sha16/verified_at 重钉。
