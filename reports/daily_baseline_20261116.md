# 每日基线 7 闸报告 — 2026-11-16

- **执行时间**：2026-11-16 09:12 +0800（定时自动化）
- **结论**：**基线红，停工报障。闸1 红（A12 SHA256SUMS 复算失败），其余 6 闸全绿。**
- **当前 HEAD**：
  - holoaeon：`ae17afd docs: README double strategic blueprint upgraded to full version (status labels / capability matrix / eight gates / repo relation / collaboration & integration); claims_registry PHC-2025 pin re-verified after README source change`（11-15 `a024922`→`ae17afd`）
  - integrative-rehab-vsa：`037a2d6c`（不变）

---

## 7 道闸明细

| # | 闸门 | 退出码 | 状态 | 关键数据 |
|---|------|--------|------|----------|
| 1 | holoaeon v3_gate.py | 1 | **RED** | A12 失败：`reports/gate_fusion_v4.json` listed=`fc02b0f7ea89` actual=`e9b4a97b3dd5`，改元后未跑 P38-A 批次重建 |
| 2 | holoaeon unittest | 0 | GREEN | 三段全 OK：35 + 37 + 2182 = **2254 tests**（skipped=3），60.67s（较 11-15 的 2219 +35） |
| 3 | holoaeon verify_skill_matrix.py | 0 | GREEN | digest=`9a565741e1f72ab7`（无漂移），order_len=19，mounted=12 core_after=12，verdict=PASS |
| 4 | holoaeon redline_scan.py | 0 | GREEN | 157 文件零违规（与 11-15 持平） |
| 5 | ivsa main.py | 0 | GREEN | G1–G21 21/21 PASS，断言 21/21 |
| 6 | ivsa unittest | 0 | GREEN | 16 tests OK（0.820s，3 条 ResourceWarning 非失败） |
| 7 | ivsa redline_scan.py | 0 | GREEN | py=49 e14=24 e13=12 total_hits=56 violations=0 |

---

## 闸1 RED 根因

- **A12 SHA256SUMS 复算阻断**：`reports/gate_fusion_v4.json` 的实际哈希（`e9b4a97b3dd5`）与 SHA256SUMS 台账记录（`fc02b0f7ea89`）不一致。
- **actual 值变化链**：11-14=`19d157b6d2c8`（V79 改元未重建）→ 11-15 V84 跑 P38-A 修复（PASS）→ 11-16=`e9b4a97b3dd5`（HEAD `ae17afd` 再次改元未重建）。
- **触发提交**：HEAD `ae17afd` 为 README 战略蓝图升级 + claims_registry PHC-2025 pin 在 README 源变更后重验。该提交修改了 `reports/gate_fusion_v4.json` 内容（claims pin 重验回写），但**未跑 P38-A 批次重建 SHA256SUMS**，导致 A12 复算阻断。与 11-14 V79 同型故障（改元不重建）。
- **v3_gate 闸数**：因 A12 在复算阶段即 AssertionError 抛出，未走到闸计数汇总，本轮无法确认 34/34 计数（需修复后重跑确认）。

---

## 对比 11-15

| 维度 | 11-15 | 11-16 | 变化 |
|------|-------|-------|------|
| HEAD | a024922 (V84) | ae17afd (README 升级) | +1 提交 |
| DOC_VERSION | 0.9.78 | 以 VERSION 锁为准（README 提交未升 DOC） | 持平 |
| unittest 总数 | 2219 | 2254 | +35（新增一段 35 tests 套件） |
| redline 文件 | 157 | 157 | 持平 |
| skill digest | 9a565741e1f72ab7 | 9a565741e1f72ab7 | 持平（无漂移） |
| ivsa 各闸 | 21/21, 16 OK, 0 viol | 21/21, 16 OK, 0 viol | 全持平 |
| **A12** | **GREEN**（V84 修复） | **RED**（ae17afd 改元未重建） | **回归** |

---

## 阻断待办

- **[阻断] 闸1 A12**：跑 P38-A 批次重建 SHA256SUMS，使 `gate_fusion_v4.json` 条目（actual=`e9b4a97b3dd5`）回写进 SHA256SUMS 台账，重跑 `python scripts/v3_gate.py --json reports/daily_gate.json` 确认 PASS（预期 34/34）。修复前不得推进批次。

---

## 非阻断待办（沿用）

- `ivsa/eda_pipeline.py:69/143/144` open().read() 改 with（G6 仍 3 条 ResourceWarning）。
- `holoaeon tests/test_v12_v17_integration.py:203` open().read() 改 with。
- `daily_gate.json` doc_version 字段陈旧（=0.9.3，实际以 VERSION 锁为准）。
- **本轮新增观察**：holoaeon unittest 出现一行 `ERROR: FileNotFoundError ... nope.json`（路径 `C:\Users\...\Temp\v75_claims_...\nope.json`），为某测试用例异常路径打印，UT_EXIT=0 最终 OK(skipped=3)，非失败；建议核查是否为预期 negative-case 打印，可静默以保持日志干净。

---

*报告由定时自动化生成（automation-2026-11-02-00-48-13 / 0cc19816）。*
