# AGENT_FEED · V84 · 恒真判据常驻金哨（tautology_scan + 白名单 + v3_gate 第 34 面）· V1.0

> 四人组策划 · 交执行端（豆包）执行。单批单主题：把「同型恒真清零」从一次性普查变成长驻防倒退闸。
> 封口密语：潮起开门，潮落闭嘴。

---

## §0 批次头部与基线顺延

| 项 | 基线（V83 收口实测） | 本批动作 |
|---|---|---|
| HEAD | `7453b3a`（三笔：4374ee0 主体 +811/−368 / 08b9e0c 对账 / 7453b3a 收口） | 顺延至本批收口头 |
| DOC_VERSION | `0.9.77` | → `0.9.78`，四处同批 |
| claims_gate | 11 面 PASS / mismatch 0 / digest `35630b56d3c79e7c` | **不动** |
| v3_gate | **33 面** / 33/33 | 长第 **34 面 A14**（恒真金哨） |
| SHA256SUMS | 338 条 / 0 不匹配 | 改元文件后批次重建 |
| ci.yml | 12 步 / `sha16=a5fe41fd60f9c7cc`（第 5 批字节不变） | **第 6 批继续一字不动**——A14 复用已入 ci.yml 的 v3 gate 步骤（加面不改步骤表，A13 契约不受影响） |
| 主套 | 本机 `2128 / skipped 3` / 云端 `2123 / 33` | 本批加测试后双端必漂，联动见 §7 |
| 仓根 | 无待执行投喂包（全部 `_DONE`/`_OBSOLETE`） | 本包即新批 |

**开工前置**：HEAD = `7453b3a` / DOC `0.9.77` / claims 11 面 PASS；漂了先对账。

---

## §1 四人组裁决

### 为什么是这个方向（决策依据链）

1. **碳基点单**（2026-11-14 13:18）：「策划新的升级方向生成投喂包」——工程链从「等碳基」恢复成批。
2. **执行端亲口点名**（V83 核验回执 §五）：「若要把这台 A 口径扫描器做成仓内常驻金丝雀，那是新批次，需要投喂包点名」——并给出了反向风险警告：8 处正当用途若被误判为病并治掉，会把锁自检和配置分派拆坏。
3. **防倒退缺口是真实的**：V82/V83 治了两处恒真，但防倒退目前只锁那两个函数（各自 C1/C5 的 AST 局部锁）；全仓级「判据冒充输入约束」无长驻闸。新增 pack / 新判据时，恒真可以无阻力再进来。
4. **判据定义已由两方独立复核收敛**（V83 核验回合）：
   - A 口径（真病）：**「这条比较的结果能否因被测输入而改变」**——不能变且冒充判据 = 病；
   - B 口径（字面）：常量参与比较，共 8 处全为正当用途；
   - 两个口径的数字都要如实：A=0（清零成立），B=8（「常量比常量全仓为 0」不成立）。

### 处置设计四柱

- **P1 探微**：恒真的病根是「判据的左边不是输入的函数」。闸的定义必须是 A 口径（活性判据），不能是 B 口径（字面判据）——B 口径闸会把 8 处正当用途全标红。
- **P2 筑基**：载体 = **v3_gate 第 34 面 A14**。理由三连：v3 gate 已在 ci.yml 第 10 步（加面不改步骤表）；A13 契约管的是步骤表不是面数；零 ci.yml 变更延续到第 6 批。新源码 `holoaeon/tautology_scan.py`（read-only by construction，纯 AST 零执行）+ 白名单数据件 `data/tautology_allowlist.json`。
- **P3 构弦**：三条可失败判据（§5C）——`unregistered_tautology` / `allowlist_drift` / `scanner_selfcheck`（扫描器自身的判据也要被金丝雀，四人组 v1 与执行端 v1 都在扫描器上先错过一轮：链式比较拆错边 25 处误报、常量环境收太宽 16 处误报——**扫描器的水平≠被扫对象的水平**，这条教训本身要进闸）。
- **P4 持衡**：白名单不是放行名单而是**登记账**：每条须带活性来源证据字段（如 `test_v67::test_priority_switch_is_effective` 的 monkeypatch 实证）；删条目而代码仍在 → 红（防静默缩名单）；改一字节不重算 digest → 红。

### 扫描器口径（吸收双方 v1 教训后的收紧版）

