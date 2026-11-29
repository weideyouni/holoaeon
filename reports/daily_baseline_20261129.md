# 每日基线 7 闸报告 · 2026-11-29

> 触发时间：2026-11-29 09:12 +0800（automation 0cc19816）
> 判据：7 道闸全绿 → "今日基线 OK，可推进批次"；任一红 → "基线红，停工报障"

## 判定：基线红，停工报障

**红闸：闸 2（holoaeon unittest）—— 5 FAIL + 1 ERROR，其余 6 闸全绿。**

---

## 7 闸明细

| # | 闸 | 项目 | EXIT | 结果 |
|---|----|------|------|------|
| 1 | v3_gate.py | holoaeon | 0 ✅ | 34/34 PASS，SUMS 423 条复算一致，A12 PASS |
| 2 | unittest discover | holoaeon | **1 🔴** | 5 FAIL + 1 ERROR，2415 tests，44.142s |
| 3 | verify_skill_matrix.py | holoaeon | 0 ✅ | digest=`38adbb82332911b7`（连续十二轮稳定），F1–F7 全 OK，verdict=PASS |
| 4 | redline_scan.py | holoaeon | 0 ✅ | 160 文件零违规 |
| 5 | main.py | integrative-rehab-vsa | 0 ✅ | G1–G21 21/21 PASS，断言 21/21 |
| 6 | unittest discover | integrative-rehab-vsa | 0 ✅ | 16 tests OK（0.822s，3 条 ResourceWarning 非失败） |
| 7 | redline_scan.py | integrative-rehab-vsa | 0 ✅ | py=49 e14=24 e13=12 total_hits=56 violations=0 |

---

## 闸 2 RED 明细（5 FAIL + 1 ERROR）

### 失败测试清单

1. `test_06_baseline_green` (test_v75_claims_gate.TestReadback) — `'FAIL' != 'PASS'`
2. `test_real_repo_pass` (test_v77_registry_coverage.T8RealRepoEightFaces) — 级联
3. `test_report_has_all_faces` (test_v77_registry_coverage.T9SelfDigestAndReport) — 级联
4. `test_n3_other_faces_still_pass` (test_v85_ci_step_names.TestNoRegression) — 级联
5. `test_gate_green_real` (test_v88_p2c_supply.TestV88SupplyChain) — 级联
6. ERROR `FileNotFoundError nope.json`（Temp\v75_claims_... 路径，negative-case 打印，非真实失败）

### 根因（单点级联）

`regulation_semantic_consistency` 面 FAIL —— claim `PHC-2025` 的 `source_sha16` 漂移：

```
source_sha16 漂移 9efd4ca52667efd2 → 08c5fffdd26e0d4b（改源须同时更新 verified_at）
```

- 其余 8 面（claim_registered / readback_consistent / historical_timeboxed / regulation_pinned / pin_freshness / determinism_self_digest / chain_position_coverage / registry_coverage）均 `ok: true`。
- 单点 `regulation_semantic_consistency` 失败 → claims_gate verdict=FAIL → 5 个依赖测试级联红。

### 根因类型：claims/registry 层"改源不重钉"

- **genome/dna 层已修复**：FG-V3（HEAD `6e0a493`）已重钉 `genome_dna.json` 的 `spec_sha256_measured`，实际值与记录值均为 `20bb0bbf86ce5be7c4562688f68fa1df3d1797eb4a0b17766e48cd780f3b73a8`（11-27/11-28 的 genome 漂移阻断已关闭）。
- **claims/registry 层新断点**：FG-V2/V3 修改了 PHC-2025 claim 的源文档（README / 清单 / spec 派生），但未同步重钉该 claim 的 `source_sha16` 与 `verified_at`，导致 `regulation_semantic_consistency` 面断言失败。
- 与 A12 SUMS"改元不重建"、genome"改元不重钉"同型故障，本轮发生在 claims/registry 层。

---

## 当前 HEAD

| 仓 | HEAD | 较上轮 |
|----|------|--------|
| holoaeon | `6e0a493 FG-V3 followup: .gitignore 收纳 _backup_* / bak_holo_red / 旧 push 日志（分拣裁 skip 落地）` | 11-28 `ee7870a FG-V1` → `6e0a493 FG-V3`（FG-V1→V2→V3 已执行，DOC 0.9.101→0.9.103） |
| integrative-rehab-vsa | `5c24da4c FG-V3 收口尾注 2026-11-29：Commit C sha 回填（锚点 + 索引 + 回执）` | 11-28 `9f4e5013 ED-V1` → `5c24da4c FG-V3` |

---

## 进展对比

- **genome/dna 阻断已关闭**：11-27/11-28 连续两轮 RED 的根因（spec_sha256 漂移）已由 FG-V3 重钉修复，genome 层匹配。
- **新阻断出现**：claims/registry 层 PHC-2025 source_sha16 漂移，属同型"改源不重钉"故障，5 FAIL 级联。
- **A12 SUMS 本轮绿**：SUMS 363→423 条（+60），FG-V3 改元已纳入 P38-A 台账，A12 复算 PASS，未重现"改元不重建"。
- ivsa 各闸（G5/G6/G7）全绿，结构稳定无回归。

---

## 阻断待办

- **[阻断] 闸 2 claims/registry 层修复**：重钉 PHC-2025 claim 的 `source_sha16`（→`08c5fffdd26e0d4b`）与 `verified_at`，使 `regulation_semantic_consistency` 面转绿，重跑 unittest 确认 5 FAIL 清零。修复前不得推进批次。
- **[根因治理]** "改元/改源不重钉"已跨层 5 次重现（A12 SUMS ×3 / genome ×2 / claims ×1），建议 pre-commit/CI 钩子统一覆盖：凡触碰 spec.py / DOC_VERSION / gate_fusion_v4.json / README / 清单 / claim 源文档，强制触发 P38-A SHA256SUMS 重建 + genome_dna.json spec_sha256 重钉 + claims source_sha16/verified_at 重钉。

## 待办（非阻断，沿用）

- eda_pipeline.py:69/143/144 改 with（ivsa G6 仍 3 条 ResourceWarning）
- test_v12_v17_integration.py:203 改 with / test_check_sums.py:65/68 改 with / test_v46_pharma_probe.py:108(wb write)/129 改 with / test_v50_mcp_dual.py:168 改 with（MLPS3_MAPPING.md）
- daily_gate.json doc_version 字段陈旧（=0.9.3，实际 DOC_VERSION=0.9.103）
- digest 台账口径（`38adbb82332911b7` 连续十二轮稳定 11-17 至 11-29，建议正式纳为合法 digest）
- FileNotFoundError nope.json（v75_claims 路径 negative-case 打印，建议核查静默）

---

## 各闸原始退出码

```
holoaeon: G1=0 G2=1 G3=0 G4=0
ivsa:     G5=0 G6=0 G7=0
```
