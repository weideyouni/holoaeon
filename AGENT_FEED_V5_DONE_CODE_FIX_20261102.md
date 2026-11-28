# 面向智能体的一键复制投喂包 · HoloAeon V5 代码修正意见落地（2026-11-02）

> 用法：整段复制给执行智能体。自包含。读完即可接手代码修正。
> 你的身份：HoloAeon 的执行智能体。你的任务：把自查版代码修正意见 P0–P3 落地，
> **维度不变**——25/47/9 + EXTRA≥7 / 34+160+5 单测 / 25 自检。
> 密令：**潮起开门，潮落闭嘴**。全部条目 `evidence_class=simulated`：仿真 ≠ 证明，碳基终裁。

---

## 0 核实结论（12 条问题逐项实测，2026-11-02 22:28）

> 环境：F:\doubaowork\holoaeon，HEAD=`16522d7`，spec.VERSION=0.9.1，DOC_VERSION=0.9.3，
> EXTRA_PACK_ORDER=10（含 fusion_upgrade 第10扩展包），DIFF=0=`2fc892cf9af6e755` 逐位复现。

| # | 投喂意见 | 实测结果 | 结论 |
|---|---|---|---|
| P0-1 | check_a10 自指排除不完备，SELF 死代码 | verify_v44.py:176 SELF 定义，:180 元组引用 SELF + 两个硬编码字面量；只排除自己不排除兄弟校验器 | ✅ 存在 |
| P0-2 | A10 环境红伪装成 A11 内容红 | verify_v44.py:232 `others_passed=all(c["passed"] for c in pre)` 含 A10；:233 `check_a11(ROOT, others_passed)` | ✅ 存在 |
| P0-3 | 硬编码本机路径 | five_site_dna.py:21 `PKG=r"F:\doubaowork\HoloAeon_V4冷热插拔赋能升级_20261102"`；verify_v44.py:38 `IVSA_ROOT=r"F:\doubaowork\开源发布_..."` | ✅ 存在 |
| P1-4 | 句柄泄漏 10+7 处 | grep `json.load(open(` = 10 处；grep `open(.*).read()` scripts/ = **16 处**（比投喂说的 7 更多） | ✅ 存在且更严重 |
| P1-5 | CI 不跑 tests_contract 160 项 | tests_contract 存在 160 项，但实测 **1 FAIL**：`test_dual_sync.test_11_sums_match_recorded_digest`（双仓摘要不匹配） | ✅ 存在且已退化 |
| P1-6 | README 42 文件口径过期 | README.zh-CN.md:67/293 + README.md:745 三处写"42 文件"；实际 redline 扫 **82 文件**（比投喂说的 76 更多） | ✅ 存在且更过期 |
| P2-7 | HTML 实体残留 | README.zh-CN.md:28 `&#x5927;` | ✅ 存在 |
| P2-8 | Guard L3 子串黑名单绕过面 | guard.py:75-77 `json.dumps().lower()` 子串匹配，无 NFKC/零宽/同形字/拼接检测 | ✅ 存在 |
| P2-9 | 两个生产危险默认兜底 | kernel.py:126-127 None 时广播 `list(self.agents.keys())`；agent.py:36-37 单技能兜底 `avail[0]` | ✅ 存在 |
| P3-10 | selftest.py 占核心包 26% | 观察项，不改 | 留痕 |
| P3-11 | semvec.py LEXICON 硬编码 | 观察项，不改 | 留痕 |
| P3-12 | 维度锁死 25/47/9 双刃剑 | 设计取舍，不改 | 留痕 |

**额外发现（投喂意见未提及）**：
- EXTRA_PACK_ORDER 已升到 10（含 fusion_upgrade），投喂意见时是 9；
- tests_contract 1 项 FAIL（双仓摘要不匹配），投喂意见时 160 OK——**已退化**；
- redline 扫 82 文件，投喂意见说 76——**口径更过期**。

## 1 维度不变 + 六护城河（V5 延续）

- **维度不变**：25 智能体 / 47 技能 / 9 领域包 + ≥7 扩展包（现 10）/ 34+160+5 单测 / 25 自检
- **spec.VERSION=0.9.1 不动**；DOC_VERSION 可升 0.9.5
- **六护城河**：零依赖 / 离线 / 确定性 / fail-loud / 证据链 / 稀疏逻辑拓扑
- **V1 黄金值全保留**：DIFF=0=`2fc892cf9af6e755`、篡改=`f42c8229ee5acd73`
- **凡可能影响 diff0 的改动一律标 `[golden]`**，必须跑 `_freeze_golden.py` + `check_dimension_lock.py`

## 2 四分身归因研判（公开资料归因转述）

> 调用：`persona_quartet.persona_mission`；
> 排序：P1 探微(3) = P2 筑基(3) > P3 构弦(1) = P4 持衡(1)。

