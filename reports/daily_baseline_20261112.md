# 每日基线 7 闸报告 · 2026-11-12

- 执行时间：2026-11-12 09:09 +0800（automation 触发）
- 范围：holoaeon 4 闸 + integrative-rehab-vsa 3 闸 = 7 道闸
- 结论：**7/7 全绿 → 今日基线 OK，可推进批次。**

## 闸门逐项

| # | 闸门 | 退出码 | 结果 |
|---|------|--------|------|
| 1 | holoaeon v3_gate.py --json | 0 | 32/32 PASS（SUMS 250 条复算一致，json→reports/daily_gate.json，verdict=PASS） |
| 2 | holoaeon unittest discover -s tests | 0 | Ran 742 tests in 15.185s OK（较 11-11 的 578 +164） |
| 3 | holoaeon verify_skill_matrix.py | 0 | selftest 17/17；digest=`9a565741e1f72ab7`（无漂移）；skills=1199；order_len=19；mounted=12 core_after=12 |
| 4 | holoaeon redline_scan.py | 0 | 134 文件零违规（较 11-11 的 130 +4） |
| 5 | integrative-rehab-vsa main.py | 0 | G1–G21 21/21 PASS，断言 21/21 |
| 6 | integrative-rehab-vsa unittest discover -s tests | 0 | Ran 16 tests in 0.843s OK（3 条 ResourceWarning 非失败） |
| 7 | integrative-rehab-vsa redline_scan.py | 0 | py=49 e14=24 e13=12 total_hits=56 violations=0 |

## 工程进展（对比 11-11）

- **holoaeon**：HEAD `9657456`(V50) → `54ab736`(V53 回执，主提交 `4d1b3a0`)。11-11→11-12 间 V51–V53 已执行：
  - V51 电路学算子蒸馏批（ring17 电子域六算子 + 47 例主套测试）
  - V51R 硬件网表化融合批（hardware_gate 五件套 + 45 例 · EDA 三段与升级契约同构）
  - V52 影像域批（cinema_gate + 200 位导演索引与风格张量 + 35 例 · ring18 · DOC 0.9.46）
  - V53 色卡色值层（palette_gate + 200 位导演 6 色色值索引 + 37 例 · ring18 姊妹件 · DOC 0.9.47）
  - DOC_VERSION 0.9.43 → 0.9.47。
  - unittest 578→742（+164）、redline 130→134（+4）均来自上述 V51–V53 新增套件。
  - digest/runtime skills=1199/扩展包 order_len=19/v3_gate 32/ivsa 各闸均持平——V51–V53 为 ring17/ring18 级域闸门与算子演进，未触碰 PACK_ORDER 与维度锁，故 skill digest 不变，结构稳定无回归。
- **integrative-rehab-vsa**：HEAD 仍 `037a2d6c`（SR-20261014-28），结构稳定无变化；G1–G21、unittest 16、redline 各项与 11-11 完全持平。

## 非阻断待办（沿用 + 本轮新增）

- eda_pipeline.py:69/143/144 `open().read()` 建议改 with（ivsa G6 仍 3 条 ResourceWarning，沿用）。
- test_v12_v17_integration.py:203 `open(butler_os.__file__).read()` 改 with（沿用）。
- **本轮新增** ResourceWarning（holoaeon unittest 内，均 `open().read()`/`open().write()` 未用 with，建议后续改 with）：
  - test_check_sums.py:65 / test_check_sums.py:68（SHA256SUMS 读取）
  - test_v46_pharma_probe.py:108（`open(...,'wb').write`） / test_v46_pharma_probe.py:129（local_model_probe.py 读取）
  - test_v50_mcp_dual.py:163 / :168 / :174（MLPS3_MAPPING.md 读取，3 处）
  - palette_gate.py:216（`json.load(io.open(p))`）
- daily_gate.json `doc_version` 字段陈旧（json=0.9.3，实际 DOC_VERSION=0.9.47），属维度锁自指已知问题，不影响 32/32 PASS，建议后续投喂包对齐字段口径（沿用）。

## 元数据

- holoaeon HEAD：`54ab736 V53 回执`（主提交 `4d1b3a0`）
- holoaeon DOC_VERSION：0.9.47
- integrative-rehab-vsa HEAD：`037a2d6c`
- daily_gate.json：{passed:32, total:32, verdict:"PASS", doc_version:"0.9.3"(陈旧，见上)}
