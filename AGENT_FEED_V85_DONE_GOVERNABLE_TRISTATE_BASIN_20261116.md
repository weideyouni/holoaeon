# AGENT_FEED_V85 · 同型第三处治理批（千问第十轮 HA 侧采纳件）

**密级**：工程级投喂包｜交豆包执行端落地（基座链）
**前置**：基座 HEAD `134c653`（DOC 0.9.78）；四人组已实测核验千问 HA-1/2/3 缺陷属实（源码逐行核验）
**源材料**：`F:/doubaowork/HoloAeon_V84_LongAeon_V6.2功能解析_标准对标与同类项目评测_20261116.md` §6/§17/§18
**密令**：潮起开门，潮落闭嘴
**出品**：四人组 + 全域规划局

---

## §0 四人组裁决

1. **HA-1（P0，最高优先级）采纳**：`topology_resonance_pack.py` L848/L859 `governable` 二态布尔+浮点判符号无容差——四人组实测源码与千问引文逐行一致；V76 回执已自明"同构副本"、V82 治 quartet 处、V83 治 P2×P3 处，**governable 副本漏治属实**。修法=照抄 V82 已验证方案（~40 分钟）。
2. **HA-3 采纳**：CI 步骤名 33 vs 34 滞后——修法两件：步骤名回读式 + **ci.yml 纳入 claims_gate narrative 段（治本，闸的覆盖面首次伸进 CI 配置本身）**。
3. **HA-4 登记为碳基决断点（不进本批代码）**：MCP `PROTOCOL_VERSION` 默认值 legacy——四人组缺省推荐**选项 C**（注册簿 pin note 显式披露"legacy 默认属有意保留"零代码改动）；A/B 选项（改默认/改宣称）悬置待碳基。**本批只做 C 的披露补写**。
4. **HA-2 采纳**：`.gitignore` 加 `*.bak`+`*.bak_*` 两行；17+2 个 .bak 逐个移 `_holoaeon_devtools/backups/` + `MOVE_LEDGER.jsonl` 逐条登记（**移动非删除，A6**；逐个移不用通配符批量，避免误伤）。
5. **HA-5（P2 可选）采纳**：README 双份"上一批次"只留最近 3 批（V82/V83/V84），其余移 `docs/BATCH_LEDGER.md`（append-only）；README 该行改回读式指针；narrative 段加"批次台账深度 ≤3"判据。
6. **P1-7（可选，双仓协同第一例）采纳**：tautology_scan 增第五类形态 `zero_range_vs_literal`（二阶差分/残差类表达式与字面量 0 比较——命中登记待人工复核，**不自动判红**，A 口径需人读上下文）；LongAeon `activity_check` 运行期扰动思路反哺为基座 `scripts/activity_probe.py`——**两仓回执都登记 + base_coupling 回填面记录**。

## §1 交付物（六件）

1. `topology_resonance_pack.py` governable 三态化（`_curvature_tol(f0)=1e-9*max(1,|f0|)` + 三分支 + `governable_note` + `curvature_tol` 字段——与 quartet 侧文案对齐）；
2. `tests/test_v85_governable_tristate.py`（三组：未改源码时线性函数用例必红先证红 / 金丝雀改前恒真改后 None / AST 锁照抄 V82 C5 手法）；
3. `.github/workflows/ci.yml` 步骤名回读式 + claims_registry 增 ci.yml 步骤名窗口（narrative 段，面数 11→12 或判据条目，**判据=步骤名不得写死面数**）；
4. claims_registry MCP pin note 补 C 选项披露（"默认值 legacy 属有意保留，握手走 2024-11-05；2026-07-28 为声明支持非默认启用"）；
5. `.gitignore` bak 两行 + 19 个 .bak 逐个移 `F:/doubaowork/_holoaeon_devtools/backups/` + MOVE_LEDGER.jsonl；
6. （可选件）tautology_scan 第五类 + `scripts/activity_probe.py`（LA 反哺）+ README 瘦身三件。

## §2 执行序与门禁

序：HA-1 三态化+证红 → HA-3 CI 面名+claims 扩窗 → HA-4 C 披露 → HA-2 bak 卫生 →（可选）HA-5/P1-7 → DOC_VERSION 0.9.78→**0.9.79**（耦合位点列表明示）→ 主套全绿（新增金丝雀计入）→ 清单重算（tautology_scan 若改则自身哈希漂移按口径重算）→ 三解释器云端对账 → 双远端先 Gitee 后 GitHub → 回执+四本账。

**判据**：①线性价值函数（如 f=2x1+3x2）扰动后 `governable is None`（改前必红）；②tautology_scan selfcheck 8/8 不回退（第五类若加则 9/9+白名单同步）；③claims_gate 全 PASS（新窗口不误伤既有 6 活体窗口）；④v3_gate 34/34 不回退；⑤bak 移动后 porcelain 行数 118→~99 且每移一笔有台账行；⑥基座 dirty 前后一致（除本批提交件）。

## §3 边界

- HA-4 的 A/B 选项悬置碳基决断，缺省只做 C 披露（零代码改动）；
- LA-V7（LongAeon 工程地基批）另包——双链正交，不共序号不共提交；
- README 瘦身为可选件，若碳基不点单则 V85 只做五件；
- 四人组 HEURISTIC_ONLY，碳基终裁。

> 潮起开门，潮落闭嘴。