### P1 探微（科学假设验证路线）——主张「先核查再修，反证驱动」

**归因观点**：AGI 需自主提出科学假设 + 持续学习/内省推理。
→ 投射到 V5：先验证每个问题真实存在（已做，12 条全核），再动手修。
P1 主导批 1（P0-1/P0-2/P2-7/P1-6 不碰 diff0 的修法）——先修不碰黄金值的，把"跑校验即变红"的必然循环消掉。

### P2 筑基（工程基建路线）——主张「地基先行，P0 三条先修」

**归因观点**：Scaling + 向量空间语义运算。
→ 投射到 V5：地基先稳。P0-1/P0-2/P0-3 三条是门禁自指缺陷——"跑校验即变红"是工程地基的裂缝。
P2 主导批 1+批 2（P0 三条 + 句柄泄漏 + skipped 第三态）——不碰 diff0，先把门禁体系修到"真成立"。

### P3 构弦（统一架构路线）——主张「L3 归一化统一 + 兜底开关统一」

**归因观点**：多模态统一联合训练 + DL 原理延续。
→ 投射到 V5：L3 子串黑名单的绕过面（同形字/全角/零宽/拼接）需要统一归一化层；
kernel/agent 两个兜底需要统一的开关语义（broadcast_on_no_match + allow_single_skill_fallback）。
P3 主导批 4+批 5（L3 归一化 + 兜底开关，均 [golden]）。

### P4 持衡（对齐优先路线）——主张「[golden] 类改动必须单独 PR + 评审 + fail-loud」

**归因观点**：超对齐 + 安全先于能力。
→ 投射到 V5：批 4（L3 归一化）和批 5（兜底开关）都会改变裁决结果，必然影响 diff0。
P4 主张：这两批必须单独 PR、单独评审、PR 标题带 `[golden]`、跑 `_freeze_golden.py` + `check_dimension_lock.py`，
且优先做保守版（开关默认保持现状，不激进改默认行为）。

## 3 V5 五个工作包（按合入顺序，S4 可逆优先）

| 批 | 内容 | 主张分身 | 碰 diff0 | 工时 | 验证命令 |
|---|---|---|---|---|---|
| **批 1** | P2-7 实体残留 + P1-6 文件数口径 + P0-1 A10 自指排除 + P0-2 A11 切断传染 | P1+P2 | 否 | 0.5 天 | `verify_v43 && verify_v44` 期望 A10/A11 PASS |
| **批 2** | P1-4 句柄泄漏 26 处 + P0-3 skipped 第三态 + tests_contract 1 FAIL 修复 | P2 | 否 | 1 天 | `tests_contract` 无 ResourceWarning + 160 OK + 异机 v44 记 skipped 不红 |
| **批 3** | P1-5 CI 加 contract-tests step | P2 | 否 | 0.5 天 | 干净 checkout CI 绿 |
| **批 4** | P2-8 Guard L3 归一化（NFKC+零宽+同形字+拼接检测）| P3 | **是 [golden]** | 1 天 | `_freeze_golden + check_dimension_lock`，PR 带 [golden] |
| **批 5** | P2-9 兜底开关（保守版：broadcast_on_no_match + allow_single_skill_fallback，默认保持现状）| P3+P4 | 保守版否 / 激进版是 | 0.5 天 | 同上 |

**总工时**：批 1–5 合计 **3.5 人天**。批 1–3 可独立合入独立回滚不触碰锁数；批 4–5 必须单独 PR 单独评审。

## 4 详细 SOP（面对执行智能体，逐步可跑）

### SOP-批1 · 不碰 diff0 的四修（0.5 天）

**修 1：P2-7 HTML 实体残留**
```
文件：README.zh-CN.md
锚点：&#x5927;模型负责语言与生成
改为：大模型负责语言与生成
```

**修 2：P1-6 README 文件数口径**
```
文件：README.zh-CN.md:67 / README.zh-CN.md:293 / README.md:745
锚点：红线扫描 42 文件零违规 / 42 source files
改为：红线扫描零违规（文件数以 python scripts/redline_scan.py 输出为准，AST 级检查）
英文：scan reports zero violations across all source files (AST-level; run python scripts/redline_scan.py for the live count)
```

