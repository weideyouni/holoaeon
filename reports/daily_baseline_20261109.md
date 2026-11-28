# 每日基线 7 闸检查 — 2026-11-09

- **时间**：2026-11-09 09:17 +0800
- **结论**：**7/7 全绿 → 今日基线 OK，可推进批次。**

## 7 道闸明细（退出码均为 0）

| # | 闸 | 项目 | 结果 |
|---|----|------|------|
| G1 | `v3_gate.py --json reports/daily_gate.json` | holoaeon | 32/32 PASS，verdict=PASS，json 已落盘 |
| G2 | `unittest discover -s tests` | holoaeon | Ran **578** tests in 5.666s **OK** |
| G3 | `verify_skill_matrix.py` | holoaeon | digest=`9a565741e1f72ab7`（无漂移），skills=1199，order_len=19，mounted=12，core_after=12 |
| G4 | `redline_scan.py` | holoaeon | 130 文件零违规 |
| G5 | `main.py` | integrative-rehab-vsa | G1–G21 **21/21 PASS**，断言 21/21 |
| G6 | `unittest discover -s tests` | integrative-rehab-vsa | Ran 16 tests in 0.760s **OK**（3 条 ResourceWarning 非失败） |
| G7 | `redline_scan.py` | integrative-rehab-vsa | py=49 e14=24 e13=12 total_hits=56 violations=0 |

## 与 11-08 对比

| 维度 | 11-08 | 11-09 | 变化 |
|------|-------|-------|------|
| holoaeon unittest | 387 | **578** | +191 |
| holoaeon redline 文件 | 121 | 130 | +9 |
| skill digest | 9a565741e1f72ab7 | 9a565741e1f72ab7 | 持平（PACK_ORDER 维度不变） |
| runtime skills | 1199 | 1199 | 持平 |
| ivsa 各闸 | 21/21 · 16 · violations=0 | 21/21 · 16 · violations=0 | 持平 |
| v3_gate | 32/32 | 32/32 | 持平 |

**解读**：11-08→11-09 间 unittest 大涨（387→578，+191），对应已执行 V40/V41/V42/V43 投喂包（academic_gate 学术笔痕闸门、phc_chronic_engine 公共卫生慢病引擎、phc_recall 召回层、craft_gate 工艺域闸门）新增的测试套件；redline 文件 +9。digest/runtime skills/扩展包数/v3_gate/ivsa 各闸均持平——V40–V43 为 ring 级域闸门与引擎演进，未触碰 PACK_ORDER 与维度锁，故 skill digest 不变。结构稳定，无回归。

## 待办（非阻断，沿用）

- `integrative-rehab-vsa/ivsa/eda_pipeline.py:69/143/144` 三处 `open().read()` 建议改 `with`（G6 仍 3 条 ResourceWarning，非失败）。
- `holoaeon/tests/test_v12_v17_integration.py:203` `open(butler_os.__file__).read()` 建议改 `with`。
- `reports/daily_gate.json` 的 `doc_version` 字段陈旧（=0.9.3，实际 DOC_VERSION 已 0.9.35），属维度锁自指已知问题，不影响 32/32 PASS，建议后续投喂包对齐字段口径。

## 判定

**今日基线 OK，可推进批次。**
