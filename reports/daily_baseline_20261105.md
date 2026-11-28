# 每日基线 7 道闸报告 · 2026-11-05

**结论：7/7 全绿 → 今日基线 OK，可推进批次。**

| 闸 | 项目 | 命令 | 结果 | 退出码 |
|----|------|------|------|--------|
| G1 | holoaeon | `scripts/v3_gate.py --json reports/daily_gate.json` | 32/32 PASS | 0 |
| G2 | holoaeon | `python -m unittest discover -s tests` | Ran **247** tests OK（3.278s） | 0 |
| G3 | holoaeon | `scripts/verify_skill_matrix.py` | digest=`9a565741e1f72ab7`，mounted=12，core_after=12 | 0 |
| G4 | holoaeon | `scripts/redline_scan.py` | 112 文件零违规 | 0 |
| G5 | integrative-rehab-vsa | `python main.py` | G1–G21 21/21 PASS，断言 21/21 | 0 |
| G6 | integrative-rehab-vsa | `python -m unittest discover -s tests` | Ran 16 tests OK（0.795s，3 条 ResourceWarning 非失败） | 0 |
| G7 | integrative-rehab-vsa | `scripts/redline_scan.py` | py=49 e14=24 e13=12 total_hits=56 violations=0 | 0 |

## 各闸详情

### G1 · v3_gate.py（holoaeon）
- 32/32 PASS，verdict=PASS，json→`reports/daily_gate.json`。
- 覆盖 A1 维度不变（25/47/9）、A4 钩子五段、A5 结构哈希、A6 修复环、A7 四件套、A8 暂停态/令牌、A9 manifest 裁剪、A10 账本只读、A11 新桥、A12 零依赖。

### G2 · unittest（holoaeon）
- **Ran 247 tests in 3.278s — OK**。
- 较 11-04 的 180 +67（V24–V28 投喂包执行后新增 swarm_intel / machine_tool / mobius_vortex / klein 收敛 / holo_forge 等套件）。

### G3 · verify_skill_matrix.py（holoaeon）
- digest=`9a565741e1f72ab7`（与 11-04 一致，无漂移）。
- mounted=12，core_skills_after=12。
- runtime skills 索引稳定——V24–V28 均为模块级维度不变，未新增 PACK_ORDER 扩展包，故 digest 不变。

### G4 · redline_scan.py（holoaeon）
- 扫描 112 文件，零违规。
- 较 11-04 的 106 +6（V28 holo_forge 新增代码均合规）。

### G5 · main.py（integrative-rehab-vsa）
- G1–G21 21/21 PASS，断言 21/21。
- 红线齐备：零诊疗零剂量/急症转 120、仿真≠证明、碳基终裁、经络穴位气血仅隐喻、VHDL 仅软件参考仿真未上板。

### G6 · unittest（integrative-rehab-vsa）
- Ran 16 tests in 0.795s — OK。
- 3 条 ResourceWarning（`eda_pipeline.py:69/143/144` 三处 `open().read()` 未用 with）——非失败，沿用待办。

### G7 · redline_scan.py（integrative-rehab-vsa）
- py=49 e14=24 e13=12 total_hits=56 safe_zone=56 **violations=0**。
- 红线合规声明全 PASS。

## 与 11-04 对比

| 指标 | 11-04 | 11-05 | 变化 |
|------|-------|-------|------|
| holoaeon unittest | 180 | 247 | +67 |
| holoaeon redline 文件 | 106 | 112 | +6 |
| holoaeon skill digest | 9a565741e1f72ab7 | 9a565741e1f72ab7 | 持平 |
| holoaeon v3_gate | 32/32 | 32/32 | 持平 |
| ivsa main G1–G21 | 21/21 | 21/21 | 持平 |
| ivsa unittest | 16 | 16 | 持平 |
| ivsa redline violations | 0 | 0 | 持平 |

- 规模扩张（unittest +67、redline +6），结构稳定无回归。
- digest/runtime skills/闸门数量均持平——V24–V28 模块级演进未触碰索引与维度。
- 当前 HEAD：`91d7dad V28 全息熔炉（holo_forge · DOC 0.9.22→0.9.23）`。

## 待办（非阻断）

1. **eda_pipeline.py:69/143/144** 三处 `open().read()` 建议改 `with`（沿用，G6 仍 3 条 ResourceWarning）。
2. **daily_gate.json `doc_version` 字段陈旧**（json 内 =0.9.3，实际 DOC_VERSION=0.9.23）。属维度锁自指已知问题（D02 spec_doc_version / D06 extra_packs / D07 unittests 三项 EXPECTED 悄悄排除），不影响 32/32 PASS，但建议在后续投喂包中对齐字段口径。
