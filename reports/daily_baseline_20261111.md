# 每日基线 7 闸复检 — 2026-11-11

- 执行时间：2026-11-11 17:18 +0800
- 工作区：`F:\doubaowork\holoaeon`（4 闸）+ `F:\doubaowork\开源发布_中西医融合康复工程_20261026\integrative-rehab-vsa`（3 闸）
- 结论：**7/7 全绿 → 今日基线 OK，可推进批次。**

## 各闸结果（退出码均为 0）

| # | 项目 | 闸 | 结果 | 关键数值 |
|---|------|----|------|----------|
| 1 | holoaeon | `v3_gate.py --json` | PASS | 32/32 PASS，SUMS 250 条复算一致，json→`reports/daily_gate.json` |
| 2 | holoaeon | `unittest discover -s tests` | PASS | Ran **578** tests in 5.606s OK（与 11-09 持平） |
| 3 | holoaeon | `verify_skill_matrix.py` | PASS | digest=`9a565741e1f72ab7`（无漂移），skills=1199，order_len=19，mounted=12 core_after=12 |
| 4 | holoaeon | `redline_scan.py` | PASS | 扫描 **130** 文件，零违规（与 11-09 持平） |
| 5 | integrative-rehab-vsa | `main.py` | PASS | G1–G21 **21/21** PASS，断言 21/21 通过 |
| 6 | integrative-rehab-vsa | `unittest discover -s tests` | PASS | Ran **16** tests in 0.701s OK（6 条 ResourceWarning 非失败） |
| 7 | integrative-rehab-vsa | `redline_scan.py` | PASS | py=49 e14=24 e13=12 total_hits=56 **violations=0** |

## 红线一致性

- holoaeon：130 文件零违规（指针纪律、append-only、处置权分离、冻结维度）。
- integrative-rehab-vsa：第六机制红线全合规——零诊疗零剂量、E13 零剂量、E14 急症熔断、VHDL 仅软件参考仿真未上板、经络穴位气血仅隐喻、HRR/HDC 只建模不运行、仿真≠证明、不代决策、碳基终裁。

## 进展对比（11-09 → 11-11）

- 当前 HEAD：`9657456 V50 千问 V49 评估采纳批（MCP 双版本 + MLPS3 诚实化 + 一致性修正）`
- 11-09 HEAD（V43 craft_gate 封口后）→ 11-11 HEAD（V50）：**V44–V50 期间已执行**（千问评估采纳批：MCP 双版本 + MLPS3 诚实化 + 一致性修正）。
- 工程闸门数值全部持平——unittest 578 / redline 130 / digest `9a565741e1f72ab7` / skills 1199 / ivsa 21闸+16测试+56hits。
- 结论：V44–V50 为评估采纳与诚实化补丁类演进，**未触碰 PACK_ORDER 与维度锁**，故 skill digest 不变，结构稳定无回归。

## 待办（非阻断，沿用）

1. `ivsa/eda_pipeline.py:69/143/144` 三处 `open().read()` 建议改 `with`（本轮 G6 仍 6 条 ResourceWarning）。
2. holoaeon `tests/test_v12_v17_integration.py:203` `open(butler_os.__file__).read()` 未用 with（1 条 ResourceWarning）。
3. `daily_gate.json` 的 `doc_version` 字段陈旧（json=0.9.3，实际 DOC_VERSION 已随 V44–V50 推进，属维度锁自指已知问题 D02/D06/D07 EXPECTED 悄悄排除，不影响 32/32 PASS），建议后续投喂包对齐字段口径。

---

封口密语校验：潮起开门，潮落闭嘴。
