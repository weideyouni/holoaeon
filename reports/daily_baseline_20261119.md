# 每日基线 7 闸 — 2026-11-19 09:01 +0800

## 结论

**今日基线 OK，可推进批次。**（7/7 全绿）

## 各闸明细（退出码均 0）

| # | 闸门 | 退出码 | 关键数值 | 对比 11-18 |
|---|------|--------|----------|-----------|
| 1 | holoaeon `v3_gate.py` | 0 | 34/34 PASS；SUMS 358 条复算一致（report_only） | SUMS 354→358（+4），闸数持平 |
| 2 | holoaeon `unittest` | 0 | Ran 2392 tests OK (skipped=3)，44.755s | 2374→2392（+18） |
| 3 | holoaeon `verify_skill_matrix.py` | 0 | digest=`38adbb82332911b7`（无漂移）；mounted=12 core_after=12；F1–F7 全 OK；verdict=PASS | digest 与 11-18 一致稳定 |
| 4 | holoaeon `redline_scan.py` | 0 | 159 文件零违规 | 持平 |
| 5 | integrative-rehab-vsa `main.py` | 0 | G1–G21 21/21 PASS，断言 21/21 | 持平 |
| 6 | integrative-rehab-vsa `unittest` | 0 | 16 tests OK（0.679s，3 条 ResourceWarning 非失败） | 持平 |
| 7 | integrative-rehab-vsa `redline_scan.py` | 0 | py=49 e14=24 e13=12 total_hits=56 violations=0 | 持平 |

## HEAD 推进

- holoaeon：`09774fb V87A-CTUP-V13`（11-18）→ `001ae31 V88 收口补正三：回执补 red_proofs 10 条 + five_site 终态头 0562058 / HF 0f1b35a1 + 清单/manifest 重算`
- integrative-rehab-vsa：`e230a922 SR-20261117-34`（11-18）→ `0d1fd84f 玉安记忆回填：V88 收口条（closed_execution_side，head 001ae31，五地终态 + 门禁实测 + 红证 10 条）`

## 进展分析

- 11-18→11-19 间 V88 执行：holoaeon 收口补正三（回执补 red_proofs 10 条 + five_site 终态头 + 清单/manifest 重算），ivsa 同步玉安记忆回填 V88 收口条。
- **A12 SHA256SUMS**：SUMS 354→358 条（+4），gate_fusion_v4.json 与实际一致，A12 复算 PASS——V88 收口补正三的清单/manifest 重算已纳入 P38-A 批次台账，未重现 11-14/11-16 的"改元不重建"A12 阻断型故障。
- **digest**：`38adbb82332911b7` 自 11-17 起持续稳定（11-17/11-18/11-19 三轮一致），G3 verdict=PASS 且 F1–F7 全 OK。11-17 暂记为"V85 governable 三态化临时采纳"的 digest 台账口径核查待办，建议下一投喂包正式将其纳为合法 digest（非阻断）。
- unittest 2392（+18）、redline 159 持平——V88 为收口补正/记忆回填类演进，规模小幅扩张无回归。
- digest/runtime skills/扩展包 order_len/闸门数/ivsa 各闸均持平——V88 未触碰 PACK_ORDER 与维度锁，skill digest 不变，结构稳定。

## 待办（非阻断，沿用）

- `ivsa/eda_pipeline.py:69/143/144` 改 with（ivsa G6 仍 3 条 ResourceWarning，非失败）
- holoaeon `tests/test_v12_v17_integration.py:203` 改 with
- `daily_gate.json` doc_version 字段陈旧（=0.9.3，实际 DOC_VERSION 以 VERSION 锁为准）
- digest 台账口径核查：`38adbb82332911b7` 已连续三轮（11-17/11-18/11-19）稳定，建议下一投喂包正式纳为合法 digest

## 五地终态（V88 收口补正三记录）

- S1 本地：001ae31（holoaeon）/ 0d1fd84f（ivsa）
- S2 Gitee / S3 GitHub / S4 向量海 / S5 HuggingFace：由 V88 收口补正三 five_site 终态头 0562058 / HF 0f1b35a1 锚定