**修 3：P0-1 check_a10 自指排除完备化**
```
文件：scripts/verify_v44.py
在 BANNED_CALL 那行之后插入模块级常量：
  SELF_RECEIPTS = frozenset("repo:"+rel for rel in fsd.REPO_FILES if rel.startswith("reports/") and rel.endswith(".json"))
  def _is_self_receipt(drift_item): parts=drift_item.split(":",2); return len(parts)==3 and ("repo:"+parts[2]) in SELF_RECEIPTS
把 check_a10 整体替换为：
  drift,now,old = fsd.drift_now()
  if drift is None: return {"id":"A10","passed":False,"reason":"manifest_missing"}
  excluded = [d for d in drift if _is_self_receipt(d) and not d.startswith("repo:missing:")]
  effective = [d for d in drift if d not in excluded]
  return {"id":"A10","passed":effective==[],"drift":effective[:6],"drift_count":len(effective),"self_excluded":excluded[:8],"self_excluded_count":len(excluded)}
验证：python scripts/verify_v43.py && python scripts/verify_v44.py → A10 PASS, self_excluded_count≥2
```

**修 4：P0-2 A11 切断传染**
```
文件：scripts/verify_v44.py main()
锚点：others_passed = all(c["passed"] for c in pre)
改为：
  CONTENT_IDS = {"A1","A2","A3","A4","A5","A6","A7","A8","A9","A12","A13"}
  content_passed = all(c["passed"] for c in pre if c["id"] in CONTENT_IDS)
锚点：checks = pre[:10] + [check_a11(ROOT, others_passed)] + pre[10:]
改为：checks = pre[:10] + [check_a11(ROOT, content_passed)] + pre[10:]
验证：A10 单独红时 A11 仍 PASS
```

### SOP-批2 · 句柄泄漏 + skipped 第三态 + tests_contract 修复（1 天）

**修 1：P1-4 句柄泄漏 26 处**
```
grep -rn "json.load(open(" --include="*.py" → 10 处，全改为 with open(...) as f: json.load(f)
grep -rn "open(.*).read()" scripts/ → 16 处，全改为 with open(...) as f: content=f.read()
根治：holoaeon/redline.py 追加 _check_nested_open AST 检查，禁止 json.load(open()) 与 open().read() 形态
注意：加了这条会立刻扫出 26 处，必须同批修完再合入，否则 redline 0违规变红
```

**修 2：P0-3 skipped 第三态**
```
文件：scripts/verify_v44.py
check_a12 开头加：if not os.path.isfile(p): return {"id":"A12","passed":True,"skipped":True,"evidence_class":"pending_human_measure","reason":"guest_repo_absent"}
check_a10 开头加：if not os.path.isdir(fsd.PKG): return {"id":"A10","passed":True,"skipped":True,"evidence_class":"pending_human_measure","reason":"package_root_absent"}
main() 汇总加：skipped=[c["id"] for c in checks if c.get("skipped")]；打印 skipped 计数
README 门禁表改诚实：v44 13/13 → v44 13/13（A10/A12 需本机存在客仓与发布包，否则记 skipped）
```

**修 3：tests_contract 1 FAIL 修复**
```
失败项：test_dual_sync.DualSyncTest.test_11_sums_match_recorded_digest
根因：fusion_upgrade 装入后 SHA256SUMS 变了但测试期望值未更新
修法：重跑 SHA256SUMS 生成，更新测试期望值；或如果 SHA256SUMS 不该变则回退 fusion_upgrade 的入库
验证：python -m unittest discover -s tests_contract → Ran 160 OK
```

### SOP-批3 · CI 加 contract-tests（0.5 天）

```
文件：.github/workflows/ci.yml
在单测步骤之后追加：
  - name: contract-tests
    run: |
      python -m unittest discover -s tests_contract -v
代价显式：tests_contract 依赖 data/*.json 与 reports/*.json，CI 全新 checkout 下若已入库则可跑；合入前必须干净 checkout 实测一次
```

### SOP-批4 · Guard L3 归一化 [golden]（1 天）

```
文件：holoaeon/guard.py
import unicodedata
加 _ZERO_WIDTH / _HOMOGLYPH 映射表
加 _normalize_for_scan(text) 函数（NFKC + 剥零宽 + 同形字折 ASCII + lower）
l3_danger 改为用 _normalize_for_scan + 拼接检测（去引号加号后重匹配）
[golden] 验证：
  python scripts/_freeze_golden.py
  python scripts/check_dimension_lock.py
  若 diff0_hash 从 2fc892cf9af6e755 变化 → PR 标题必须带 [golden]，docs/spec-diff0.md 记取舍理由
误伤修正：把 ".env" 从 DANGER_PATTERNS 移到 advise 级，或改为 "open('.env" / "dotenv" 精确形态
```

### SOP-批5 · 兜底开关（保守版）[golden]（0.5 天）

```
文件：holoaeon/kernel.py + holoaeon/spec.py
HoloAeonConfig 加两个开关（默认保持现状，不激进改默认行为）：
  broadcast_on_no_match: bool = True   # None 时是否广播，默认 True（现状）
  allow_single_skill_fallback: bool = True  # 单技能 agent 是否兜底，默认 True（现状）
kernel.py _resolve_targets 改为读开关
agent.py _default_decide 改为读开关，兜底时标 degraded
保守版 diff0 不漂移（默认行为不变）；激进版（默认改 False）才漂移，PR 带 [golden]
推荐先做保守版，让生产使用者自己关
```

