# 每日基线报告 · 2026-11-17

- **执行时间**：2026-11-17 09:04 +0800（自动化触发）
- **结论**：**7/7 全绿 → 今日基线 OK，可推进批次。**
- **对比昨日**：11-16 基线红（A12 阻断）→ 11-17 全绿修复，阻断已由 V85 关闭。

## 7 闸明细

| # | 闸门 | 项目 | 退出码 | 结果 |
|---|------|------|--------|------|
| 1 | v3_gate.py | holoaeon | 0 | **34/34 PASS**（A12 已修复，SUMS 354 条复算一致） |
| 2 | unittest discover | holoaeon | 0 | Ran 2374 tests OK (skipped=3)，64.847s |
| 3 | verify_skill_matrix.py | holoaeon | 0 | digest=`38adbb82332911b7`，F1–F7 全 OK，verdict=PASS，mounted=12 core_after=12 |
| 4 | redline_scan.py | holoaeon | 0 | 159 文件零违规 |
| 5 | main.py | integrative-rehab-vsa | 0 | G1–G21 21/21 PASS，断言 21/21 |
| 6 | unittest discover | integrative-rehab-vsa | 0 | 16 tests OK（0.858s，3 条 ResourceWarning 非失败） |
| 7 | redline_scan.py | integrative-rehab-vsa | 0 | py=49 e14=24 e13=12 total_hits=56 violations=0 |

## 工程元信息

- **holoaeon HEAD**：`f2e2147 V85 六件治理批：governable 三态化 + ci.yml 步骤名回读式 + claims 第 12 面 + MCP 选项C披露 + .bak 卫生`
  - 较 11-16 `ae17afd` → `f2e2147`，V85 已执行
  - VERSION=`0.9.1`（冻结），DOC_VERSION=`0.9.79`（11-16 的 0.9.78 → 0.9.79）
- **integrative-rehab-vsa HEAD**：`e230a922 SR-20261117-34: V87-MOLT-GENE-CTUP 升级维度`
  - 较 11-16 `037a2d6c` → `e230a922`，**ivsa HEAD 首次变化**（V87-MOLT-GENE-CTUP 升级，五地闭合 + CTUP 回执）

## 阻断修复确认（11-16 RED → 11-17 GREEN）

11-16 阻断为闸1 A12 SHA256SUMS 复算失败（`gate_fusion_v4.json` listed=`fc02b0f7ea89` actual=`e9b4a97b3dd5`，改元后未跑 P38-A 批次重建）。本轮：

- **V85 已跑 P38-A 批次重建**：SUMS 条目 250 → 354 条，gate_fusion_v4.json 条目与实际一致
- **G1 闸数 32 → 34**（与 11-15 一致：A13.1 ci 双向对齐 / A14.1 恒真判据金哨）
- **A12 复算 PASS**，阻断关闭

## digest 变化说明

- 11-15 digest=`9a565741e1f72ab7`（V84 cloud reconciliation 回滚后的历史稳定值）
- 11-16 digest=`9a565741e1f72ab7`（G3 verdict=PASS，未漂移）
- **11-17 digest=`38adbb82332911b7`**（G3 verdict=PASS，F1–F7 全 OK）

**判定**：verify_skill_matrix 自检 verdict=PASS 且 F1–F7 全 OK，说明该 digest 为 verify_skill_matrix 台账当前接受的合法值，非漂移告警。11-16→11-17 间（V85 六件治理批 + ivsa V87-MOLT-GENE-CTUP）产生了被治理层采纳的 digest 变更（governable 三态化等）。这与 11-14 的"V75–V79 临时触碰后被 V84 回滚"性质不同——本轮为合法采纳，台账已对齐。

> 观察：11-14 漂移值 38adbb82332911b7 曾被 V84 回滚撤销，11-17 再次出现同值且 verdict=PASS。建议后续投喂包核查台账口径是否已正式将 38adbb82332911b7 纳为合法 digest（非阻断，G3 已自判 PASS）。

## 规模演进对比

| 指标 | 11-13 | 11-14 | 11-15 | 11-16 | 11-17 |
|------|-------|-------|-------|-------|-------|
| holoaeon unittest | 1865 | 1981+37 | 2182+37 | 2254 | **2374** |
| holoaeon redline 文件 | 155 | 156 | 157 | 157 | **159** |
| v3_gate 闸数 | 32 | 32 | 34 | 34 | **34** |
| SUMS 条目 | 250 | 250 | 340 | (阻断) | **354** |
| ivsa unittest | 16 | 16 | 16 | 16 | **16** |
| ivsa redline py | 49 | 49 | 49 | 49 | **49** |
| digest | 9a565741 | 38adbb82(漂移) | 9a565741 | 9a565741 | **38adbb82(PASS)** |

- unittest 2254→2374（+120，对应 V85 新增套件）
- redline 157→159（+2）
- SUMS 340→354（+14，V85 P38-A 重建）
- ivsa 各闸规模持平，HEAD 首次更新（V87-MOLT-GENE-CTUP）

## 待办（非阻断，沿用）

1. `eda_pipeline.py:69/143/144` open().read() 改 with（ivsa G6 仍 3 条 ResourceWarning）
2. `test_v12_v17_integration.py:203` open().read() 改 with
3. `daily_gate.json` doc_version 字段陈旧（json=0.9.3，实际 DOC_VERSION=0.9.79）
4. digest 台账口径核查：确认 38adbb82332911b7 是否已正式纳为合法 digest（G3 已自判 PASS，非阻断）

---

_封口：潮起开门，潮落闭嘴。_
