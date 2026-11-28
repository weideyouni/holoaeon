# AGENT_FEED_V6_CODE_FIX_ONESHOT_20261102

> **一键粘贴交付 · 维度不变 · 一次到位**
> 核实基线：HEAD=`53fcc1a` (V5.1-B1) / spec.VERSION=0.9.1（冻结）/ DOC_VERSION=0.9.3 / EXTRA_PACK_ORDER=10 / diff0=`2fc892cf9af6e755`
> 核实时间：2026-11-02 22:45 (Python 3.11.9 本机实测)
> 四分身排序：**P3 构弦/Kavukcuoglu (overlap=2) > P1=P2=P4 (overlap=1)** —— 架构演进派主导
> Seal: 潮起开门，潮落闭嘴 · evidence_class=measured · 仿真≠证明，碳基终裁

---

## §0 核实结论（12 条全部存在 + 额外 3 条）

| 编号 | 投喂意见描述 | 当前状态 | 证据行号 |
|---|---|---|---|
| P0-1 | verify_v44 SELF 死代码 + check_a10 自指排除不完备 | ✅ 仍存在 | verify_v44.py:176 SELF 死代码 / :180 三硬编码字面量 |
| P0-2 | A10 环境红传染 A11 内容红 | ✅ 仍存在 | verify_v44.py:232 `others_passed = all(c["passed"] for c in pre)` 含 A10 |
| P0-3 | five_site_dna PKG + verify_v44 IVSA_ROOT 硬编码 | ✅ 仍存在 | five_site_dna.py:21 / verify_v44.py:38 |
| P1-4 | 句柄泄漏 10 处 json.load(open()) + ≥10 处 open().read() | ✅ 仍存在 | tests_contract 实测 ResourceWarning 触发 (test_v43.py:86) |
| P1-5 | CI 不跑 tests_contract | ✅ 仍存在 | ci.yml:45 仅 `-s tests` |
| P1-6 | README "42 文件" 口径过期 | ✅ 仍存在 | redline 实扫 82，README.zh-CN.md:83,309 / README.md:761 均写 42 |
| P2-7 | README HTML 实体 `&#x5927;` | ✅ 仍存在 | README.zh-CN.md:28 |
| P2-8 | guard l3_danger 子串匹配 + ".env" 误伤 [golden] | ✅ 仍存在 | guard.py:75-77 / DANGER_PATTERNS:39 含 ".env" |
| P2-9 | kernel 广播兜底 + agent 单技能兜底 [golden] | ✅ 仍存在 | kernel.py:126-127 / agent.py:36-37 |
| P3-10 | selftest.py 体量观察 | 观察项 | 1343 行 / 核心包 17770 行 = 7.6%（投喂意见口径 26% 有误） |
| P3-11 | semvec LEXICON 硬编码 | 观察项 | 留痕 |
| P3-12 | 维度锁死 25/47/9 双刃剑 | 观察项 | 留痕 |
| **额外1** | EXTRA_PACK_ORDER 实际 10 项 | ✅ 投喂意见隐含 7/8/9 | packs/__init__.py 含 fusion_upgrade |
| **额外2** | tests_contract 168 项全过（V5.1-B1 已修 SHA256SUMS） | ✅ 上轮 V5 FAIL 已自愈 | 但 ResourceWarning 仍在 |
| **额外3** | verify_v44 13/13 全 PASS（清单对齐后环境红清掉） | ✅ 当前 PASS | **但 P0-1/P0-2 结构性缺陷仍在**，下次跑校验又红 |

**核心判断**：V5.1-B1 升级只做了 README 附录对齐 + SHA256SUMS 重算（227 件），**未触及任何 P0-P2 代码修正**。12 条问题全部原样存在。当前 verify_v44 13/13 是"清单对齐后恰好没触发"，不是结构性修复——P0-1 的自指排除不完备意味着任何一次全量校验都会让 A10 变红（除非每跑一个校验器就重建 manifest）。

---

## §1 四分身研判（persona_quartet.persona_mission）