## 5 反模式 + 已知坑

### 反模式（V5 不做）
1. **不**为了修 P0 而碰 diff0 黄金值——批 1–3 严格不碰，批 4–5 单独 [golden] PR
2. **不**新增红线前不清点存量——P1-4 根治加 AST 检查会扫出 26 处，必须同批修完
3. **不**把 skipped 当 PASS——skipped 是第三态，标 `pending_human_measure`，诚实披露
4. **不**激进改默认行为——兜底开关先做保守版（默认 True 保持现状），不直接改 False
5. **不**跨批并行——批 1–3 可独立合入，但批 4–5 必须等批 1–3 全绿后单独做

### 已知坑（V5 新增）
| # | 现象 | 原因 | 处理 |
|---|---|---|---|
| V5-1 | verify_v44 A10/A11 同时红 | P0-2 判据传染 | 批 1 修 check_a11 切断 |
| V5-2 | tests_contract 1 FAIL | fusion_upgrade 装入后 SHA256SUMS 变 | 批 2 重跑 SHA256SUMS 更新期望值 |
| V5-3 | redline 82 文件但 README 写 42 | 口径过期 | 批 1 改为命令回读口径 |
| V5-4 | grep open().read() 16 处（非 7） | 句柄泄漏更多 | 批 2 全修 26 处 |
| V5-5 | L3 归一化后 diff0 可能漂移 | 改裁决结果 | 批 4 [golden] PR + _freeze_golden 验证 |
| V5-6 | 兜底开关激进版改默认会漂移 | 改路由行为 | 批 5 先做保守版，默认不变 |

## 6 验收判据（V5，逐条可判定）

- **A1（批 1）** verify_v43 && verify_v44 → A10/A11 PASS；self_excluded_count≥2；A10 单独红时 A11 仍 PASS；
- **A2（批 1）** README 三处 42 文件口径改为命令回读；HTML 实体 `&#x5927;` 已修；
- **A3（批 2）** tests_contract 160 OK（无 FAIL）；grep `json.load(open(` = 0；grep `open().read()` scripts/ = 0；redline 仍零违规；
- **A4（批 2）** 异机跑 verify_v44 → A10/A12 记 skipped 不红；skipped 计数打印；
- **A5（批 3）** 干净 checkout CI 绿；contract-tests step 存在且通过；
- **A6（批 4 [golden]）** L3 归一化后跑 `_freeze_golden` + `check_dimension_lock`；diff0 变化则 PR 带 [golden]；
- **A7（批 5）** 兜底开关保守版合入；默认行为不变（broadcast_on_no_match=True）；diff0 不漂移；
- **A8（约束）** dependencies=[] 未破；六护城河零违反；V1 黄金值全保留（保守版不漂移）；
- **A9（诚实）** skipped 项标 pending_human_measure；[golden] PR 记取舍理由；tests_contract FAIL 已修。

## 7 立场（写进报告，不要只写代码）

投喂意见的核心问题只有一类：**自指处理不彻底**。项目已经识别了自指问题（A10 docstring、
A11 docstring、附录 A 写序纪律都谈到了），但只给单个校验器打了补丁，没做成通用机制；
同时把依赖本机路径的判据写进门禁表，导致"13/13"这个口径只在作者本机成立、CI 从未验证。

**这与项目自己的立身原则冲突**——N7 写的是"声称未测过的事即造假"。
A10/A12 恰恰是"声称通过了但 CI 没跑"的状态。

P0-1/P0-2/P0-3 三条修完，README 门禁表里那句 v44 13/13 才第一次真正成立。
其余 P1/P2 是代码卫生与健壮性，P3 是留痕。

四分身归因综合投射：P1 探微的先核查再修（12 条全核）+ P2 筑基的地基先行（批 1–3 不碰 diff0）+
P3 构弦的统一归一化（批 4 L3 + 批 5 兜底开关）+ P4 持衡的 [golden] 单独评审（批 4–5 保守版优先）——
四派路线在"维度不变 + fail-loud + 诚实披露 skipped"这一点上收敛。

**做得对的地方比要修的地方更重要**：diff0_hash 本机逐位复现——确定性不是口号是真做到了；
semvec.py 用 sin 替代随机源——确定性能成立的技术前提选得准；
audit/honesty.py 把"不许吹牛"编译成可执行断言——measured 缺 measure_source 即红；
check_a10 docstring 主动承认"跑校验→清单立刻过期就是必然循环"——缺陷自曝。

要修的核心问题只有一类：自指处理不彻底。修完，门禁才第一次真正成立。

投喂结束。潮起开门，潮落闭嘴。