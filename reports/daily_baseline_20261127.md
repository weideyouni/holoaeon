# 每日基线 7 闸检查 — 2026-11-27

- **执行时间**：2026-11-27 09:01 +0800（定时自动化触发）
- **结论**：🔴 **基线红，停工报障。闸 2 红（holoaeon unittest 6 failures），其余 6 闸全绿。**

---

## 7 闸总览

| # | 闸名 | 项目 | 退出码 | 状态 | 关键数值 |
|---|------|------|--------|------|----------|
| 1 | v3_gate.py | holoaeon | 0 | 🟢 | 34/34 PASS，SUMS 363 条复算一致，A12 PASS |
| 2 | unittest | holoaeon | **1** | 🔴 | **6 failures** (skipped=3)，2415 tests，70.634s |
| 3 | verify_skill_matrix.py | holoaeon | 0 | 🟢 | digest=38adbb82332911b7（十轮稳定），F1–F7 全 OK，verdict=PASS |
| 4 | redline_scan.py | holoaeon | 0 | 🟢 | 160 文件零违规 |
| 5 | main.py | ivsa | 0 | 🟢 | G1–G21 21/21 PASS，断言 21/21 |
| 6 | unittest | ivsa | 0 | 🟢 | 16 tests OK（0.853s，3 条 ResourceWarning 非失败） |
| 7 | redline_scan.py | ivsa | 0 | 🟢 | py=49 e14=24 e13=12 total_hits=56 violations=0 |

---

## 闸 2 失败详情（6 failures）

### 失败清单

| # | 测试 | 错误 |
|---|------|------|
| 1 | `test_spec_sha256_matches_dna_master` | `'3140b5c1...' != 'aff78e54...'` — spec.py 实际 SHA256 ≠ genome_dna.json 记录值 |
| 2 | `test_06_baseline_green` | `'FAIL' != 'PASS'` — baseline 检查读到 spec sha 不一致 → FAIL |
| 3 | `test_real_repo_pass` | `'FAIL' != 'PASS'` — registry 覆盖依赖 spec sha 一致性 |
| 4 | `test_report_has_all_faces` | `False is not true` — 报告面不完整 |
| 5 | `test_n3_other_faces_still_pass` | `False is not true : readback_consistent 面色变` — readback 一致性面色变化 |
| 6 | `test_gate_green_real` | `3 != 0` — supply chain 闸统计到 3 个非绿项 |

### 根因分析

**维度锁漂移（genome/dna 层）——"改元不重钉"型故障。**

- **直接原因**：`holoaeon/spec.py` 当前 SHA256 = `3140b5c15a0b21e96055d4f43a74db26d36e611b4f65afd7cbdaaafd70ccf05a`
- **记录值**：`data/genome_dna.json` → `genesis.spec_sha256_measured` = `aff78e54b38e7c24a18f20a7f6ec074934b19e93429f2ccbf870b1a3bdc30f8f`
- **两者不匹配** → 失败 1（直接断言）→ 级联失败 2–6（均依赖 spec sha 一致性 / baseline 绿 / readback 一致）

**变更链追溯**（11-26 → 11-27）：

| 提交 | 说明 | spec.py | genome_dna.json |
|------|------|---------|-----------------|
| `1c19beb` V98 | 11-26 基线绿 | — | — |
| `813b664` V99 | qixiaeon founding，genome spec sha + SHA256SUMS repin + 4 dead-pin tests re-pinned | 改 | 改（自洽） |
| `feedd8e` ED-V1 | eduaeon 教育环建仓批 DOC 0.9.99→0.9.100 | 改 | 改（4 行） |
| `ee7870a` FG-V1 | forgaeon 锻闸建仓批 DOC 0.9.100→0.9.101 | **改** | **未改** |

- V99 正确地同时更新了 spec.py + genome_dna.json + SHA256SUMS + dead-pin tests（自洽）。
- ED-V1 改了 spec.py + genome_dna.json（4 行），但 genome_dna.json 的 `spec_sha256_measured` 是否对齐 ED-V1 版 spec.py 无法确认。
- **FG-V1 改了 spec.py（DOC_VERSION 0.9.100→0.9.101）但未同步更新 `data/genome_dna.json` 的 `spec_sha256_measured`**，导致维度锁断裂。