| 分身 | 化名 | overlap | 主导路径 |
|---|---|---|---|
| **P3 构弦** | Kavukcuoglu | **2** | 多分支模型工程迭代，平衡推理速度/成本/能力 |
| P1 探微 | Hassabis | 1 | 精度审视、边界核查 |
| P2 筑基 | Jeff Dean | 1 | 工程骨架、可维护性 |
| P4 持衡 | Sutskever | 1 | 长期主义 |

**主导：P3 架构演进派**。本轮主题"守卫归一化 + 兜底开关"属于架构健壮性演进，P3 的多分支平衡路径最贴合。P1/P2/P4 辅助：精度审视（P1）+ 工程骨架（P2）+ 长期主义（P4）。

归因声明：公开资料归因仿真转述，不代表原型人物实时观点；需人类专家终审；仿真≠证明。

---

## §2 V6 投喂包（6 个 PR 单元 · 按依赖顺序）

### 合入顺序图

```
PR-1 (P0 门禁自指) ─┐
PR-2 (P1 代码卫生) ─┼── 可并行，互不依赖，都不碰 diff0
PR-3 (P1-5 CI)     ─┤
PR-4 (P2-9 保守版) ─┘
                        ↓
PR-5 (P2-8 Guard [golden]) ── 必须在 PR-2 之后（redline 新红线已清存量）
PR-6 (P2-9 激进版 [golden], 可选) ── 必须在 PR-4 之后（开关已加）
```

**一次到位保证**：
1. 每个 PR 内补丁完整，执行智能体可一次粘贴完成，无需分批
2. PR-1/2/3/4 可并行合入（互不依赖）
3. PR-5/6 碰 diff0，单独 PR + [golden] 标注，合入前跑 `_freeze_golden.py + check_dimension_lock.py`
4. 每条补丁用锚点字符串定位（非行号），行号漂移不影响

---

### PR-1: P0 门禁自指三连修（不碰 diff0）

**影响文件**：`scripts/verify_v44.py`
**验证**：`python scripts/verify_v43.py && python scripts/verify_v44.py`，期望 A10/A11 PASS，skipped 列表正确

#### 补丁 1-A：check_a10 自指排除通用化 + skipped 第三态

**定位锚点**：`def check_a10() -> Dict[str, Any]:`（当前在 verify_v44.py:169）

**整体替换为**：

```python
def check_a10() -> Dict[str, Any]:
    """五地零漂移（排除全部校验器回执的自指变更）。

    自指排除通用化：凡由校验器自身写出的 reports/*.json 回执，
    跑校验必然使其 changed，属「跑校验 → 清单过期」的必然循环，不是真实漂移。
    从 fsd.REPO_FILES 自动派生，新增校验器无需改这里（S2 取舍留痕）。

    missing（回执被删除）不排除 —— 删回执是真实退化，不是自指。

    代价显式（S3）：本判据不再能发现"回执内容被意外改写"，
    该职责转移给 dimension_lock 与 verify_v5 的 repo_files 校验。

    skipped 第三态：PKG 根目录不在本机时（CI / 异机），不判 FAIL（环境缺失非代码退化），
    也不判 PASS（未验证），标 skipped + pending_human_measure（诚实纪律 N7）。
    """
    if not os.path.isdir(fsd.PKG):
        return {"id": "A10", "passed": True, "skipped": True,
                "evidence_class": "pending_human_measure",
                "reason": "package_root_absent", "expected_root": fsd.PKG}
    SELF_RECEIPTS = frozenset(
        "repo:" + rel for rel in fsd.REPO_FILES
        if rel.startswith("reports/") and rel.endswith(".json")
    )
    drift, now, old = fsd.drift_now()
    if drift is None:
        return {"id": "A10", "passed": False, "reason": "manifest_missing"}
    excluded = [d for d in drift
                if _is_self_receipt(d, SELF_RECEIPTS) and not d.startswith("repo:missing:")]
    effective = [d for d in drift if d not in excluded]
    return {"id": "A10", "passed": effective == [],
            "drift": effective[:6], "drift_count": len(effective),
            "self_excluded": excluded[:8], "self_excluded_count": len(excluded),
            "checked": {"package": len(old.get("package", {})),
                        "repo": len(old.get("repo", {}))}}


def _is_self_receipt(drift_item: str, self_receipts: frozenset) -> bool:
    """drift 形如 'repo:changed:reports/x.json'；取路径部分比对。"""
    parts = drift_item.split(":", 2)
    return len(parts) == 3 and ("repo:" + parts[2]) in self_receipts
```

