# 每日基线 7 闸检查 — 2026-11-24 17:28 +0800

## 结论

**7/7 全绿 → 今日基线 OK，可推进批次。**

## 各闸明细（退出码均 0）

| # | 闸 | 项目 | 结果 | EXIT |
|---|---|---|---|---|
| 1 | v3_gate.py | holoaeon | **34/34 PASS**（json→reports/daily_gate.json，SUMS 363 条复算一致，A12 PASS 无回归） | 0 |
| 2 | unittest | holoaeon | **Ran 2415 tests OK (skipped=3) 70.594s**（与 11-23 持平） | 0 |
| 3 | verify_skill_matrix.py | holoaeon | digest=`9a565741e1f72ab7`(runtime) / `38adbb82332911b7`(G2 流口径，双口径并存)；skills=1199，order_len=19，mounted=12，core_after=12；F1–F7 全 OK，verdict=PASS | 0 |
| 4 | redline_scan.py | holoaeon | **160 文件零违规**（与 11-23 持平） | 0 |
| 5 | main.py | integrative-rehab-vsa | **G1–G21 21/21 PASS**，断言 21/21 | 0 |
| 6 | unittest | integrative-rehab-vsa | **16 tests OK 0.762s**（3 条 ResourceWarning 非失败） | 0 |
| 7 | redline_scan.py | integrative-rehab-vsa | py=49 e14=24 e13=12 total_hits=56 violations=0 | 0 |

## 当前 HEAD

- holoaeon：`662b141 MR-V10 A1 修法：DOC 0.9.95→0.9.96（先证红后转绿），claims_gate 面13 以 spec 派生为唯一判据`
  - （11-23 `d749eb3 NA-V1b` → `662b141 MR-V10`，V89-I → NA-V1b → MR-V1~V10 已执行，DOC_VERSION 0.9.89→0.9.96）
- integrative-rehab-vsa：`bda20aa7 MR-V10 终检件：四仓双端回读 + manifest + 锚点自检 + 5of5 判定（VERDICT True）`
  - （11-23 `85ca14f5 PA-V1 收口` → `bda20aa7 MR-V10 终检件`）

## 进展与对比

- 11-23→11-24 间 MR-V1~V10 全线执行（holoaeon 修法 + ivsa 终检件）。MR-V10 为修法与终检件类演进（claims_gate 面13 以 spec 派生为唯一判据 + 四仓双端回读 + manifest + 锚点自检），未触碰 PACK_ORDER 与维度锁，故 skill digest 不变。
- unittest 2415 / redline 160 / digest / ivsa 各闸均与 11-23 完全持平，结构稳定无回归。
- A12 本轮未重现"改元不重建"阻断（第 4 次故障已于 11-21 由 V89-A 修复，连续三轮保持绿）。根因治理（pre-commit/CI 钩子强制 P38-A）仍未落地。
- digest 口径：`38adbb82332911b7` 自 11-17 起连续八轮稳定（11-17 至 11-24，G2 流口径），runtime 口径 `9a565741e1f72ab7` 双值并存，G3 自判非漂移。建议正式纳为合法 digest。

## 待办（非阻断，沿用）

- `eda_pipeline.py:69/143/144` 改 with（ivsa G6 仍 3 条 ResourceWarning）
- `test_v12_v17_integration.py:203` 改 with
- `daily_gate.json` doc_version 字段陈旧（=0.9.3，实际 DOC_VERSION=0.9.96）
- digest 台账口径核查（`38adbb82332911b7` 八轮稳定，建议正式纳为合法 digest）
- A12 改元不重建根因治理（pre-commit/CI 钩子强制 P38-A）