**故障类型**：与 11-14/11-16/11-20 的 A12 SHA256SUMS"改元不重建"同型，但发生在 genome/dna 层而非 SUMS 台账层。A12 本轮 PASS（SUMS 363 条已由 V99 repin），但 genome 层断了。

---

## 其余 6 闸详情

### 闸 1 holoaeon v3_gate.py 🟢
- 34/34 PASS，daily_gate.json passed=34/total=34/verdict=PASS/failed=[]
- SUMS 363 条复算一致（report_only），A12 PASS 无回归
- 新增闸 A13.1（ci 双向对齐）/ A14.1（恒真判据金哨）均 PASS

### 闸 3 holoaeon verify_skill_matrix.py 🟢
- selftest 17/17，digest=`38adbb82332911b7`（G2 流口径，连续十轮稳定 11-17 至 11-27）
- runtime.digest=`9a565741e1f72ab7`（双口径并存）
- mounted=12 core_after=12，F1–F7 全 OK，verdict=PASS

### 闸 4 holoaeon redline_scan.py 🟢
- 160 文件零违规（与 11-26 持平）

### 闸 5 ivsa main.py 🟢
- G1–G21 21/21 PASS，断言 21/21

### 闸 6 ivsa unittest 🟢
- 16 tests OK（0.853s，3 条 ResourceWarning 非失败）

### 闸 7 ivsa redline_scan.py 🟢
- py=49 e14=24 e13=12 total_hits=56 violations=0

---

## 当前 HEAD

| 项目 | HEAD | 较 11-26 |
|------|------|----------|
| holoaeon | `ee7870a FG-V1 forgaeon 锻闸建仓批：基座 DOC 0.9.100→0.9.101` | `1c19beb V98`→`813b664 V99`→`feedd8e ED-V1`→`ee7870a FG-V1`（+3 提交，DOC 0.9.98→0.9.101） |
| ivsa | `9f4e5013 ED-V1 eduaeon 教育环建仓批` | `92d1c9ef QC-V1`→`6eba197f QC-V2 收口`→`631e2a8c QX-V1 收口`→`9f4e5013 ED-V1`（+3 提交） |

---

## 阻断待办

- **[阻断] 闸 2 genome/dna 维度锁修复**：
  - 需将 `data/genome_dna.json` 的 `genesis.spec_sha256_measured` 重钉为当前 spec.py 实际值 `3140b5c15a0b21e96055d4f43a74db26d36e611b4f65afd7cbdaaafd70ccf05a`
  - 或核查 FG-V1 是否合法触碰冻结维度 spec.py（DOC_VERSION 属冻结维度），若非法则回滚 spec.py 至 ED-V1 版
  - 重钉后重跑 `python -m unittest discover -s tests` 确认 6 failures 清零（预期 2415 OK skipped=3）
  - 修复前不得推进批次

- **[根因治理] genome/dna 层"改元不重钉"**：
  - 与 A12 SUMS 层"改元不重建"同型故障，已分别在 SUMS 层（4 次）和 genome 层（本轮 1 次）重现
  - 强烈建议 pre-commit/CI 钩子同时覆盖：① P38-A SHA256SUMS 重建 ② genome_dna.json spec_sha256 重钉
  - 凡触碰 spec.py / DOC_VERSION 的提交必须强制触发两者

---

## 待办（非阻断，沿用）

- eda_pipeline.py:69/143/144 改 with（ivsa G6 仍 3 条 ResourceWarning）
- test_v12_v17_integration.py:203 改 with / test_check_sums.py:65/68 改 with / test_v46_pharma_probe.py:108(wb write)/129 改 with / test_v50_mcp_dual.py:168 改 with
- daily_gate.json doc_version 字段陈旧（=0.9.3，实际 DOC_VERSION=0.9.101）
- digest 台账口径（38adbb82332911b7 十轮稳定建议正式纳为合法 digest）
- FileNotFoundError nope.json（v75_claims 路径，negative-case 打印，建议核查静默）
