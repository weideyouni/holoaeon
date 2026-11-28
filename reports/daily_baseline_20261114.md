# 每日基线 7 闸报告 — 2026-11-14

> 触发：自动化 `0cc19816`（每日 09:00）
> 执行时间：2026-11-14 09:06 +0800
> 结论：**基线红，停工报障**

---

## 总判定

| # | 闸门 | 项目 | 退出码 | 状态 |
|---|------|------|--------|------|
| 1 | v3_gate.py (A12 SHA256SUMS 复算) | holoaeon | **1** | **RED** |
| 2 | unittest discover -s tests | holoaeon | 0 | GREEN |
| 3 | verify_skill_matrix.py | holoaeon | 0 | GREEN |
| 4 | redline_scan.py | holoaeon | 0 | GREEN |
| 5 | main.py (G1–G21) | integrative-rehab-vsa | 0 | GREEN |
| 6 | unittest discover -s tests | integrative-rehab-vsa | 0 | GREEN |
| 7 | redline_scan.py | integrative-rehab-vsa | 0 | GREEN |

**7 闸中 1 红（闸1）→ 基线红，停工报障。**

---

## 红闸详情（闸1）

**脚本**：`scripts/v3_gate.py --json reports/daily_gate.json`
**失败约束**：A12 — SHA256SUMS 复算
**报错**：
```
AssertionError: SHA256SUMS 复算不通过（改元文件后必须先跑批次重建 P38-A；闸只阻断不重建）：
[{'file': 'reports/gate_fusion_v4.json', 'listed': 'fc02b0f7ea89', 'actual': '19d157b6d2c8'}]
```

**根因定位**：
- 文件 `reports/gate_fusion_v4.json` 被**改元**（实际内容已变），但 `SHA256SUMS` 台账未同步重建。
- SHA256SUMS 条目（根目录）：`fc02b0f7ea892c3d9ca36aaeab47b5edad917737605b3737829cad0d7a84107b  reports/gate_fusion_v4.json`
- 实际 SHA256 前12位：`19d157b6d2c8`（与 listed `fc02b0f7ea89` 不匹配）
- 当前 HEAD：`e391157 V79 回执 CI 记录校准：509d20e->43528852884 / f8db323->43529079694`
- 推断：V79 CI 记录校准提交修改了 `reports/gate_fusion_v4.json`，但未跑 P38-A 批次重建 SHA256SUMS，导致 A12 复算阻断。

**修复路径**：
1. 跑批次重建 P38-A（重建 SHA256SUMS 台账），使 `gate_fusion_v4.json` 条目与实际一致；
2. 重跑 `python scripts/v3_gate.py --json reports/daily_gate.json` 确认 A12 PASS；
3. 重跑本 7 闸基线，全绿后方可推进批次。

> 注意：闸只阻断不重建——**不要手动改 SHA256SUMS 条目**，必须走 P38-A 批次重建流程。

---

## 绿闸详情

### 闸2 — holoaeon unittest
- 退出码 0
- 主段：`Ran 1981 tests in 47.130s OK (skipped=3)`
- 子段：`Ran 37 tests in 1.601s OK`
- 较 11-13（1865）+116，对应 V75–V79 新增套件
- F1–F7 全 OK，verdict PASS，digest=`38adbb82332911b7`

### 闸3 — holoaeon verify_skill_matrix
- 退出码 0
- mounted=12，core_skills_before=0，core_skills_after=12
- distinct_mechanisms=3
- 四透镜确定性词面对齐，需人类终审（note 字段，非阻断）

### 闸4 — holoaeon redline_scan
- 退出码 0
- 扫描文件数：156（较 11-13 的 155 +1）
- 结果：干净（零违规）

### 闸5 — integrative-rehab-vsa main.py
- 退出码 0
- G1–G21 共 21 组 PASS，断言 21/21 通过
- 红线全合规：零诊疗零剂量、E13 零剂量、E14 急症熔断、VHDL 仅软件参考仿真未上板、经络穴位气血仅隐喻、HRR/HDC 只建模不运行、仿真≠证明、碳基终裁

### 闸6 — integrative-rehab-vsa unittest
- 退出码 0
- `Ran 16 tests in 0.861s OK`
- 3 条 ResourceWarning（eda_pipeline.py:69/143/144 open().read() 未用 with，非失败，沿用待办）

### 闸7 — integrative-rehab-vsa redline_scan
- 退出码 0
- `py=49 e14=24 e13=12 total_hits=56 safe_zone=56 violations=0`

---

## 版本与对比

| 指标 | 11-13 | 11-14 | 变化 |
|------|-------|-------|------|
| holoaeon HEAD | `034f8ba` | `e391157` (V79) | +V75–V79 |
| holoaeon unittest | 1865 | 1981 (+37 子段) | +116 |
| holoaeon redline 文件 | 155 | 156 | +1 |
| skill digest | 9a565741e1f72ab7 | 38adbb82332911b7 | **漂移** |
| v3_gate A12 | PASS | **FAIL** | 回归 |
| ivsa HEAD | 037a2d6c | 037a2d6c | 持平 |
| ivsa unittest | 16 | 16 | 持平 |
| ivsa redline | violations=0 | violations=0 | 持平 |

**注意**：本轮 skill digest 从 `9a565741e1f72ab7` 变为 `38adbb82332911b7`——这是 V75–V79 期间 PACK_ORDER 或 skill 清单发生变化的信号。历史 11 轮 digest 恒定 `9a565741e1f72ab7`，本轮首次漂移。结合闸1 A12 失败，推断 V79（CI 记录校准）同时改动了 gate_fusion_v4.json 与 skill 矩阵口径，但未完成 SHA256SUMS 重建闭环。**建议核查 V75–V79 提交是否触碰了 PACK_ORDER / 维度锁边界。**

---

## 待办（非阻断，沿用）

- ivsa `eda_pipeline.py:69/143/144` open().read() 建议改 with（G6 仍 3 条 ResourceWarning）
- holoaeon `test_v12_v17_integration.py:203` open().read() 建议改 with
- daily_gate.json doc_version 字段陈旧（json=0.9.3，实际以 VERSION 锁为准）

## 阻断待办（本轮新增，必须修复）

- **[阻断] 闸1 A12 SHA256SUMS 复算失败**：`reports/gate_fusion_v4.json` 改元后未跑 P38-A 批次重建。修复前不得推进任何批次。
- **[需核查] skill digest 首次漂移**（9a565741e1f72ab7 → 38adbb82332911b7）：确认 V75–V79 是否合法触碰 PACK_ORDER / 维度锁，若为预期变更则重建 digest 台账并记录；若为非预期则回滚。

---

*潮起开门，潮落闭嘴。*
