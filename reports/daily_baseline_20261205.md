# 每日基线报告 — 2026-12-05 09:07 +0800

## 结论：基线红，停工报障

**闸 1 红（A12 SHA256SUMS 复算失败），闸 2–7 全绿。**

连续第 6 轮 RED（11-30 / 12-01 / 12-02 / 12-04×2 / 12-05），A12「改元不重建」阻断未修复。

---

## 7 闸明细

| # | 闸门 | 退出码 | 状态 | 摘要 |
|---|------|--------|------|------|
| 1 | holoaeon v3_gate.py | 1 | **RED** | A12 失败：gate_fusion_v4.json listed=`a9ccd404c076` actual=`c9172de52101` |
| 2 | holoaeon unittest | 0 | GREEN | 三段全 OK：35 + 37 + 2471 = 2543 tests（主段 45.299s，skipped=3） |
| 3 | holoaeon verify_skill_matrix.py | 0 | GREEN | digest=`38adbb82332911b7`（G2流，连续十八轮稳定 11-17 至 12-05）/ runtime=`9a565741e1f72ab7`（双口径），F1–F7 全 OK，verdict=PASS |
| 4 | holoaeon redline_scan.py | 0 | GREEN | 164 文件零违规（与 12-04 持平） |
| 5 | integrative-rehab-vsa main.py | 0 | GREEN | G1–G21 21/21 PASS，断言 21/21 |
| 6 | integrative-rehab-vsa unittest | 0 | GREEN | 16 tests OK（0.877s，3 条 ResourceWarning 非失败） |
| 7 | integrative-rehab-vsa redline_scan.py | 0 | GREEN | py=49 e14=24 e13=12 total_hits=56 violations=0 |

---

## 闸 1 RED 根因

**A12 SHA256SUMS 复算失败**（「改元不重建」型，跨层累计第 7 次，A12 SUMS 第 4 次）：

- `reports/gate_fusion_v4.json`：listed=`a9ccd404c076` actual=`c9172de52101`
- 与 12-02 / 12-04 完全相同（listed/actual 值未变），文件自 V104 起未被 P38-A 重建。
- daily_gate.json 为 stale PASS 快照（提交信息自称"v3 34/34 门禁全绿"但实跑 RED）。

## HEAD 变化

| 仓 | 12-04 HEAD | 12-05 HEAD | 变化 |
|----|-----------|-----------|------|
| holoaeon | `957e340 V104` | `c08116b V107` | V105–V107 已执行（穿搭词库100条 + hebbian 2799边探针 + 万字导学播客逐字稿5章42979汉字） |
| ivsa | `5fad59bb` | `5fad59bb` | 未变 |

**注意**：HEAD 已从 V104 推进至 V107，但 A12 阻断仍未修复——V105–V107 未触碰 gate_fusion_v4.json（listed/actual 值与 12-02 完全一致），也无人跑 P38-A 重建。阻断是 V104 遗留的 stale 状态，V105–V107 未修复也未恶化。

---

## 阻断待办

- **[阻断] 闸 1 A12**：跑 P38-A 批次重建 SHA256SUMS，使 gate_fusion_v4.json(actual=`c9172de52101`) 回写台账，重跑 v3_gate 确认 PASS（预期 34/34）。修复前不得推进批次。修复后即可推进（闸 2 已绿，genome/claims 无残留）。
- **[根因治理] pre-commit/CI 钩子强制重建**（14 轮未落地，强烈建议本轮上线）：凡触碰 spec.py/DOC_VERSION/gate_fusion_v4.json/asset_census.json/README/清单/claim 源强制触发 P38-A + genome spec_sha256 重钉 + claims source_sha16/verified_at 重钉。

## 非阻断待办（沿用）

- eda_pipeline.py:69/143/144 改 with（ivsa G6 仍 3 条 ResourceWarning）
- test_v12_v17_integration.py:203 改 with
- daily_gate.json doc_version 字段陈旧（=0.9.3，实际以 VERSION 锁为准）
- digest 台账口径（38adbb82332911b7 十八轮稳定建议正式纳为合法 digest）
- FileNotFoundError nope.json（v75_claims 路径 negative-case 打印，建议核查静默）