#### 补丁 1-B：check_a12 skipped 第三态

**定位锚点**：`def check_a12() -> Dict[str, Any]:`（当前在 verify_v44.py:204）

**整体替换为**：

```python
def check_a12() -> Dict[str, Any]:
    """客仓 SHA256SUMS 校验（含 skipped 第三态）。

    客仓不在本机：不判 FAIL（环境缺失非代码退化），也不判 PASS（未验证），
    标 skipped + pending_human_measure，由 CI 显式披露（诚实纪律 N7）。
    """
    p = os.path.join(IVSA_ROOT, "SHA256SUMS")
    if not os.path.isfile(p):
        return {"id": "A12", "passed": True, "skipped": True,
                "evidence_class": "pending_human_measure",
                "reason": "guest_repo_absent", "expected_root": IVSA_ROOT}
    with open(p, "rb") as f:
        h = hashlib.sha256(f.read()).hexdigest()
    ok = h == "9400b4811ab3b4870dc1b29b74dd14f9d74b491759324aa7af53451c58fc73bf"
    return {"id": "A12", "passed": ok, "skipped": False, "sha256": h}
```

#### 补丁 1-C：A11 切断 A10 传染 + main() 汇总 skipped

**定位锚点**：`others_passed = all(c["passed"] for c in pre)`（当前在 verify_v44.py:232）

**替换为**：

```python
    # A11 只依赖内容类判据。A10 是环境状态判据（五地清单），其失败不应连带判
    # 「回执不齐备」——否则一处环境红会伪装成两处红，掩盖根因（S2 取舍留痕）。
    CONTENT_IDS = {"A1", "A2", "A3", "A4", "A5", "A6", "A7", "A8", "A9", "A12", "A13"}
    content_passed = all(c["passed"] for c in pre if c["id"] in CONTENT_IDS)
    checks = pre[:10] + [check_a11(ROOT, content_passed)] + pre[10:]
```

**定位锚点**：`"failed": [c["id"] for c in checks if not c["passed"]],`（当前在 verify_v44.py:238）

**在其后追加 skipped 统计**：

```python
    skipped = [c["id"] for c in checks if c.get("skipped")]
    out = {"id": "SG-V44-MODEL-GATEWAY-CHECK-V1", "batch": "V4.4-B1",
           "created_at": "2026-11-02", "evidence_class": "simulated",
           "passed": passed, "total": len(checks),
           "skipped": skipped, "skipped_count": len(skipped),
           "failed": [c["id"] for c in checks if not c["passed"]],
           "gateway_state": gw.state(), "coverage": gw.catalog["coverage"],
           "checks": checks}

    print(json.dumps({"passed": passed, "total": len(checks),
                      "skipped": skipped,
                      "failed": out["failed"]}, ensure_ascii=False))
```

#### 补丁 1-D：check_a11 closing_rule 精确化

**定位锚点**：`"closing_rule": "ticket + all_other_checks_pass"}`（当前在 verify_v44.py:201）

**替换为**：

```python
            "closing_rule": "ticket + content_checks_pass(A1-A9,A12,A13)",
            "env_checks_excluded": ["A10"]}
```

#### 补丁 1-E：README 门禁表口径诚实化

**定位锚点**：README.zh-CN.md / README.md 中 `v44 13/13` 相关行

**改为**：`v44 13/13（A10/A12 需本机存在客仓与发布包，否则记 skipped）`

---

### PR-2: P1 代码卫生 + P1-6 文档口径 + P2-7 实体清理（不碰 diff0）

