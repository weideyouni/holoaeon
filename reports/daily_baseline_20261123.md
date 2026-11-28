# 每日基线 7 闸报告 — 2026-11-23 09:08 +0800

## 结论

**7/7 全绿 → 今日基线 OK，可推进批次。**

各闸退出码均 0，无阻断、无回归。

## 7 道闸明细

| # | 闸 | 退出码 | 结果 |
|---|---|---|---|
| 1 | holoaeon `v3_gate.py --json reports/daily_gate.json` | 0 | **34/34 PASS**（SUMS 363 条复算一致，A12 PASS，verdict=PASS，failed=[]） |
| 2 | holoaeon `unittest discover -s tests` | 0 | **Ran 2415 tests OK (skipped=3)** 72.514s（与 11-21/11-22 持平） |
| 3 | holoaeon `verify_skill_matrix.py` | 0 | selftest 17/17，digest=`38adbb82332911b7`（连续七轮稳定），runtime.digest=`9a565741e1f72ab7`（双口径），mounted=12 core_after=12，order_len=19，skills=1199，F1–F7 全 OK，verdict=PASS |
| 4 | holoaeon `redline_scan.py` | 0 | **160 文件零违规**（与 11-22 持平） |
| 5 | integrative-rehab-vsa `main.py` | 0 | **G1–G21 21/21 PASS**，断言 21/21 通过 |
| 6 | integrative-rehab-vsa `unittest discover -s tests` | 0 | **16 tests OK** 0.792s（3 条 ResourceWarning 非失败） |
| 7 | integrative-rehab-vsa `redline_scan.py` | 0 | py=49 e14=24 e13=12 total_hits=56 safe_zone=56 **violations=0** |

## 闸 1 v3_gate 详单（34/34）

A1 维度不变 25/47/9、A4.1–A4.4 管道钩子、A5.1–A5.4 哈希不变性、A6.1–A6.5 缺参/类型/多余字段/修复环自愈/超限、A7.1–A7.3 四件套/eval_diff/judge 披露、A8.1–A8.5 暂停态序列化/令牌/三档/强杀续跑、A9.1–A9.4 manifest 常驻/候选读正文/裁剪命中率/二次命中、A10.1–A10.4 账本不变/并排比较/事件类型/事件通道字节、A11.1 新桥 conformance、A12.1 零依赖未破、A13.1 ci 双向对齐、A14.1 恒真判据金哨 — 全 PASS。

## 闸 5 ivsa G1–G21 详单（21/21）

G1 身份/协议/门禁令牌/六机制、G2 锁数(1331²/曼陀罗/希尔伯特/卡尔曼17通道)、G3 心跳(70体/8700-8769/768维/α0.18)、G4 ThreadBus 域锁 rehab、G5 心跳运行/全息自检、G6 细胞骨架 L3×4、G7 皮肤八层 L1-L8、G8 皮肤闸门(E14/E13/正常/门禁令牌)、G9 语义十模块/路由、G10 知识5 CSV、G11 协议23/40科/168分身、G12 第六机制经络、G13 赫布协作场、G14 runtime→graph、G15 跨线程Actor(11成功/RT05隔离1)、G16 EDA/VHDL数字分身(14断言)、G17 六大战域、G18 宿主聚合、G19 西医六元组(8卡/七军团/七慢病/4挂载)、G20 三场证据卡(磁5/电3/液5/rTMS-L2/PEMF骨不连-L1)、G21 模型适配横切层 — 全 PASS，断言 21/21。

红线声明：零诊疗零剂量/急症转120、C0 计算假设不写成疗效、L4 体外动物不外推/场参数化、经络穴位气血仅隐喻、HRR/HDC 只建模不运行、VHDL 仅软件参考仿真未上板、模型适配离线参考不启动网关、仿真≠证明/不代决策/碳基终裁。

## 当前 HEAD

| 仓 | HEAD | 较 11-22 |
|---|---|---|
| holoaeon | `d749eb3 NA-V1b 收尾：CTUP netaeon 头/条目本位对齐 + SUMS 同步` | `1ca8ed3 V89-I` → `d749eb3 NA-V1b`（V89-I 后 NA-V1b 已执行） |
| integrative-rehab-vsa | `85ca14f5 PA-V1 收口` | 未变（与 11-21/11-22 一致） |

## 与 11-22 对比

- **结构稳定无回归**：unittest 2415（持平）、redline 160（持平）、digest `38adbb82332911b7`（第七轮稳定，双口径 runtime.digest `9a565741e1f72ab7`）、ivsa G1–G21 21/21、ivsa redline violations=0。
- **A12 无回归**：本轮 SUMS 363 条复算一致（11-22 为 362，+1，疑似 NA-V1b 收尾新增条目已纳入 P38-A 台账），A12 PASS。"改元不重建"同型故障本轮未重现（第 4 次故障已于 11-21 由 V89-A 修复并保持绿）。
- **进展**：V89-I → NA-V1b（CTUP netaeon 头/条目本位对齐 + SUMS 同步），为跨线程联通协议层与清单同步演进，未触碰 PACK_ORDER 与维度锁，skill digest 不变。
- **根因治理仍未落地**：A12 改元不重建已 4 次重现（11-14/11-16/11-20，11-21 修复），强烈建议 pre-commit/CI 钩子强制触发 P38-A，否则下一轮改元仍回归。

## 待办（非阻断，沿用）

- `eda_pipeline.py:69/143/144` open().read() 改 with（ivsa G6 仍 3 条 ResourceWarning）
- `test_v12_v17_integration.py:203` open().read() 改 with
- `daily_gate.json` doc_version 字段陈旧（=0.9.3，实际以 VERSION 锁为准）
- digest 台账口径核查：`38adbb82332911b7` 已连续七轮稳定（11-17 至 11-23），建议正式纳为合法 digest
- A12 改元不重建根因治理：pre-commit/CI 钩子强制 P38-A（已 4 次同型故障，3 次修复，仍待根治）

---

_本报告由每日基线自动化（automation-0cc19816）于 2026-11-23 09:08 +0800 自动生成。_
