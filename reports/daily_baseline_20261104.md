# 每日基线 7 闸检查 — 2026-11-04

- 执行时间：2026-11-04 10:19 +0800（自动化触发）
- 执行机器：Windows / git bash
- 退出码口径：每道闸以 Python 进程退出码为准，0=绿，非 0=红

## 总裁定

**7/7 全绿 → 今日基线 OK，可推进批次。**

| # | 闸 | 项目 | 退出码 | 关键结果 |
|---|----|------|:---:|------|
| 1 | v3_gate.py --json | holoaeon | 0 | 32/32 PASS，verdict=PASS，json→reports/daily_gate.json |
| 2 | unittest discover -s tests | holoaeon | 0 | Ran 180 tests in 3.197s — OK |
| 3 | verify_skill_matrix.py | holoaeon | 0 | selftest=index_digest_stable, runtime skills=1199, mounted=12, core_after=12, digest=9a565741e1f72ab7 |
| 4 | redline_scan.py | holoaeon | 0 | 扫描 106 文件，零违规 |
| 5 | main.py | integrative-rehab-vsa | 0 | G1–G21 21/21 组 PASS，断言 21/21 通过 |
| 6 | unittest discover -s tests | integrative-rehab-vsa | 0 | Ran 16 tests in 0.733s — OK（6 条 ResourceWarning，非失败） |
| 7 | redline_scan.py | integrative-rehab-vsa | 0 | py=49 e14=24 e13=12 total_hits=56 safe_zone=56 violations=0 |

## 各闸明细

### G1 holoaeon / v3_gate.py（A 系列）
- 32/32 PASS，0 失败
- json 落盘：`reports/daily_gate.json`
- 末项覆盖：A8.5 强杀续跑 DIFF=0 / A9.x 候选正文与裁剪 / A10.x 事件通道字节不变 / A11.1 新桥 3 方法 / A12.1 零依赖未破
- verdict: PASS

### G2 holoaeon / unittest
- Ran **180** tests in 3.197s — OK（0 失败 0 错误）
- 测试文件：test_holoaeon / test_l10_bayesian / test_topology_runtime / test_v12_v17_integration / test_v19_concept_anatomy / test_v20_concept_anatomy / test_v21_render
- **较 11-03（34 tests）+146**：来自 11-04 凌晨新增的 v12-v21 集成与概念解剖测试套件，规模扩张但全绿

### G3 holoaeon / verify_skill_matrix.py
- selftest：index_digest_stable 通过
- runtime dispatch：skills=1199（与 11-03 持平，稳定）
- mount：mounted=12, core_skills_before=0, core_skills_after=12
- digest=9a565741e1f72ab7（与 11-03 一致，索引无漂移）
- 四透镜 distinct_mechanisms=3，含"需人类终审"声明

### G4 holoaeon / redline_scan.py
- 扫描文件数：**106**（较 11-03 的 83 +23，新增文件均合规）
- 结果：干净（零违规）

### G5 integrative-rehab-vsa / main.py
- 自检：21/21 组 PASS，断言 21/21 通过
- 覆盖 G1–G21：知识5 CSV / 协议23 / 第六机制经络 / 赫布协作场 / runtime→graph / 跨线程Actor / EDA-VHDL数字分身 / 六大战域 / 宿主聚合 / 西医六元组 / 三场证据卡 / 模型适配横切层
- 红线声明全列：零诊疗零剂量、急症转120、C0 计算假设不写成疗效、L4 体外动物不外推、经络穴位气血仅隐喻、HRR/HDC 只建模不运行、VHDL 仅软件参考仿真未上板、模型适配离线参考不启动网关、仿真≠证明/不代决策/碳基终裁

### G6 integrative-rehab-vsa / unittest
- Ran 16 tests in 0.733s — OK
- 6 条 ResourceWarning（tracemalloc 提示），非失败，沿用历史待办
- 待办（非阻断）：`ivsa/eda_pipeline.py:69/143/144` 三处 `open().read()` 建议改 `with`

### G7 integrative-rehab-vsa / redline_scan.py
- py=49 e14=24 e13=12 total_hits=56 safe_zone=56 **violations=0**
- 红线合规声明全 PASS（不调用 GHDL/Vivado/Quartus/yosys、不上板不烧录、不 pip/npm、不启动外部 LLM/记忆/EDA、不连外部服务、不读凭证、不联网不开端口不常驻无 cron、不热插外部代码、不自动上线、强制灰度高危签核、临床零诊疗、E13 零剂量、E14 急症熔断、VHDL 仅软件参考仿真、经络穴位气血仅隐喻、HRR-HDC 只建模不运行、仿真≠证明、不代决策、碳基终裁）

## 与 11-03 对比

| 指标 | 11-03 | 11-04 | 变化 |
|------|-------|-------|------|
| holoaeon v3_gate | 32/32 | 32/32 | 持平 |
| holoaeon unittest | 34 | 180 | +146（v12-v21 新套件） |
| holoaeon runtime skills | 1199 | 1199 | 持平 |
| holoaeon redline 文件 | 83 | 106 | +23 |
| holoaeon digest | 9a565741e1f72ab7 | 9a565741e1f72ab7 | 无漂移 |
| vsa main 闸 | 21/21 | 21/21 | 持平 |
| vsa unittest | 16 | 16 | 持平 |
| vsa redline violations | 0 | 0 | 持平 |

**结论：规模小幅扩张（unittest +146、redline +23 文件），结构稳定无回归；digest 无漂移、runtime skills 持平、红线零违规。可推进批次。**

## 待办（非阻断，沿用）

- integrative-rehab-vsa `ivsa/eda_pipeline.py:69/143/144` 三处 `open().read()` 改 `with` 上下文（消除 ResourceWarning）