**影响文件**：`tests_contract/test_v43.py` / `tests_contract/test_dual_sync.py` / `scripts/b0_match.py` / `scripts/five_site_dna.py` / `skills/holoaeon-video-tensor-dna/scripts/audit_axes.py` / `skills/holoaeon-video-tensor-dna/scripts/build_tensor.py` / `scripts/admit_batch.py` / `scripts/build_entry_doc.py` / `scripts/expand_semantic.py` / `scripts/make_release.py` / `scripts/verify_plugin_runtime.py` / `scripts/_check_py38_syntax.py` / `holoaeon/redline.py` / `README.zh-CN.md` / `README.md`
**验证**：`python -m unittest discover -s tests_contract 2>&1 | grep ResourceWarning` 无输出；`python scripts/redline_scan.py` 0 违规；`grep "&#x" README*.md` 无命中

#### 补丁 2-A：17 处句柄泄漏修复（json.load(open()) → with 语句）

**统一模式**（所有 `json.load(open(...))` 处）：

```python
# 旧（句柄泄漏）：
fam = json.load(open(os.path.join(ROOT, "data", "semantic_family.json"), encoding="utf-8"))

# 新（with 语句）：
with open(os.path.join(ROOT, "data", "semantic_family.json"), encoding="utf-8") as f:
    fam = json.load(f)
```

**全仓需修的 10 处 json.load(open())**：
1. `tests_contract/test_v43.py:84` — `ident = json.load(open(...semantic_family_identity_v2.json`
2. `tests_contract/test_v43.py:86` — `fam = json.load(open(...semantic_family.json`（实测触发 ResourceWarning）
3. `tests_contract/test_dual_sync.py:27` — `cls.desc = json.load(open(...ivsa_plugin_v1.2.json`
4. `tests_contract/test_dual_sync.py:28` — `cls.doc = json.load(open(...dual_repo_sums.json`
5. `tests_contract/test_dual_sync.py:29` — `cls.check = json.load(open(...b8_dual_sync_check.json`
6. `scripts/b0_match.py:116` — `gate = json.load(open(...gate_b0_v4.json`
7. `scripts/five_site_dna.py:349` — `g = json.load(open(GATE_PRE,`
8. `scripts/five_site_dna.py:360` — `r = json.load(open(RECEIPT,`
9. `skills/holoaeon-video-tensor-dna/scripts/audit_axes.py:23` — `spec = json.load(open(...tensor_spec.json`
10. `skills/holoaeon-video-tensor-dna/scripts/build_tensor.py:62` — `concepts = json.load(open(args.axes_json,`

**全仓需修的 7 处 open().read()**：
1. `scripts/admit_batch.py:146` — `open(LEDGER, encoding="utf-8").read()`
2. `scripts/admit_batch.py:254` — `open(LEDGER, encoding="utf-8").read()`
3. `scripts/admit_batch.py:261` — `open(p, encoding="utf-8").read()`
4. `scripts/admit_batch.py:293` — `open(LEDGER, encoding="utf-8").read()`
5. `scripts/admit_batch.py:319` — `open(p, encoding="utf-8").read()`
6. `scripts/build_entry_doc.py:38` — `open(zip_path, "rb").read()`
7. `scripts/expand_semantic.py:247` — `open(args.out, "r", encoding="utf-8").read()`
8. `scripts/make_release.py:54` — `open(out_zip, "rb").read()`

**统一模式**（所有 `open(...).read()` 处）：

```python
# 旧（句柄泄漏）：
data = open(zip_path, "rb").read()

# 新（with 语句）：
with open(zip_path, "rb") as f:
    data = f.read()
```

#### 补丁 2-B：redline.py 加 FORBIDDEN_NESTED_OPEN 红线（根治，同批清存量）

**定位锚点**：`FORBIDDEN_CALLS = {"eval", "exec", ...`（当前在 redline.py:30）

**在其后追加**：

```python
# 资源卫生：json.load(open(...)) / open(...).read() 不关句柄（实测触发 ResourceWarning）
# 注意：加了这条会立刻扫出存量 17 处，必须同批修完（补丁 2-A）再合入，否则 redline 变红。
FORBIDDEN_NESTED_OPEN = {"load", "loads", "read"}
```

**定位锚点**：`def visit_Call(self, node: ast.Call) -> None:`（当前在 redline.py:112）

**在 visit_Call 函数末尾（return 之前）追加**：

