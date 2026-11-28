# 每日基线报告 — 2026-11-28

**执行时间**：2026-11-28 09:16 +0800
**结论**：基线红，停工报障。闸 2 红（holoaeon unittest 5 FAIL + 1 ERROR），其余 6 闸全绿。

---

## 7 道闸汇总

| 闸 | 项目 | 命令 | 退出码 | 状态 | 关键指标 |
|---|---|---|---|---|---|
| 1 | holoaeon | v3_gate.py | 0 | GREEN | 34/34 PASS，SUMS 363 条复算一致，A12 PASS |
| 2 | holoaeon | unittest | 1 | **RED** | 5 FAIL + 1 ERROR（genome/dna 维度锁漂移级联） |
| 3 | holoaeon | verify_skill_matrix.py | 0 | GREEN | digest=`38adbb82332911b7`（连续十一轮稳定），F1–F7 全 OK，verdict=PASS |
| 4 | holoaeon | redline_scan.py | 0 | GREEN | 160 文件零违规（与 11-26 持平） |
| 5 | ivsa | main.py | 0 | GREEN | G1–G21 21/21 PASS，断言 21/21 |
| 6 | ivsa | unittest | 0 | GREEN | 16 tests OK（0.840s，3 条 ResourceWarning 非失败） |
| 7 | ivsa | redline_scan.py | 0 | GREEN | py=49 e14=24 e13=12 total_hits=56 violations=0 |

---

## 闸 2 RED 详情（阻断）

**根因**：genome/dna 维度锁漂移（"改元不重钉"型），与 11-27 同型故障，HEAD 未变阻断未修复。

- 当前 HEAD：`ee7870a FG-V1 forgaeon 锻闸建仓批：基座 DOC 0.9.100→0.9.101`（与 11-27 相同，阻断未修复）
- FG-V1 改 spec.py DOC_VERSION 0.9.100→0.9.101 但未同步重钉 `data/genome_dna.json` 的 `genesis.spec_sha256_measured`，导致 spec sha 不匹配级联出 5 FAIL。

**5 FAIL + 1 ERROR 明细**：

1. `test_06_baseline_green (test_v75_claims_gate.TestReadback)` — `'FAIL' != 'PASS'`
2. `test_real_repo_pass (test_v77_registry_coverage.T8RealRepoEightFaces)` — `'FAIL' != 'PASS'`
3. `test_report_has_all_faces (test_v77_registry_coverage.T9SelfDigestAndReport)` — `False is not true`
4. `test_n3_other_faces_still_pass (test_v85_ci_step_names.TestNoRegression)` — `False is not true : readback_consistent 面色变`
5. `test_gate_green_real (test_v88_p2c_supply.TestV88SupplyChain)` — `1 != 0`
6. `ERROR: FileNotFoundError [Errno 2] No such file or directory: 'C:\Users\Administrator\AppData\Local\Temp\v75_claims_c1g22f9z\nope.json'`（negative-case 打印，UT 整体 EXIT=1）

**值链对比**：
- 11-27：6 failures（含 `test_spec_sha256_matches_dna_master` 直接失败）
- 11-28：5 FAIL + 1 ERROR（`test_spec_sha256_matches_dna_master` 可能合并到其他 FAIL 内，或 genome 层断点未变）

---

## 各闸绿明细

### 闸 1 holoaeon v3_gate.py（GREEN）
- 34/34 PASS，json→reports/daily_gate.json
- SUMS 363 条复算一致，A12 PASS 无回归
- daily_gate.json：`passed=34/total=34/verdict=PASS/failed=[]`

### 闸 3 holoaeon verify_skill_matrix.py（GREEN）
- digest=`38adbb82332911b7`（G2 流口径，连续十一轮稳定 11-17 至 11-28）
- runtime.digest=`9a565741e1f72ab7`（双口径并存）
- F1–F7 全 OK，order_len=19，mounted=12 core_after=12，verdict=PASS

### 闸 4 holoaeon redline_scan.py（GREEN）
- 160 文件零违规（与 11-26 持平）

### 闸 5 ivsa main.py（GREEN）
- G1–G21 21/21 PASS，断言 21/21
- 红线全守：零诊疗零剂量/急症转120/C0计算假设不写疗效/L4体外动物不外推/场参数化/经络穴位气血仅隐喻/HRR-HDC只建模不运行/VHDL仅软件参考仿真未上板/模型适配离线参考/仿真≠证明/碳基终裁

### 闸 6 ivsa unittest（GREEN）
- 16 tests OK（0.840s）
- 3 条 ResourceWarning（eda_pipeline.py:69/143/144 open().read() 未用 with，已知非阻断沿用）

### 闸 7 ivsa redline_scan.py（GREEN）
- py=49 e14=24 e13=12 total_hits=56 safe_zone=56 violations=0

---

## HEAD 快照
- holoaeon：`ee7870a FG-V1 forgaeon 锻闸建仓批：基座 DOC 0.9.100→0.9.101（纪元族第十员 ring28 六病型前置闸）`（与 11-27 相同，阻断未修复）
- ivsa：`9f4e5013 ED-V1 eduaeon 教育环建仓批：九项收口九件落盘（五地同步 3/5 PASS·S3/S5 如实 BLOCKED）`（与 11-27 相同）

---

## 阻断待办

- **[阻断] 闸 2 genome/dna 维度锁修复**：重钉 `data/genome_dna.json` 的 `genesis.spec_sha256_measured` 使其与 spec.py 实际 SHA256 一致（11-27 实测 spec.py SHA256=`3140b5c15a0b21e9...`，genome_dna.json 记录值=`aff78e54b38e7c24...`），或核查 FG-V1 是否合法触碰冻结维度 spec.py（DOC_VERSION 属冻结维度），非法则回滚。重钉后重跑 unittest 确认 5 FAIL 清零。**修复前不得推进批次。**
- **[根因治理] genome/dna 层"改元不重钉"已 2 次重现**（11-27、11-28），叠加 A12 SUMS"改元不重建"4 次重现（11-14/11-16/11-20/已治理），强烈建议 pre-commit/CI 钩子同时覆盖：
  - P38-A SHA256SUMS 重建（凡触碰 gate_fusion_v4.json / claims_registry 强制触发）
  - genome_dna.json spec_sha256 重钉（凡触碰 spec.py / DOC_VERSION 强制触发）

## 待办（非阻断，沿用）
- eda_pipeline.py:69/143/144 改 with（ivsa G6 仍 3 条 ResourceWarning）
- test_v12_v17_integration.py:203 改 with / test_check_sums.py:65/68 改 with / test_v46_pharma_probe.py:108(wb write)/129 改 with / test_v50_mcp_dual.py:168 改 with（MLPS3_MAPPING.md）
- daily_gate.json doc_version 字段陈旧（=0.9.3，实际 DOC_VERSION=0.9.101）
- digest 台账口径（`38adbb82332911b7` 连续十一轮稳定，建议正式纳为合法 digest）
- FileNotFoundError nope.json（v75_claims 路径 negative-case 打印，建议核查静默）
