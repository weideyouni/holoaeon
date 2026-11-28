# 每日基线 7 闸检查 — 2026-11-08 14:28 +0800

## 结论

**7/7 全绿 → 今日基线 OK，可推进批次。**

| # | 闸门 | 项目 | 退出码 | 结果 |
|---|------|------|--------|------|
| 1 | v3_gate.py --json | holoaeon | 0 | 32/32 PASS |
| 2 | unittest discover -s tests | holoaeon | 0 | Ran 387 tests in 3.398s OK |
| 3 | verify_skill_matrix.py | holoaeon | 0 | digest=9a565741e1f72ab7（稳定），mounted=12，core_after=12，skills=1199 |
| 4 | redline_scan.py | holoaeon | 0 | 121 文件零违规 |
| 5 | main.py | integrative-rehab-vsa | 0 | G1–G21 21/21 PASS，断言 21/21 |
| 6 | unittest discover -s tests | integrative-rehab-vsa | 0 | Ran 16 tests in 0.835s OK（3 条 ResourceWarning 非失败） |
| 7 | redline_scan.py | integrative-rehab-vsa | 0 | py=49 e14=24 e13=12 total_hits=56 violations=0 |

## 各闸明细

### holoaeon（4 闸）

**G1 v3_gate.py** — 32/32 PASS
- A1 维度不变 25/47/9
- A4.1–A4.4 五段钩子 / 管道 dump / 抛错定位
- A5.1–A5.4 结构哈希 / 序列化回放 / span 树不变
- A6.1–A6.5 缺参类型错指名 / 修复环自愈超限
- A7.1–A7.3 四件套齐全 / eval_diff / judge 只披露
- A8.1–A8.5 暂停态恢复 / 令牌校验 / 三档保证 / 强杀续跑 DIFF=0
- A9.1–A9.4 manifest 常驻 / 候选读正文 / 裁剪不降命中 / 二次逐字节相同
- A10.1–A10.4 账本不变 / 并排比较 / 事件类型 / 事件通道不变
- A11.1 新桥 conformance / A12.1 零依赖未破
- json → reports/daily_gate.json
- SUMS：250 条复算一致

**G2 unittest** — Ran 387 tests in 3.398s OK

**G3 verify_skill_matrix.py**
- selftest：index_digest_stable
- digest = `9a565741e1f72ab7`（与 11-07 一致，无漂移）
- runtime skills = 1199
- mounted = 12，core_skills_before = 0，core_skills_after = 12
- PACK_ORDER 维度不变

**G4 redline_scan.py** — 扫描 121 文件，干净（零违规）

### integrative-rehab-vsa（3 闸）

**G5 main.py** — G1–G21 21/21 PASS
- 知识 CSV / 协议 / 经络 / 赫布场 / graph / Actor / EDA-VHDL / 六大战域 / 宿主聚合 / 西医六元组 / 三场证据卡 / 模型适配横切层
- 红线：零诊疗零剂量 / 急症转120 / C0 不写疗效 / L4 不外推 / 经络穴位气血仅隐喻 / HRR-HDC 只建模 / VHDL 仅软件参考 / 仿真≠证明 / 碳基终裁

**G6 unittest** — Ran 16 tests in 0.835s OK
- 3 条 ResourceWarning（eda_pipeline.py:69/143/144 open().read() 未用 with），非失败

**G7 redline_scan.py** — py=49 e14=24 e13=12 total_hits=56 violations=0

## 版本快照

- HEAD：`6edfdd7 V39 README 工程宣言 V3（九章宣言 + 八条公理 + 愿景公开信入仓 · 英文 Manifesto 同步 · 纯文档零代码 · 维度不变 · DOC 0.9.33 不升）`
- DOC_VERSION：0.9.33（V39 纯文档不升版本）
- daily_gate.json doc_version：0.9.3（陈旧字段，维度锁自指已知问题 D02/D06/D07，不影响 32/32 PASS）

## 对比 11-07 09:04

| 指标 | 11-07 09:04 | 11-08 14:28 | 变化 |
|------|-------------|-------------|------|
| v3_gate | 32/32 | 32/32 | 持平 |
| unittest | 387 | 387 | 持平 |
| digest | 9a565741e1f72ab7 | 9a565741e1f72ab7 | 无漂移 |
| redline 文件 | 121 | 121 | 持平 |
| ivsa main.py | 21/21 | 21/21 | 持平 |
| ivsa unittest | 16 | 16 | 持平 |
| ivsa redline | violations=0 | violations=0 | 持平 |
| HEAD | 9ecbe28 (V38) | 6edfdd7 (V39) | +1 提交（纯文档） |

V39 为 README 工程宣言 V3（九章宣言 + 八条公理 + 愿景公开信），纯文档零代码，维度不变，DOC 0.9.33 不升。所有工程闸门数值与 11-07 完全持平，无回归。

## 待办（非阻断）

1. `eda_pipeline.py:69/143/144` open().read() 改 with（沿用，ivsa G6 仍 3 条 ResourceWarning）。
2. `tests/test_v12_v17_integration.py:203` open().read() 未用 with（沿用）。
3. daily_gate.json `doc_version` 字段陈旧（=0.9.3，实际 0.9.33），维度锁自指已知问题，不影响 PASS。