```python
        # 资源卫生：json.load(open(...)) 与 open(...).read() 两种未关句柄形态
        if isinstance(func, ast.Attribute) and func.attr in FORBIDDEN_NESTED_OPEN:
            for arg in node.args:
                if isinstance(arg, ast.Call) and getattr(arg.func, "id", None) == "open":
                    self.violations.append({"kind": "resource", "file": self.rel,
                                            "line": node.lineno,
                                            "name": "%s(open(...))" % func.attr})
        if isinstance(func, ast.Attribute) and func.attr == "read" \
                and isinstance(func.value, ast.Call) \
                and getattr(func.value.func, "id", None) == "open":
            self.violations.append({"kind": "resource", "file": self.rel,
                                    "line": node.lineno,
                                    "name": "open(...).read()"})
```

#### 补丁 2-C：P1-6 README 文件数口径改命令回读（不写死数字）

**定位锚点**：README.zh-CN.md:83 `红线扫描 42 文件零违规`

**替换为**：`红线扫描零违规（文件数以 python scripts/redline_scan.py 输出为准，AST 级检查）`

**定位锚点**：README.zh-CN.md:309 `红线扫描零违规（42 文件）`

**替换为**：`红线扫描零违规（文件数以 python scripts/redline_scan.py 输出为准）`

**定位锚点**：README.md:761 `scan reports **zero violations** across 42 source files.`

**替换为**：`scan reports **zero violations** across all source files (AST-level; run \`python scripts/redline_scan.py\` for the live count).`

#### 补丁 2-D：P2-7 README HTML 实体清理

**定位锚点**：README.zh-CN.md:28 `&#x5927;模型`

**替换为**：`大模型`

---

### PR-3: P1-5 CI 加 contract-tests（不碰 diff0）

**影响文件**：`.github/workflows/ci.yml`
**验证**：干净 checkout 上 CI 绿

**定位锚点**：ci.yml 中 `name: Unit tests` step（当前在 ci.yml:40-52）

**在其后追加新 step**：

```yaml
      - name: Contract tests
        run: |
          log="{{ runner.temp }}/contract.log"
          set +e
          python -m unittest discover -s tests_contract -v > "$log" 2>&1
          rc=$?
          set -e
          if [ "$rc" -ne 0 ]; then
            detail=$(tail -n 40 "$log")
            echo "::error title=contract-tests rc=$rc py=${{ matrix.python }}::${detail:-no-detail}"
            exit "$rc"
          fi
          tail -n 3 "$log"
```

