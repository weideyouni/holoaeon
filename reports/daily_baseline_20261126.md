# 每日基线 7 闸 · 2026-11-26

- **执行时间**：2026-11-26 09:09 +0800
- **结论**：**7/7 全绿 → 今日基线 OK，可推进批次。**
- **HEAD**：
  - holoaeon：`1c19beb V98 QC-V2: DOC 0.9.97->0.9.98 + qicangaeon 缺陷修法批登记（回执 verification 补齐 unittest_main 双解释器 2415 OK / claims_gate PASS mismatch0 / SUMS 363 / README 复算闸 PASS）`
  - integrative-rehab-vsa：`92d1c9ef QC-V1 提交后复验修正：装载状态改读 repos/memory/result 实字段（head_match 7/7）`
- **DOC_VERSION**：0.9.98（spec.py 锁定；HEAD 显示 0.9.97→0.9.98）

## 7 道闸明细（退出码均 0）

| 闸 | 脚本 | EXIT | 关键结果 |
|---|---|---|---|
| G1 | holoaeon `scripts/v3_gate.py --json reports/daily_gate.json` | 0 | **34/34 PASS**；SUMS 363 条复算一致（report_only，不自动重建）；A12 PASS 无回归；daily_gate.json `passed=34 total=34 verdict=PASS failed=[]` |
| G2 | holoaeon `python -m unittest discover -s tests` | 0 | **三段全 OK：35 + 37 + 2415 (skipped=3) = 2487 tests**；45.375s（主段）；1 个 `FileNotFoundError nope.json`（Temp\v75_claims_... 路径，negative-case 打印，UT_EXIT=0 非失败）；多条 ResourceWarning（已知非阻断，见待办） |
| G3 | holoaeon `scripts/verify_skill_matrix.py` | 0 | **selftest 17/17 PASS**（heartbeat/hologram/skeleton/skin_pass/skin_redline/skin_schema/bus_roundtrip/bus_tamper/hebbian/hebbian_path/meridian/index_stats/index_digest_stable/runtime_dispatch/thread_safe/mount_isolated/quartet）；digest 双口径并存：runtime=`9a565741e1f72ab7` / G2流=`38adbb82332911b7`（连续九轮稳定）；F1–F7 全 OK；order_len=19，mounted=12；verdict=PASS |
| G4 | holoaeon `scripts/redline_scan.py` | 0 | **160 文件零违规**（与 11-24 持平） |
| G5 | ivsa `python main.py` | 0 | **G1–G21 21/21 PASS**，断言 21/21；红线全声明（零诊疗零剂量/E13/E14/VHDL仅软件参考/经络隐喻/HRR-HDC只建模/仿真≠证明/碳基终裁） |
| G6 | ivsa `python -m unittest discover -s tests` | 0 | **16 tests OK**（0.777s，3 条 ResourceWarning 非失败：eda_pipeline.py:69/143/144 open().read() 未用 with） |
| G7 | ivsa `scripts/redline_scan.py` | 0 | py=49 e14=24 e13=12 total_hits=56 safe_zone=56 **violations=0** |

## 对比 11-24

| 指标 | 11-24 | 11-26 | 变化 |
|---|---|---|---|
| holoaeon v3_gate | 34/34 PASS | 34/34 PASS | 持平 |
| holoaeon unittest（主段） | 2415 OK (skipped=3) | 2415 OK (skipped=3) | 持平 |
| holoaeon redline 文件数 | 160 | 160 | 持平 |
| holoaeon skill digest（G2流） | 38adbb82332911b7 | 38adbb82332911b7 | 持平（九轮稳定） |
| holoaeon skill digest（runtime） | 9a565741e1f72ab7 | 9a565741e1f72ab7 | 持平（双口径并存） |
| holoaeon SUMS 条数 | 363 | 363 | 持平 |
| holoaeon DOC_VERSION | 0.9.96 | 0.9.98 | +0.02（V98） |
| ivsa main.py | G1–G21 21/21 | G1–G21 21/21 | 持平 |
| ivsa unittest | 16 OK | 16 OK | 持平 |
| ivsa redline | py=49 violations=0 | py=49 violations=0 | 持平 |

## 进展（11-24 → 11-26）

- holoaeon：`662b141 MR-V10` → `1c19beb V98`。V98 为 QC-V2 修法批——qicangaeon 缺陷修法批登记 + claims_gate PASS mismatch0 + README 复算闸 PASS + unittest_main 双解释器 2415 OK 回执补齐。DOC 0.9.96→0.9.98。
- ivsa：`bda20aa7 MR-V10 终检件` → `92d1c9ef QC-V1`。QC-V1 修法批——装载状态改读 `repos/memory/result` 实字段，head_match 7/7。
- 两仓均为修法/复验类演进，未触碰 PACK_ORDER 与维度锁，skill digest 不变，结构稳定无回归。
- **A12 未重现"改元不重建"阻断**：第 4 次同型故障已于 11-21 由 V89-A 修复，本轮连续第五轮保持绿（11-21/22/23/24/26）。根因治理（pre-commit/CI 钩子强制 P38-A）仍未落地。
- **digest 口径**：`38adbb82332911b7` 连续九轮稳定（11-17 至 11-26，G2 流口径），runtime 口径 `9a565741e1f72ab7` 双值并存，G3 自判非漂移。建议正式纳为合法 digest。

## 待办（非阻断，沿用 + 本轮复核）

- **ResourceWarning（open().read()/write 未用 with，建议改 with）**：
  - ivsa：`eda_pipeline.py:69/143/144`（G6 仍 3 条）
  - holoaeon：`tests/test_check_sums.py:65/68`、`tests/test_v12_v17_integration.py:203`、`tests/test_v46_pharma_probe.py:108(wb write)/129`、`tests/test_v50_mcp_dual.py:168`（MLPS3_MAPPING.md）
- **daily_gate.json doc_version 字段陈旧**：json=0.9.3，实际 DOC_VERSION=0.9.98（维度锁自指已知问题，不影响 34/34 PASS）
- **digest 台账口径核查**：`38adbb82332911b7` 九轮稳定（11-17 至 11-26），建议正式纳为合法 digest
- **A12 改元不重建根因治理**：pre-commit/CI 钩子强制触发 P38-A（已 4 次重现，3 次修复，根因治理仍未落地）
- **FileNotFoundError nope.json**：`Temp\v75_claims_...` 路径，negative-case 打印，UT_EXIT=0 非失败，建议核查是否预期并静默

## 阻断待办

无。

---

_本报告由每日基线自动化（automation 0cc19816）于 2026-11-26 09:09 +0800 自动生成。_