- **检测形态**（静态可判定）：数值/字符串常量等值与序比较（`==` `!=` `>=` `<=` `>` `<`）+ `in` 常量集合成员测试；比较双方均可静态求值（模块级常量、函数内局部常量 dict / 单次赋值局部数值或字符串常量、字面量）；
- **常量环境收紧**（执行端 v1 教训）：函数**参数**、`for`/`with`/`except` 目标、**多次赋值**的变量一律不算常量；
- **链式比较成对展开**（四人组 v1 教训）：`a ≤ x ≤ b` 按 `(a,≤,x)` 与 `(x,≤,b)` 成对判，不拆错边；
- **诚实边界**（如实写进模块 docstring 与回执）：常量经函数返回值传递、跨模块导入、`getattr`/`dict.get`、字符串拼装等隐晦形态**不在本批**（无证据表明存在；静态可判定边界到此为止，不冒充全覆盖）。

---

## §2 交付物清单

| # | 交付物 | 形态 |
|---|---|---|
| 1 | `holoaeon/tautology_scan.py` | 新源码：A 口径扫描器（纯 AST 零执行、零新依赖、py3.8 兼容） |
| 2 | `data/tautology_allowlist.json` | 白名单登记簿：8 处正当用途逐条（见 §5B schema） |
| 3 | `scripts/v3_gate.py` | 追加第 34 面 A14（不改前 33 面） |
| 4 | `tests/test_v84_tautology_golden_watch.py` | 新测试（约 45–55 例 / 9–10 组 / 金丝雀 8 只） |
| 5 | `holoaeon/spec.py` + 3 处耦合测试 | DOC `0.9.77 → 0.9.78` |
| 6 | `data/env_delta_registry.json` | 联动：D08 parity 双端新值 + self_digest 重算 |
| 7 | `README.zh-CN.md` / `README.md` | v3 `33/33 → 34/34` + 双口径主套新数 + 批次行前插 V84 |
| 8 | `reports/v84_receipt.json` + `reports/feed_index.json` | 回执 + 登记 |
| 9 | `SHA256SUMS` | 批次重建 |

---

## §3 冻结维度与红线对账（开工前先跑，收工后复跑）

- 25/47/9 维度锁 0 violation；`diff0_hash` / `tamper` 不变；`dependencies = []`；
- `ci.yml` 字节级不变（第 6 批；收工 `sha16 = a5fe41fd60f9c7cc`）；
- claims_gate 11 面不动；v3 前 33 面判据与语义不动；
- 红线扫描 0 违规（纯 AST 无执行，无网络无 eval）。

---

## §4 六步执行序（不跳步）

1. **证红**：闸在、白名单空时跑 `python scripts/v3_gate.py`——A14 必须红出 B 口径 8 处（未登记即红），证据 JSON 存 `F:\doubaowork\holoaeon_lathe\`；
2. **登记**：写 `data/tautology_allowlist.json`（8 条，逐条附活性来源）；
3. **转绿**：v3_gate 34/34（A14 PASS）；
4. **全链**：主套（2128 + 本批新增数）/ 契约 / selftest / redline / 维度锁 / preflight 12/12 / claims 11 面 / check_sums（重建后）；
5. **推送**：**先 Gitee 后 GitHub**；SSH over 443；
6. **云端对账**：三版本 success 后拉 py3.12 日志回读 ran/skipped → D08 重登记 → README 双口径 → 收口。

---

## §5 规格块

### A · `tautology_scan.py` 接口

```
TAUTOLOGY_SEAL = "潮起开门，潮落闭嘴"

def scan(root=None) -> dict:
    """A 口径恒真扫描：遍历 holoaeon/ 全部 .py，
    返回 {hits: [{file, line, kind, expr, left, right, op}],
          allowlisted: [...], unregistered: [...], ok, ...}"""
```

- 只扫 `holoaeon/` 包（scripts/tests 的常量断言是锁定用途非判据用途，明确不入扫描范围——写进 docstring）；
- hit 类别：`tautology_eq`（常量==常量且用于布尔语境）/ `dead_always_true` / `dead_always_false` / `membership_in_const`；
- 白名单匹配：`file` 精确 + `line` ±5 容差（防插行误伤，V81 行锚先例）+ `expr` 归一化子串锚（`#~text` 思路）；
- `ok = not unregistered and allowlist_drift == []`。

### B · `data/tautology_allowlist.json`（schema，8 条实测在位）

