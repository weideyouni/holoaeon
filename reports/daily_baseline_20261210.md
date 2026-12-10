# 每日基线报告 — 2026-12-10

> 7 道闸全绿基线检查（holoaeon 4 闸 + integrative-rehab-vsa 3 闸）
> 执行时间：2026-12-10 09:19 +0800

## 结论

**今日基线 OK，可推进批次。**

7/7 全绿，各闸退出码均 0。连续第 3 轮 GREEN（12-08/12-09/12-10），A12 SUMS 复算阻断自 V110 关闭后保持绿，闸 2 自 11-30 起持续绿，genome/claims 层无残留断点。

## 闸门明细

| # | 闸门 | 退出码 | 结果 |
|---|------|--------|------|
| 1 | holoaeon v3_gate.py | 0 | **34/34 PASS**，verdict=PASS，failed=[]；SUMS 464 条复算一致，A12 复算一致非 stale；A13.1 ci 双向对齐 / A14.1 drift=[] 恒真判据金哨 |
| 2 | holoaeon unittest | 0 | 三段全 OK：35 + 37 + 2525 = **2597 tests**（主段 44.442s，skipped=3）；verdict=PASS；1× FileNotFoundError nope.json（v75_claims 路径 negative-case 打印，非失败）；多条 ResourceWarning（已知非阻断） |
| 3 | holoaeon verify_skill_matrix.py | 0 | selftest 17/17 PASS；digest=9a565741e1f72ab7（runtime 口径，与历史 runtime 口径一致）；order_len=21，mounted=12 core_after=12；F1–F7 全 OK verdict=PASS |
| 4 | holoaeon redline_scan.py | 0 | 167 文件零违规（与 12-09 持平） |
| 5 | integrative-rehab-vsa main.py | 0 | G1–G21 **21/21 PASS**，断言 21/21 通过；红线全段合规 |
| 6 | integrative-rehab-vsa unittest | 0 | 16 tests OK（0.744s，3 条 ResourceWarning 非失败） |
| 7 | integrative-rehab-vsa redline_scan.py | 0 | py=49 e14=24 e13=12 total_hits=56 violations=0 |

## 当前 HEAD

- **holoaeon**：`b9d5ac6 V110 记账入账：11-30~12-07 日账7/日闸7/周账2/月账1 + legion4/mirraeon1/polisaeon1 共 23 件落册；SHA256SUMS 与 gate_fusion_v4 复算同步，五地清单重建 drift=[]（169 repo/28 package）`
  - 与 12-08/12-09 相同，连续 3 轮未变。
  - 工作树存在 `AGENT_FEED_V111_JP_FED_LINGUA_NODE_20261210.md`（12-10 08:06 创建），V111 投喂包待执行端执行，HEAD 尚未推进。
- **integrative-rehab-vsa**：`4ca39362 SR-20261210-37 五人组 R20 全家族修正总纲策划登记（升级维度=R20-FAMILY-FIX 三段 16 项，版本=V112/MR-V12/FG-V4 待执行）`
  - 较 12-09 的 `5fad59bb` 有推进；属策划登记类提交，未触碰红线/测试/维度锁，故闸 5/6/7 仍全绿。

## 对比 12-09

- 全部 7 闸数值与 12-09 完全持平（unittest 2597 / redline 167 / digest runtime / ivsa G1–G21 21/21 + 16 tests + violations=0）。
- holoaeon HEAD 两轮未动；ivsa HEAD 推进（策划登记类，无回归）。
- A12 SUMS 复算连续 3 轮绿（V110 重建台账后未再改元漂移）。
- SUMS 条数 464（A12 复算一致，非 stale）。

## 进展

- A12「改元不重建」阻断自 12-08 由 V110 正式关闭后，连续 3 轮（12-08/09/10）保持绿，未重现 11-30~12-07 连续 8 轮 RED 的 stale 状态。
- 闸 2 自 11-30 起持续绿，genome 层（FG-V3 重钉 spec_sha256）/ claims 层（V104 重钉 PHC-2025 source_sha16）均无残留断点。

## 待办（非阻断，沿用）

- `ivsa/eda_pipeline.py:69/143/144` open().read() 改 with（ivsa G6 仍 3 条 ResourceWarning）。
- `holoaeon/tests/test_v12_v17_integration.py:204` open().read() 改 with。
- `holoaeon/tests/test_check_sums.py:65/68` 改 with。
- `holoaeon/tests/test_v46_pharma_probe.py:108(wb write)/129` 改 with。
- `holoaeon/tests/test_v50_mcp_dual.py` MLPS3_MAPPING.md 改 with。
- `daily_gate.json` doc_version 字段陈旧（=0.9.3，实际以 VERSION 锁为准）。
- digest 台账口径：`38adbb82332911b7`（G2 流口径）自 11-17 起历史多轮稳定；本轮 verify_skill_matrix JSON 输出仅显式呈现 runtime 口径 `9a565741e1f72ab7`，selftest 17/17 + verdict=PASS 非阻断。建议下一投喂包核查 G2 流字段输出口径并正式纳定合法 digest。
- `FileNotFoundError nope.json`（v75_claims 路径 negative-case 打印，建议核查静默）。
- **A12 改元不重建根因治理**：pre-commit/CI 钩子强制 P38-A 自 11-20 提出至今 **18 轮未落地**。V110 是事后重建而非钩子前置拦截，下一轮改元若忘记重建仍会回归。强烈建议本轮上线钩子：凡触碰 spec.py/DOC_VERSION/gate_fusion_v4.json/asset_census.json/README/清单/claim 源强制触发 P38-A + genome spec_sha256 重钉 + claims source_sha16/verified_at 重钉。

## 下一步

基线绿，可推进批次。V111 投喂包（JP-FED-LINGUA-NODE，lingua_node 语言节点）待执行端执行；ivsa R20-FAMILY-FIX 三段 16 项（V112/MR-V12/FG-V4）待执行。
