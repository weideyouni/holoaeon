# 每日基线 7 闸报告 — 2026-11-13

> **结论：7/7 全绿 → 今日基线 OK，可推进批次。**

检查时间：2026-11-13 09:04 +0800
HEAD：`034f8ba V74 回执补正：head 占位 224d2bd -> cea4ef8`
VERSION=0.9.1（冻结） / DOC_VERSION=0.9.67

## holoaeon 4 闸

| # | 闸 | 退出码 | 结果 |
|---|-----|--------|------|
| 1 | v3_gate.py --json | 0 | 32/32 PASS，SUMS 250 条复算一致 |
| 2 | unittest discover -s tests | 0 | 三段全 OK：35 + 37 + 1793 = 1865 tests（~50s），较 11-12 的 742 +1123 |
| 3 | verify_skill_matrix.py | 0 | digest=`9a565741e1f72ab7`（无漂移），skills=1199，order_len=19，mounted=12 core_after=12 |
| 4 | redline_scan.py | 0 | 155 文件零违规（较 11-12 的 134 +21） |

## integrative-rehab-vsa 3 闸

| # | 闸 | 退出码 | 结果 |
|---|-----|--------|------|
| 5 | main.py | 0 | G1–G21 21/21 PASS，断言 21/21 |
| 6 | unittest discover -s tests | 0 | Ran 16 tests OK（0.854s，3 条 ResourceWarning 非失败） |
| 7 | redline_scan.py | 0 | py=49 e14=24 e13=12 total_hits=56 violations=0 |

## 对比 11-12

- holoaeon unittest 大涨：742 → 1865（+1123），对应 V54–V74 期间大量新增测试套件。
- holoaeon redline 文件：134 → 155（+21）。
- skill digest / runtime skills / order_len / mounted / core_after 均持平——V54–V74 为 ring 级域闸门与引擎演进，未触碰 PACK_ORDER 与维度锁。
- ivsa 各闸（main/unittest/redline）数值与 11-12 完全持平，结构稳定无回归。

## 重大进展（11-12 → 11-13）

V53 → V74 全线执行（HEAD `54ab736`/`4d1b3a0` → `034f8ba`），DOC_VERSION 0.9.47 → 0.9.67。涵盖 V54–V74 共 21 个版本序列（含 V73 tutor batch 收尾、V74 旧账清理与回执补正）。

## 待办（非阻断，沿用）

- `ivsa/eda_pipeline.py:69/143/144` open().read() 建议改 with（G6 仍 3 条 ResourceWarning）
- `tests/test_v12_v17_integration.py:203` open().read() 建议改 with
- `daily_gate.json` doc_version 字段陈旧（json=0.9.3，实际 DOC_VERSION=0.9.67）