```json
{
  "schema": "TAUTOLOGY-ALLOWLIST-v1",
  "as_of": "2026-11-14",
  "entries": [
    {"id": "T01", "file": "holoaeon/packs/omnicore_pack.py", "line": 214,
     "category": "invariant_selfcheck",
     "expr": "LOCK_SIDE * LOCK_SIDE == LOCK_DESIGN",
     "liveness": "改任一 LOCK_* 常量即变 False 并报警——恒真正是用途",
     "family": ["slots", "coord", "design_grid"]},
    {"id": "T02/T03", "file": "holoaeon/packs/subdistill_pack.py", "line": 468,
     "category": "invariant_selfcheck", "expr": "rows_ok / nodes_ok", ...},
    {"id": "T04/T05", "file": "holoaeon/packs/topology_resonance_pack.py", "line": 692,
     "category": "config_dispatch", "expr": "REORGANIZATION_PRIORITY == \"stagnation_first\"/\"disorder_first\"",
     "liveness": "test_v67::test_priority_switch_is_effective monkeypatch 实证裁决翻转（tests/test_v67_contract_and_arbitration.py:199）"},
    {"id": "T06-T08", "file": "holoaeon/cinema_gate.py", "line": 365,
     "category": "presence_check", "expr": "\"images\" in ASSET_POINTERS 等 3 处", ...}
  ],
  "self_digest": "<canonical digest>"
}
```

**类别枚举固定三值**：`invariant_selfcheck` / `config_dispatch` / `presence_check`；每条必带 `liveness`（活性来源，非口头背书）；条目数与扫描器实测 B 口径命中数对账（8 处，family 归并口径执行端定并写进回执）。

### C · 三条可失败判据（A14 面）

1. **`unregistered_tautology`**：A 口径命中未匹配白名单 → 红（报 file:line 与表达式）；
2. **`allowlist_drift`**：白名单条目被删而对应代码位仍在扫描命中集里 → 红（防静默缩名单）；改任何字段不重算 self_digest → 红；条目缺 `liveness` 字段 → 红；
3. **`scanner_selfcheck`**：扫描器自检金丝雀组（§5D C4–C7）——链式比较 0 误报、参数/for 目标/多次赋值零误判、自我测试样本全过；不过即红。

### D · 八只金丝雀（全部要红，防倒退与防误伤双向）

- C1 造一处新恒真（临时 pack：`CONST_A >= CONST_A` 判据）不登记 → `unregistered_tautology` 红；
- C2 删白名单任一条（代码在）→ `allowlist_drift` 红；
- C3 改白名单一字节不重算 digest → 红；
- C4 **链式比较金丝雀**（扫描器自我判定）：`0 <= x <= 1` 型样本零误报——四人组 v1 在此报过 25 处假阳性，闸必须带此自检；
- C5 **常量环境收紧金丝雀**：函数参数默认值参与比较、`for` 目标、二次赋值变量——三类零误判（执行端 v1 在此报过 16 处假阳性）；
- C6 白名单条目缺 `liveness` 字段 → 红；
- C7 `line` 锚超 ±5 容差（插行 6 行以上）→ 红（防误伤/防漏配双重）；
- C8 **B 口径零误伤金丝雀**：8 处正当用途在白名单登记后必须静默通过——若标红即误伤（执行端警告的「把锁自检和配置分派拆坏」就是这条要拦的）。

### E · v3_gate 第 34 面（追加）

```
check("A14.1", "恒真判据常驻金哨（A 口径 + 白名单 + 扫描器自检）",
      bool(rep.get("ok")), {"unregistered": ..., "allowlist_drift": ..., "hits_total": ...})
```

- 前 33 面不动；v3 报告 `total` 33→34；README 门禁行 `v3_gate 33/33 → 34/34`；
- 既有断言 v3 面数的测试（执行端开工时先 grep `33` 相关断言）同批同步为 34 或改 `>=` 下界（沿用 V80 面数 `≥` 下界先例，判据强度不降）。

### F · 明确不改的东西（写进回执 `untouched`）

- `ci.yml` 字节不变（A14 走 v3 gate 已入步骤）；
- claims_gate 11 面；v3 前 33 面；`ci_preflight` 12 面；
- 8 处正当用途的源码本身（登记 ≠ 治理；白名单只登记不修改）；
- B4 / 18 仓 / 路径 C / D0 措辞 / 两包 p23 口径（并存=登记事实，统一归碳基）。

---

## §6 回执模板（`reports/v84_receipt.json`）

