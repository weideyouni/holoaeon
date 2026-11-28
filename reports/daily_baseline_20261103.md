# 每日基线 7 闸报告 · 2026-11-03

- 执行时间：2026-11-03 09:11 +0800（自动化触发）
- 触发器：automation 0cc19816（每日基线 7 闸）
- 退出码聚合：G1=0 G2=0 G3=0 G4=0 G5=0 G6=0 G7=0

## 结论

**今日基线 OK，可推进批次。**

7/7 全绿，无红闸。

## 闸门明细

### holoaeon（4 闸，F:\doubaowork\holoaeon）

| 闸 | 脚本 | 退出码 | 关键数据 |
|----|------|--------|----------|
| G1 | `scripts/v3_gate.py --json reports/daily_gate.json` | 0 | 32/32 PASS，verdict=PASS，json 已落 `reports/daily_gate.json` |
| G2 | `python -m unittest discover -s tests` | 0 | 34 tests OK（0.161s） |
| G3 | `scripts/verify_skill_matrix.py` | 0 | selftest 17/17 ok；pack core_after=6；runtime skills=1199，digest=9a565741e1f72ab7；mounted=12，core_after=12；thread_probe distinct=1；quartet 四透镜 3 机制 |
| G4 | `scripts/redline_scan.py` | 0 | 扫描 83 文件，零违规 |

### integrative-rehab-vsa（3 闸，F:\doubaowork\开源发布_中西医融合康复工程_20261026\integrative-rehab-vsa）

| 闸 | 脚本 | 退出码 | 关键数据 |
|----|------|--------|----------|
| G5 | `main.py` | 0 | G1–G21 自检 21/21 PASS，断言 21/21；红线声明齐备（零诊疗零剂量/急症转120/经络仅隐喻/仿真≠证明/碳基终裁） |
| G6 | `python -m unittest discover -s tests` | 0 | 16 tests OK（0.730s） |
| G7 | `scripts/redline_scan.py` | 0 | py=49 e14=24 e13=12 total_hits=56 safe_zone=56 violations=0 |

## 与昨日（2026-11-02 09:03）对比

| 指标 | 昨日 | 今日 | 变化 |
|------|------|------|------|
| holoaeon v3_gate | 32/32 | 32/32 | 持平 |
| holoaeon unittest | 34 / 0.167s | 34 / 0.161s | 持平（略快） |
| holoaeon redline 文件数 | 68 | 83 | +15（新增文件均合规） |
| holoaeon runtime skills | 1199 | 1199 | 持平 |
| ivsa main.py | 21/21 | 21/21 | 持平 |
| ivsa unittest | 16 / 0.826s | 16 / 0.730s | 持平（略快） |
| ivsa redline py 文件 | 49 | 49 | 持平 |

结论：规模小幅扩张（redline 覆盖 +15 文件），结构稳定，无回归。

## 待办（非阻断，沿用）

- `ivsa/eda_pipeline.py:69/143/144` 三处 `open(...).read()` 未用 `with`，触发 ResourceWarning（不影响测试通过）。建议改 `with open(...) as f: raw = f.read()`。本轮 G6 仍出现 3 条该警告，与昨日一致。

## 产物

- `F:\doubaowork\holoaeon\reports\daily_gate.json`（G1 刷新）
- `F:\doubaowork\holoaeon\reports\daily_baseline_20261103.md`（本报告）