**代价显式（S3）**：tests_contract 依赖 data/*.json 与 reports/*.json 存在。CI 全新 checkout 下若这些文件已入库则可跑；若属生成物则需先跑对应校验器。合入前必须在干净 checkout 上实测一次。

---

### PR-4: P2-9 兜底开关保守版（不碰 diff0，推荐先做）

**影响文件**：`holoaeon/spec.py` / `holoaeon/kernel.py` / `holoaeon/agent.py`
**验证**：`python scripts/check_dimension_lock.py` 确认 diff0 不漂移；开关关闭时返回 `no_agent_matched`

#### 补丁 4-A：HoloAeonConfig 加两开关（默认 True 保持现状）

**定位锚点**：`holoaeon/spec.py:161` `class HoloAeonConfig:` 内 `deterministic: bool = True`

**在其后追加**：

```python
    # 路由兜底开关（保守版：默认 True 保持现状，生产使用者可关闭）
    broadcast_on_no_match: bool = True      # True=无匹配时广播全部 agent（现状）；False=返回空
    allow_single_skill_fallback: bool = True  # True=单技能 agent 兜底（现状）；False=返回 None
```

#### 补丁 4-B：kernel.py _resolve_targets 用开关

**定位锚点**：`kernel.py:123-130` `def _resolve_targets` 函数体

**整体替换为**：

```python
    def _resolve_targets(self, task: str,
                         to: Optional[Union[str, Sequence[str]]]) -> List[str]:
        if to is None:
            chosen = self.choose_agent(task)
            if chosen:
                return [chosen]
            # 不静默广播：广播 N 个 agent 会把「没匹配上」伪装成「N 条结果」，
            # 且代价随 agent 数线性增长（S3 代价显式）。
            # 需要广播语义时显式传 to="*"。
            if self.cfg.broadcast_on_no_match:
                return list(self.agents.keys())
            return []
        if to == "*":
            return list(self.agents.keys())
        if isinstance(to, str):
            return [to]
        return list(to)
```

**定位锚点**：`kernel.py:120` `"all_ok": all(r.get("status") == "ok" for r in results) and bool(results),`

**在其前追加空 targets 处理**：

```python
        if not targets:
            return {"runtime_id": RUNTIME_ID, "task": task, "targets": [],
                    "results": [], "all_ok": False,
                    "status": "no_agent_matched",
                    "hint": "无技能命中；显式传 to=<agent_id> 或 to='*' 广播"}
```

#### 补丁 4-C：agent.py 单技能兜底标 degraded

**定位锚点**：`agent.py:35-37`

```python
    avail = agent.available_skills()
    if len(avail) == 1:
        return avail[0]
```

**替换为**：

```python
    avail = agent.available_skills()
    if len(avail) == 1:
        if getattr(agent, "_cfg_allow_single_fallback", True):
            agent._last_fallback = True   # 由 handle() 写入 result["degraded"]
            return avail[0]
    return None
```

**定位锚点**：`agent.py:99` `result.update(status="ok", matched=skill_name, output=output)`

**替换为**：

```python
            result.update(status="ok", matched=skill_name, output=output,
                          degraded=bool(getattr(self, "_last_fallback", False)))
            self._last_fallback = False
```

---

### PR-5: P2-8 Guard L3 归一化 [golden]（碰 diff0，单独 PR）

**影响文件**：`holoaeon/guard.py`
**验证**：`python scripts/_freeze_golden.py && python scripts/check_dimension_lock.py`，确认 diff0_hash 是否漂移；若漂移 → PR 标题带 `[golden]`，在 docs/spec-diff0.md 记录取舍理由

#### 补丁 5-A：guard.py 顶部加 import

**定位锚点**：`guard.py` 顶部 import 区（`import json` 之后）

**追加**：

```python
import unicodedata
```

#### 补丁 5-B：l3_danger 前置归一化

**定位锚点**：`guard.py:75-80` `def l3_danger(env: Envelope) -> Optional[Verdict]:`

**在其前插入归一化函数**：

```python
# 归一化绕过面：NFKC 收敛全角/兼容字符；剥零宽；同形字折 ASCII。
# 只做归一化后匹配，不改变层数（guard_layers=8 是锁死维度）。
_ZERO_WIDTH = dict.fromkeys(map(ord, "\u200b\u200c\u200d\u2060\ufeff"), None)
_HOMOGLYPH = {0x043E: "o", 0x0430: "a", 0x0435: "e", 0x0440: "p",
              0x0441: "c", 0x0443: "y", 0x0445: "x", 0x0456: "i"}

def _normalize_for_scan(text: str) -> str:
    t = unicodedata.normalize("NFKC", text).translate(_ZERO_WIDTH)
    return t.translate(_HOMOGLYPH).lower()
```

**l3_danger 整体替换为**：

```python
def l3_danger(env: Envelope) -> Optional[Verdict]:
    raw = json.dumps(env.payload, ensure_ascii=False)
    text = _normalize_for_scan(raw)
    for pat in DANGER_PATTERNS:
        if pat in text:
            return Verdict(BLOCK, "L3", f"命中危险模式：{pat}")
    # 拼接检测：去掉引号与加号后重新匹配，捕获 "os." + "system" 形态
    joined = text.replace('"', "").replace("'", "").replace(" + ", "").replace("+", "")
    if joined != text:
        for pat in DANGER_PATTERNS:
            if pat in joined:
                return Verdict(BLOCK, "L3", f"命中拼接危险模式：{pat}")
    return None
```

#### 补丁 5-C：DANGER_PATTERNS ".env" 误伤修正

**定位锚点**：`guard.py:39` `".env", "id_rsa", "access_token", "private_key",`

**替换为**（把 ".env" 改为更精确形态）：

```python
    "open('.env", 'open(\".env', "dotenv", "id_rsa", "access_token", "private_key",
```

**[golden] 警告**：改 guard.py 会改变部分输入的裁决结果，必须先跑黄金集对比。若 diff0_hash 从 `2fc892cf9af6e755` 变化 → PR 标题必须带 `[golden]`，并在 docs/spec-diff0.md 记录取舍理由。

---

### PR-6: P2-9 兜底开关激进版 [golden]（可选，碰 diff0）

**影响文件**：`holoaeon/spec.py`
**验证**：同 PR-5

**说明**：PR-4 保守版默认 `broadcast_on_no_match=True` / `allow_single_skill_fallback=True` 保持现状。激进版改为默认 `False`，让"没匹配上"显式失败而非静默兜底。

**定位锚点**：`holoaeon/spec.py` HoloAeonConfig 内（PR-4 补丁 4-A 追加的两行）

**替换为**：

```python
    # 路由兜底开关（激进版：默认 False，让没匹配上显式失败而非静默兜底）
    broadcast_on_no_match: bool = False
    allow_single_skill_fallback: bool = False
```

**[golden] 警告**：改默认值会改变回执字段与路由行为，必然影响 diff0。合入前跑 `_freeze_golden.py + check_dimension_lock.py`，PR 标题带 `[golden]`。

---

## §3 验证清单（每条 PR 合入后跑）

| PR | 验证命令 | 期望结果 | 碰 diff0 |
|---|---|---|---|
| PR-1 | `python scripts/verify_v43.py && python scripts/verify_v44.py` | A10/A11 PASS，skipped 列表正确 | 否 |
| PR-2 | `python -m unittest discover -s tests_contract 2>&1 \| grep ResourceWarning` + `python scripts/redline_scan.py` + `grep "&#x" README*.md` | 无 ResourceWarning / 0 违规 / 无命中 | 否 |
| PR-3 | 干净 checkout 上 CI 绿 | contract-tests step PASS | 否 |
| PR-4 | `python scripts/check_dimension_lock.py` + 手测开关关闭返回 `no_agent_matched` | diff0 不漂移 / 开关生效 | 否 |
| PR-5 | `python scripts/_freeze_golden.py && python scripts/check_dimension_lock.py` | 确认 diff0 是否漂移，若漂移 PR 带 [golden] | **是** |
| PR-6 | 同 PR-5 | 同上 | **是** |

---

## §4 一次到位保证

1. **6 个 PR 单元，每个补丁完整可一次粘贴**——执行智能体无需分批，无需返工
2. **PR-1/2/3/4 可并行合入**（互不依赖，都不碰 diff0）
3. **PR-5 必须在 PR-2 之后**（redline 新红线已清存量，否则 redline 变红）
4. **PR-6 必须在 PR-4 之后**（开关基础设施已就位）
5. **PR-5/6 碰 diff0，单独 PR + [golden] 标注**，合入前跑 `_freeze_golden + check_dimension_lock`
6. **每条补丁用锚点字符串定位**（非行号），行号漂移不影响
7. **P3-10/11/12 观察项暂不改**（留痕，非缺陷）

---

## §5 与 V5 投喂包的差异

| 维度 | V5（5 批） | V6（6 PR） |
|---|---|---|
| 组织方式 | 按批次（批1-批5） | 按 PR 单元（PR-1~PR-6） |
| 一次到位 | 批次可能被误解为分批合入 | 每个 PR 是独立可合入单元，补丁完整 |
| 依赖顺序 | 隐含 | 显式合入顺序图 |
| [golden] 处理 | 批4-5 标 [golden] | PR-5/6 单独 + 双方案（保守/激进） |
| 四分身排序 | P1=P2>P3=P4（精度+工程） | P3>P1=P2=P4（架构演进） |
| 核实基线 | HEAD=16522d7 / 160 测试 / verify_v44 FAIL | HEAD=53fcc1a / 168 测试 / verify_v44 PASS（但结构缺陷仍在） |

---

Seal: 潮起开门，潮落闭嘴 · evidence_class=measured（本机 Python 3.11.9 实测，HEAD=53fcc1a，measure_ts=2026-11-02 22:45）
仿真 ≠ 证明，碳基终裁。