```json
{
  "batch": "V84",
  "name": "恒真判据常驻金哨（tautology_scan A 口径 + 白名单登记簿 + v3_gate 第 34 面 A14）",
  "status": "<LOCAL_READY → PUSHED_CI_GREEN>",
  "date": "2026-11-14",
  "head": "<收口头>",
  "doc_version": "0.9.78",
  "baseline_note": "开工基线 7453b3a / 0.9.77 / 11 面 / 338 条 / v3 33 面 / ci.yml 字节不变第 6 批",
  "quartet_rulings": {
    "direction": "碳基点单策划新升级方向 + 执行端 V83 回执点名『扫描器常驻需投喂包』",
    "caliber_split": "A 口径（判据冒充输入约束）= 闸的判据；B 口径（常量参与比较 8 处正当用途）= 白名单登记——『清零』只对 A 口径成立，两个数字都如实"
  },
  "patches": ["<逐文件>"],
  "verification": {
    "unittest_main": "<本机新数>", "unittest_cloud": "<py3.12 回读>",
    "claims_gate": "11/11 PASS", "v3_gate": "34/34 PASS",
    "tautology": {"b_caliber_hits": 8, "allowlisted": 8, "unregistered": 0, "a_caliber": 0},
    "env_delta_parity_updated": "D08 双端新值 + self_digest 重算",
    "ci_yml_sha16_after": "a5fe41fd60f9c7cc"
  },
  "falsifiable": {"red_before_allowlist": "<A14 红 8 处，证据 JSON>", "canaries": "8/8", "green_after": "34/34"},
  "honest_boundaries": [
    "隐晦形态（函数返回值传递/跨模块导入/getattr/dict.get/字符串拼装）不在本批——静态可判定边界，无证据表明存在，不冒充全覆盖",
    "白名单是登记账不是放行名单：删条目代码仍在→红，缺活性来源→红",
    "扫描器自检金丝雀（链式比较/常量环境）防的是扫描器自身的病——双方 v1 各错过一轮，闸要记得",
    "scripts/tests 不入扫描范围（测试常量断言=锁定用途）——范围写死在 docstring"
  ],
  "next_batch": "<碳基/四人组另定>",
  "seal": "潮起开门，潮落闭嘴"
}
```

---

## §7 与 V80 账本的强制联动（同 V82/V83，别漏）

本批加测试 → 双端计数必漂：①env_delta D08 parity 重登记；②README 双份双口径新数；③云端 py3.12 日志回读对账。三条做完才闭环。

---

## §8 不做什么（硬边界）

- 不「治」8 处正当用途（登记≠治理）；
- 不扫 scripts/tests（范围外）；
- 不做隐晦形态（函数返回/跨模块/getattr——那是另一批的工具化议题，当前无证据）；
- 不动 ci.yml / claims_gate / v3 前 33 面 / 两包 p23 口径；
- 不做 B4 / 18 仓 / 路径 C / D0；
- 不联网、不读 CI 日志进闸。

---

## §9 放行记录

| 项 | 值 |
|---|---|
| 投喂包 | 本文件（V1.0） |
| 策划 | 四人组 · 2026-11-14 |
| 依据 | 碳基点单（13:18「策划新的升级方向生成投喂包」）· 执行端 V83 回执 §五 点名 · 两方独立复核收敛的 A/B 口径判据定义（四人组双口径 AST 普查 + 执行端收紧版扫描 8 处定性）· 双方 v1 扫描器教训（25 处链式误报 / 16 处常量环境误报） |
| 实测锚 | 8 处正当用途全部在位（omnicore:214 / subdistill:468,469 / topology_resonance:692,699 / cinema_gate:365-367）；`test_v67:199` monkeypatch 实证；本机 2128/3 · 云端 2123/33 |
| DOC | 0.9.77 → 0.9.78 |
| 执行端 | 豆包（六步执行序） |

---

## §10 边界总声明

1. 本批把「清零」变「防倒退」：A 口径 0 命中是 2026-11-14 的快照，闸让它从此**可失败**——新恒真进来当天红；
2. B 口径 8 处是登记的正当用途账，不是技术债——「常量比常量全仓为 0」这个命题不成立且本批不打算让它成立；
3. 白名单活性来源是登记的人写证据，闸只判漂移与过期，不冒充已自动核verify（离线纪律同 V81/V80）；
4. 面数（v3 33→34）、步数（12）、条数（338→新值）全部以回读为准，本包数字是锚点。

> 封口密语：潮起开门，潮落闭嘴。
