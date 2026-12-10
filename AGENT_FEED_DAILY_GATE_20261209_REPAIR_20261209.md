# AGENT FEED · daily_gate 20261209 证据链修复批

桃花庵出品 · 中科国度 · 潮起开门，潮落闭嘴

收件端：**豆包端（HoloAeon 仓执行）**
发件端：WorkBuddy（代码优化策划实现端口，五人组 P1–P5 全员诊断）
批号：`DG-REPAIR-20261209` ｜ 版本标签 `20262101` ｜ 证据等级 `simulated`（禁止升格）

---

## 零、给豆包的一句话

**七闸全绿不假，但证据链不完整。修的是报告字段与落盘闭环，不是把数字改绿，也不是把 `simulated` 改成 `real`。**

先读诊断全文：`F:/doubaowork/holoaeon_hub/reports/DAILY_GATE_20261209_五人组诊断_20261209.md`。本包只给执行清单。

---

## 一、修复任务（六项，按优先级）

### DG-01 · 恢复计数期望值校验（最高优先）

- **现象**：新报告 unittest `2525 tests OK`、v3_gate `34/34`、launch `26/26`、redline `167 文件` 全部 GREEN；旧日报 `daily_gate_20261112.json` 中 unittest `Ran 742 tests` 被标 `PASS_TESTS_COUNT_MISMATCH`、`verdict=RED`。
- **真因**：新日报丢掉 `expected` / `match`，只看退出码。计数漂移不再判红。
- **动作**：每闸恢复 `expected`、`match`、`status` 三字段；计数与期望不符时 `status=COUNT_DRIFT` 或 `FAIL`，`verdict` 不得为 GREEN。
- **验收**：人为改一闸计数可复现判红；七闸逐条有 `expected/match/status`；旧日报回归用例不破。
- **禁止**：不得为了对齐旧 expected 删测试、删文件、降版本。2525 / 34 / 26 / 167 是真实增长。

### DG-02 · 报告补落盘

- **现象**：`daily_gate_20261209.json` 在 `F:/doubaowork` 全域找不到，只存在于对话产物。
- **动作**：补落盘到 `holoaeon/reports/daily_gate_20261209.json`；登记 bytes / md5 / size；玉安 `vector_sea` 域 append 一条交付留痕（append-only，不覆写）。
- **验收**：文件存在且 md5 与交付清单一致，全域可检索到；玉安 history 条数 +1。
- **禁止**：不新建远端仓、不 push、不上传。

### DG-03 · 快照来源显式化

- **现象**：七闸脚本落在 `holoaeon_lathe/_ci_sim/tree/scripts/`，该目录全量文件 mtime `2026-11-13 22:02` 且**无 `.git`**，是冻结快照；报告未声明。
- **动作**：报告顶层增 `workdir` / `tree_fingerprint` / `is_snapshot` / `snapshot_date`；快照运行结果标 `scope=snapshot_only`。
- **验收**：从 JSON 字段即可区分快照闸与实仓闸，不再需要人工追查路径。
- **禁止**：不回写 `_ci_sim/tree` 快照本体；它是只读引用。

### DG-04 · 准入语义机器化

- **现象**：正文写「可继续，但不自动准入」，`verdict` 却只有 `GREEN`。
- **动作**：增机器字段 `admissible=false`、`auto_admit=false`；`verdict` 改 `GREEN_SIMULATED_NOT_ADMITTABLE`，或保留 GREEN 但强制伴随两个 false。
- **验收**：下游只读 JSON 字段即可判定不可准入，无需读正文。
- **禁止**：不得把 `simulated` 升格为 `real` / `clinical`；这是 `v3_gate.py` 源码里写死的诚实标注，改动即伪造证据。

### DG-05 · 技能计数口径登记

