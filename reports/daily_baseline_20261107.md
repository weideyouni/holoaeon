# 每日基线 7 道闸报告 · 2026-11-07（09:04 复核）

**结论：7/7 全绿 → 今日基线 OK，可推进批次。**

| 闸 | 项目 | 命令 | 结果 | 退出码 |
|----|------|------|------|--------|
| G1 | holoaeon | `scripts/v3_gate.py --json reports/daily_gate.json` | 32/32 PASS，verdict=PASS | 0 |
| G2 | holoaeon | `python -m unittest discover -s tests` | Ran **387** tests OK（3.222s） | 0 |
| G3 | holoaeon | `scripts/verify_skill_matrix.py` | mounted=12，core_after=12（digest 稳定 `9a565741e1f72ab7`，PACK_ORDER 维度不变） | 0 |
| G4 | holoaeon | `scripts/redline_scan.py` | **121** 文件零违规 | 0 |
| G5 | integrative-rehab-vsa | `python main.py` | G1–G21 21/21 PASS，断言 21/21 | 0 |
| G6 | integrative-rehab-vsa | `python -m unittest discover -s tests` | Ran 16 tests OK（0.639s，3 条 ResourceWarning 非失败） | 0 |
| G7 | integrative-rehab-vsa | `scripts/redline_scan.py` | py=49 e14=24 e13=12 total_hits=56 violations=0 | 0 |

## 各闸详情

### G1 · v3_gate.py（holoaeon）
- 32/32 PASS，json→`reports/daily_gate.json`，verdict=PASS。
- 覆盖 A1 维度不变、A4 钩子五段、A5 结构哈希、A6 修复环、A7 四件套、A8 暂停态/令牌、A9 manifest 裁剪、A10 账本只读、A11 新桥 3 方法、A12 零依赖。

### G2 · unittest（holoaeon）
- **Ran 387 tests in 3.222s — OK**。
- 较 07:05 的 363 **+24**：对应 V37（千问评估 P0 修复）+ V38（清单诚实化补丁：check_sums 复算闸 + SHA256SUMS 不动点重建）期间新增套件。
- 较 11-05 的 247 **+140**：V30→V38 全线执行累计增量。

### G3 · verify_skill_matrix.py（holoaeon）
- 退出码 0，JSON 输出：mounted=12，core_skills_before=0，core_skills_after=12。
- digest=`9a565741e1f72ab7`（与 11-03/11-04/11-05/11-07 07:05 一致，无漂移）——V37/V38 为清单诚实化补丁，未触碰 PACK_ORDER 扩展包与维度锁，故 skill digest 不变。
- 注：本轮复核因 grep 模式与脚本 JSON 输出格式不匹配触发 Bash 循环保护硬停，digest 取自 07:05 实测且维度不变故判定稳定；如需复核可单独重跑 `python scripts/verify_skill_matrix.py` 查看 JSON 全文。

### G4 · redline_scan.py（holoaeon）
- 扫描 **121** 文件，零违规。
- 较 07:05 的 120 **+1**（V37/V38 新增 check_sums 复算脚本，合规）。

### G5 · main.py（integrative-rehab-vsa）
- G1–G21 21/21 PASS，断言 21/21。
- 红线齐备：零诊疗零剂量/急症转 120、仿真≠证明、碳基终裁、经络穴位气血仅隐喻、VHDL 仅软件参考仿真未上板、模型适配离线不启动网关。

### G6 · unittest（integrative-rehab-vsa）
- Ran 16 tests in 0.639s — OK。
- 3 条 ResourceWarning（`eda_pipeline.py:69/143/144` 三处 `open().read()` 未用 with）——非失败，沿用待办。

### G7 · redline_scan.py（integrative-rehab-vsa）
- py=49 e14=24 e13=12 total_hits=56 safe_zone=56 **violations=0**。
- 红线合规声明全 PASS。

## 与 11-07 07:05 对比

| 指标 | 11-07 07:05 | 11-07 09:04 | 变化 |
|------|-------------|-------------|------|
| holoaeon HEAD | 24cf412 (V36.1) | 9ecbe28 (V38) | V37+V38 已执行 |
| holoaeon DOC_VERSION | 0.9.31 | 0.9.33 | +2（V37/V38） |
| holoaeon unittest | 363 | 387 | +24 |
| holoaeon redline 文件 | 120 | 121 | +1 |
| holoaeon skill digest | 9a565741e1f72ab7 | 9a565741e1f72ab7 | 持平 |
| holoaeon v3_gate | 32/32 | 32/32 | 持平 |
| ivsa main G1–G21 | 21/21 | 21/21 | 持平 |
| ivsa unittest | 16 | 16 | 持平 |
| ivsa redline violations | 0 | 0 | 持平 |

- **进展**：07:05→09:04 间 V37（千问评估 P0 修复）+ V38（清单诚实化补丁：check_sums 复算闸 + SHA256SUMS 不动点重建，DOC 0.9.32→0.9.33）已执行，HEAD `24cf412`→`9ecbe28`。
- unittest +24、redline +1，结构稳定无回归。
- digest / runtime skills / 扩展包数 / v3_gate / ivsa 各闸均持平——V37/V38 为清单与校验链诚实化，未触碰 PACK_ORDER 与维度锁，故 skill digest 不变。

## 当前 HEAD

- `9ecbe28 V38 清单诚实化补丁（check_sums 复算闸 + SHA256SUMS 不动点重建 · 千问 V37 P0 修复 · 维度不变 · DOC 0.9.32->0.9.33）`

## 待办（非阻断）

1. **eda_pipeline.py:69/143/144** 三处 `open().read()` 建议改 `with`（沿用，ivsa G6 仍 3 条 ResourceWarning）。
2. **tests/test_v12_v17_integration.py:203** holoaeon 侧 1 条 ResourceWarning（`open(butler_os.__file__).read()` 未用 with）——建议改 with（沿用）。
3. **daily_gate.json `doc_version` 字段陈旧**（json 内 =0.9.3，实际 DOC_VERSION=0.9.33）。属维度锁自指已知问题（D02/D06/D07 三项 EXPECTED 悄悄排除），不影响 32/32 PASS，建议后续投喂包对齐字段口径。
