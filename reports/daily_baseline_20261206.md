# 每日基线 7 闸检查 — 2026-12-06 09:05 +0800

## 总判定

**基线红，停工报障。闸 1 红（A12 SHA256SUMS 复算失败），闸 2–7 全绿。**

连续第 7 轮 RED（11-30 / 12-01 / 12-02 / 12-04×2 / 12-05 / 12-06），A12 阻断自 V104 起未修复，HEAD 自 12-05 起未动。不得推进批次。

## 7 闸明细

| # | 闸门 | 退出码 | 状态 | 关键数据 |
|---|------|--------|------|----------|
| 1 | holoaeon v3_gate.py | 1 | **RED** | A12 失败：gate_fusion_v4.json listed=`a9ccd404c076` actual=`c9172de52101`（与 12-02/12-04/12-05 完全一致）；daily_gate.json 为 stale PASS 快照 |
| 2 | holoaeon unittest | 0 | GREEN | Ran 2471 tests OK（70.292s，skipped=3）；verdict=PASS digest=`38adbb82332911b7` F1–F7 全 OK |
| 3 | holoaeon verify_skill_matrix.py | 0 | GREEN | mounted=12 core_after=12；digest 双口径 runtime=`9a565741e1f72ab7` / G2流=`38adbb82332911b7`（连续十九轮稳定 11-17 至 12-06）；F1–F7 全 OK verdict=PASS |
| 4 | holoaeon redline_scan.py | 0 | GREEN | 164 文件零违规（与 12-05 持平） |
| 5 | ivsa main.py | 0 | GREEN | G1–G21 21/21 PASS，断言 21/21 |
| 6 | ivsa unittest | 0 | GREEN | Ran 16 tests OK（0.973s，3 条 ResourceWarning 非失败） |
| 7 | ivsa redline_scan.py | 0 | GREEN | py=49 e14=24 e13=12 total_hits=56 violations=0 |

## 闸 1 RED 明细

```
AssertionError: SHA256SUMS 复算不通过（改元文件后必须先跑批次重建 P38-A；闸只阻断不重建）：
[{'file': 'reports/gate_fusion_v4.json', 'listed': 'a9ccd404c076', 'actual': 'c9172de52101'}]
```

- 漂移文件仅 1 处：gate_fusion_v4.json（asset_census.json 自 12-02 起已修复）
- listed=`a9ccd404c076`（台账记录值，V104 时的快照）
- actual=`c9172de52101`（当前文件实际 SHA，自 12-02 起未变）
- daily_gate.json 为 stale PASS 快照（json 自称 34/34 但实跑 RED）

## 当前 HEAD

- holoaeon：`c08116b V107: 穿搭词库100条三批结构化+hebbian 2799边探针+万字导学播客逐字稿`（与 12-05 相同，连续 2 轮未变）
- ivsa：`5fad59bb boot 复跑收据刷新 2026-11-29T09:32`（与 12-01 起相同，未变）

## 根因与演进

A12「改元不重建」跨层累计第 7 次（A12 SUMS ×4 / genome ×2 / claims ×1），本轮为 A12 第 4 次且连续 7 轮 RED 同型阻断。

- V104 落地方剂速查手册批次时改动了 gate_fusion_v4.json 但未触发 P38-A 批次重建 SHA256SUMS，导致 listed/actual 漂移。
- V105–V107（穿搭词库 + hebbian 探针 + 导学播客）未触碰 gate_fusion_v4.json，既未修复也未恶化阻断。
- 闸 2（unittest）自 11-30 起持续绿：genome 层（FG-V3 重钉）+ claims 层（V104 重钉）均无残留断点。
- 根因治理（pre-commit/CI 钩子强制 P38-A）自 11-20 提出至今 **15 轮未落地**，故障周期性重现。

## 阻断待办

- **[阻断] 闸 1 A12**：跑 P38-A 批次重建 SHA256SUMS，使 gate_fusion_v4.json（actual=`c9172de52101`）回写台账，重跑 v3_gate 确认 PASS（预期 34/34）。修复前不得推进批次。修复后即可推进（闸 2 已绿，genome/claims 无残留）。
- **[根因治理] pre-commit/CI 钩子强制重建**（15 轮未落地，强烈建议本轮上线）：凡触碰 spec.py / DOC_VERSION / gate_fusion_v4.json / asset_census.json / README / 清单 / claim 源强制触发 P38-A + genome spec_sha256 重钉 + claims source_sha16/verified_at 重钉。

## 非阻断待办（沿用）

- eda_pipeline.py:69/143/144 改 with（ivsa G6 仍 3 条 ResourceWarning）
- test_v12_v17_integration.py:203 改 with
- daily_gate.json doc_version 字段陈旧（=0.9.3，实际以 VERSION 锁为准）
- digest 台账口径（`38adbb82332911b7` 十九轮稳定，建议正式纳为合法 digest）
- FileNotFoundError nope.json（v75_claims 路径 negative-case 打印，建议核查静默）

## 执行命令

```
cd F:\doubaowork\holoaeon && python scripts/v3_gate.py --json reports/daily_gate.json && python -m unittest discover -s tests && python scripts/verify_skill_matrix.py && python scripts/redline_scan.py
然后 cd F:\doubaowork\开源发布_中西医融合康复工程_20261026\integrative-rehab-vsa && python main.py && python -m unittest discover -s tests && python scripts/redline_scan.py
```

注：用户原指令为 `&&` 链式执行（闸 1 短路则后续不跑）。为获取全 7 闸状态以判定基线，本轮各闸独立执行并分别记录退出码。
