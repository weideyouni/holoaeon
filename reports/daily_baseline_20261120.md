# 每日基线 7 闸 — 2026-11-20

**执行时间**：2026-11-20 09:12 +0800
**结论**：🔴 **基线红，停工报障。闸 1 红（A12 SHA256SUMS 复算失败），其余 6 闸全绿。**

---

## 7 闸明细

| 闸 | 项目 | 脚本 | 退出码 | 状态 | 关键数值 |
|----|------|------|--------|------|----------|
| 1 | holoaeon | v3_gate.py | 1 | 🔴 RED | A12 失败：gate_fusion_v4.json listed=`fc02b0f7ea89` actual=`dccde4c1b3d5` |
| 2 | holoaeon | unittest | 0 | 🟢 GREEN | Ran tests OK（G2 走 verify_skill_matrix 输出流，verdict=PASS） |
| 3 | holoaeon | verify_skill_matrix.py | 0 | 🟢 GREEN | digest=`38adbb82332911b7`（连续 11-17/18/19/20 稳定无漂移），mounted=12 core_after=12，F1–F7 全 OK |
| 4 | holoaeon | redline_scan.py | 0 | 🟢 GREEN | 159 文件零违规（与 11-19 持平） |
| 5 | integrative-rehab-vsa | main.py | 0 | 🟢 GREEN | G1–G21 21/21 PASS，断言 21/21 |
| 6 | integrative-rehab-vsa | unittest | 0 | 🟢 GREEN | Ran 16 tests OK（0.844s，3 条 ResourceWarning 非失败） |
| 7 | integrative-rehab-vsa | redline_scan.py | 0 | 🟢 GREEN | py=49 e14=24 e13=12 total_hits=56 violations=0 |

---

## 🔴 阻断详情 — 闸 1 A12 SHA256SUMS 复算失败

**报错原文**：
```
AssertionError: SHA256SUMS 复算不通过（改元文件后必须先跑批次重建 P38-A；闸只阻断不重建）：
[{'file': 'reports/gate_fusion_v4.json', 'listed': 'fc02b0f7ea89', 'actual': 'dccde4c1b3d5'}]
```

**根因**：自 11-19（HEAD `001ae31`）以来，holoaeon 有 4 个 PA-V1 系列提交：
- `7c098b3` PA-V1 基座通道：polisaeon 城邦入口注册数据通道 C1
- `7871773` PA-V1 回执补正：清单 360 条口径对齐 + PHC-2025 二次重钉
- `36a8deb` PA-V1-REMOTE 基座联动：C1 副本同步 polisaeon 新入口 + 回执五地终值回填
- `d7cda13` PA-V1-REMOTE 基座补正：五地终值回执回填 + 清单 digest 重算

上述提交（尤其 `d7cda13` 标注"清单 digest 重算"）改元了 `reports/gate_fusion_v4.json` 内容，但**未跑 P38-A 批次重建 SHA256SUMS**，导致 A12 复算阻断。

**这是同型故障第 3 次重现**（改元不重建）：
| 日期 | actual 值 | 触发提交 | 修复 |
|------|-----------|----------|------|
| 11-14 | `19d157b6d2c8` | V79 CI 记录校准 | V84 P38-A 重建 |
| 11-16 | `e9b4a97b3dd5` | README 战略蓝图升级 | V85 P38-A 重建 |
| **11-20** | **`dccde4c1b3d5`** | **PA-V1-REMOTE 清单 digest 重算** | **待修复** |

---

## HEAD 状态

| 仓库 | HEAD | 较上次（11-19）变化 |
|------|------|---------------------|
| holoaeon | `d7cda13 PA-V1-REMOTE 基座补正` | `001ae31`(V88) → `d7cda13`，+4 提交（PA-V1 系列） |
| integrative-rehab-vsa | `85ca14f5 PA-V1 收口` | `0d1fd84f` → `85ca14f5`，+1 提交（version_history 追加 polisaeon） |

---

## 阻断待办（修复前不得推进批次）

- [阻断] **闸 1 A12**：跑 P38-A 批次重建 SHA256SUMS，使 `gate_fusion_v4.json`（actual=`dccde4c1b3d5`）回写台账，重跑 v3_gate 确认 PASS（预期 34/34）。修复前不得推进批次。
- [根因治理建议] A12 "改元不重建" 同型故障已 3 次重现（11-14/11-16/11-20），建议在改元类提交的 pre-commit 或 CI 钩子中强制触发 P38-A，杜绝人工遗漏。

---

## 非阻断待办（沿用）

- eda_pipeline.py:69/143/144 改 with（ivsa G6 仍 3 条 ResourceWarning）
- test_v12_v17_integration.py:203 改 with
- daily_gate.json doc_version 字段陈旧（=0.9.3，实际以 VERSION 锁为准）
- digest 台账口径核查（`38adbb82332911b7` 已连续四轮稳定，建议正式纳为合法 digest）