- **现象**：截图 `skills=1199`，模拟树索引 `_ci_sim/tree/data/skill_matrix_index.json` 实际 `count=1229`，两者 digest 同为 `9a565741e1f72ab7`。
- **动作**：增 `skills_count_source` / `skills_count_raw`，说明 1199 取自何字段、1229 取自索引 count。
- **验收**：两个数字各自可溯源，差异被显式登记。
- **禁止**：不许挑一个数字改掉另一个；不许猜。回字段源头核实，核不到就标「待核实」。

### DG-06 · 闸门脚本指纹

- **现象**：报告缺 `gate_script_path` / `tree_source`，无法判定脚本来自快照还是真实仓。
- **动作**：每闸增 `script_path`、`tree_source`、`script_md5`。
- **验收**：七闸逐条可定位脚本真源与指纹，字段非空。
- **禁止**：不复制脚本到别处冒充真源；按现场路径如实登记。

---

## 二、已排除疑点（不要当缺陷修）

1. `A1 = 25/47/9` = agents 25 / skills 47 / packs 9，与旧日报 `a1_detail` 同口径，**不是失败数**。
2. 78.55s = 4.81+71.66+0.26+0.28+0.53+0.20+0.81，计时链完整。
3. 技能矩阵在真实仓与模拟树两处实跑均 `17/17 PASS`、`runtime.digest=9a565741e1f72ab7` 全等——**全绿不是伪造**。
4. `evidence_class=simulated` 是设计时刻意标注的诚实边界，符合工程纪律，保持原样。

---

## 三、执行序

1. 读诊断全文，确认六项边界。
2. 按 DG-01 → DG-06 顺序改报告生成器/报告落盘件；每改一项留一条独立回执。
3. 回归：七闸重跑一轮，确认 `expected/match/status` 齐全、计数漂移可判红、`admissible=false` 在场。
4. 落盘 `holoaeon/reports/daily_gate_20261209.json` + 独立指纹账 + 交付清单。
5. 玉安 `engineering_process` / `vector_sea` 两域 append-only 留痕。
6. 工作日志 `.workbuddy/memory/2026-12-09.md` 追加一条（append-only）。

---

## 四、全局禁止项

- 不改 `VERSION=0.9.1` / `layers=8` / `PACK_ORDER=9` / L1–L8 / `A1=agents25/skills47/packs9` / 34 gates / 评分 12 维 / ring 谱系 / 已交付指纹。
- 不把 `simulated` 改成 `real`；不伪造临床证据；不主张意识觉醒。
- 不删测试、不删文件、不降版本来换全绿。
- 不回改已过账正文与账本历史；错误只追加补正条。
- 不 push / 不 fetch / 不建远端仓 / 不上传 Gitee、GitHub、HuggingFace。
- 不代 WorkBuddy 端或千问端签字。

---

## 五、五席督战映射

| 席 | 督战项 |
|---|---|
| P1 探微 | DG-02 / DG-05：落盘与口径溯源，待核实不许猜 |
| P2 筑基 | DG-01 / DG-03：计数校验与快照标注，工程硬闸 |
| P3 构弦 | DG-06：脚本真源与指纹链 |
| P4 持衡 | DG-04：准入语义与 simulated 红线 |
| P5 渊镜 | 终裁：禁止过度修复，禁止压数字换绿 |

---

## 六、诚实边界

- 本端未逐条复跑七闸；只对技能矩阵闸做了真实仓 × 模拟树双跑对照。其余六闸的可信度由豆包端回归负责。
- 截图读数仅作诊断输入；验收以诊断报告「一、现场证据」的现场读数为准。
- `1199 vs 1229` 本端只登记差异、不裁定对错；豆包端须回字段源头核实。
- WorkBuddy 端只出策划与投喂，不执行 `holoaeon` 仓代码改动、不代签。

---

## 七、封口

全绿可信，证据链要补。六项修复，六条红线。修完回执交 WorkBuddy 端复核，复核通过前不自动准入。

桃花庵出品 · 中科国度 · 潮起开门，潮落闭嘴
