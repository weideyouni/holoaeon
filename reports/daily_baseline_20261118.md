# 每日基线 7 闸检查 · 2026-11-18

- **运行时间**：2026-11-18 15:52 +0800（自动定时任务 0cc19816）
- **结论**：**7/7 全绿 → 今日基线 OK，可推进批次。**
- **当前 HEAD**：
  - holoaeon：`09774fb V87A-CTUP-V13: 跨线程联通协议 v1.3（现场节点 N6 + 项目注册表 N7）全员加载`（11-17 `f2e2147 V85 六件治理批` → `09774fb V87A`，V86/V87/V87A 已执行）
  - integrative-rehab-vsa：`e230a922 SR-20261117-34: V87-MOLT-GENE-CTUP 升级维度git备份`（与 11-17 同 HEAD，未变）
- **DOC_VERSION**：`0.9.79`（`holoaeon/spec.py`，V85 六件治理批锁定，V86/V87/V87A 未升）

## 各闸明细（退出码均 0）

| # | 闸门 | 项目 | 结果 | EXIT |
|---|---|---|---|---|
| 1 | v3_gate.py | holoaeon | **34/34 PASS**，A1–A14.1 全绿，SUMS 354 条复算一致（report_only，不自动重建） | 0 |
| 2 | unittest discover | holoaeon | 主段 **Ran 2374 tests OK (skipped=3) in 64.908s** + 子段 Ran 37 tests OK in 1.554s | 0 |
| 3 | verify_skill_matrix.py | holoaeon | digest=`9a565741e1f72ab7`（G3 verdict=PASS，F1–F7 全 OK），skills=1199，order_len=19，mounted=12 core_after=12 | 0 |
| 4 | redline_scan.py | holoaeon | 扫描文件数 **159**，零违规 | 0 |
| 5 | main.py | integrative-rehab-vsa | **G1–G21 21/21 PASS**，断言 21/21 通过，红线全合规（零诊疗零剂量/急症转120/仿真≠证明/碳基终裁） | 0 |
| 6 | unittest discover | integrative-rehab-vsa | **Ran 16 tests OK in 0.848s**（6 条 ResourceWarning 非失败） | 0 |
| 7 | redline_scan.py | integrative-rehab-vsa | py=49 e14=24 e13=12 total_hits=56 safe_zone=56 **violations=0** | 0 |

## 与 11-17 对比

| 维度 | 11-17 | 11-18 | Δ | 说明 |
|---|---|---|---|---|
| holoaeon HEAD | `f2e2147 V85` | `09774fb V87A` | +3 批 | V86/V87/V87A 期间执行（CTUP 跨线程联通协议 v1.3：现场节点 N6 + 项目注册表 N7 全员加载） |
| ivsa HEAD | `e230a922 SR-20261117-34` | `e230a922 SR-20261117-34` | 0 | 与昨日同头，未变 |
| holoaeon unittest | Ran 2374 OK (skipped=3) 64.847s | Ran 2374 OK (skipped=3) 64.908s | 0 | 规模持平，无新增套件 |
| holoaeon redline 文件数 | 159 | 159 | 0 | 持平 |
| skill digest | `38adbb82332911b7` | `9a565741e1f72ab7` | 回滚 | V85 临时值已撤销，恢复历史稳定值（G3 verdict=PASS 非漂移） |
| holoaeon SUMS 条数 | 354 | 354 | 0 | 持平 |
| holoaeon 闸门数 | 34 | 34 | 0 | 持平 |
| ivsa 闸门数 | 21 | 21 | 0 | 持平 |
| ivsa unittest | Ran 16 OK 0.858s | Ran 16 OK 0.848s | 0 | 持平 |
| ivsa redline hits | 56 | 56 | 0 | 持平 |
| DOC_VERSION | 0.9.79 | 0.9.79 | 0 | V85 锁定，V86/V87/V87A 未升 |

## 关键观察

### digest 回滚（非阻断，需后续核查台账口径）

- **链路**：11-16 `9a565741e1f72ab7` → 11-17 `38adbb82332911b7`（V85 governable 三态化采纳）→ 11-18 `9a565741e1f72ab7`（V86/V87/V87A 回滚）
- **判定**：G3 verdict=PASS 且 F1–F7 全 OK，verify_skill_matrix 当前接受 `9a565741e1f72ab7` 为合法 digest，**非漂移告警**。
- **建议**（非阻断）：后续投喂包核查 digest 台账口径——`9a565741e1f72ab7` 是否正式纳为唯一合法值（撤销 V85 的 `38adbb82332911b7` 临时值），或在台账中并存双值。

### V86/V87/V87A 性质

- **V86**（ivsa SR-20261117-34，11-17 已执行）：CTUP 升级维度 git 备份——四人组核验豆包 NEIKE 五地闭合 + CTUP 回执（三地同头 e1ff87f/凭据零明文/玉安159-71/V86收口12碎片300格201登记theta0.592双态2/3主套2285）；三修正（认账V86恒真死守卫/撤回receipt head误判/补正V85判据强耦合）；CTUP 四节点升格基因位点 + 第九面；纯策划不直动仓。
- **V87/V87A**（holoaeon HEAD 09774fb，11-17→11-18 间执行）：跨线程联通协议 v1.3——现场节点 N6 + 项目注册表 N7 全员加载。
- **共同性质**：均为协议/联通层与跨线程治理演进，**未触碰 PACK_ORDER 与维度锁**，故 skill digest 字段回滚到 V85 前稳定值；holoaeon unittest 2374/redline 159/SUMS 354 均持平，结构稳定无回归。

## 待办（非阻断，沿用）

- `eda_pipeline.py:69/143/144` 三处 `open().read()` 改 `with`（ivsa G6 仍 6 条 ResourceWarning 非失败）
- `tests/test_v12_v17_integration.py:203` `open(butler_os.__file__).read()` 未用 `with`（1 条 ResourceWarning）
- `daily_gate.json` `doc_version` 字段陈旧（=0.9.3，实际 `spec.py` DOC_VERSION=0.9.79，维度锁自指已知问题，不影响 34/34 PASS）
- digest 台账口径核查（11-17 `38adbb82332911b7` → 11-18 `9a565741e1f72ab7`，G3 自判 PASS 非阻断）

## 阻断待办

- **无**。今日 7/7 全绿，无阻断项。

---

**判定**：今日基线 OK，可推进批次。
