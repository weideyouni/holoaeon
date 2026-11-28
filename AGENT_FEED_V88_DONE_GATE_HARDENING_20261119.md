# AGENT_FEED V88 · 治理闸入 CI 与仓外脚本归位批（HoloAeon 基座）

- **投喂日期**：2026-11-19（四人组策划端 · 桃花庵出品）
- **执行端**：豆包（基座仓 `F:/doubaowork/holoaeon`，当前 HEAD `09774fb` V87A-CTUP-V13，DOC 0.9.79）
- **批次性质**：治理批（`change_class: governance`——允许改 `spec.py`，但必须同批回填母本 `spec_sha256_measured` + 测试断言，且 `genome_hash` 不变。**脱表型不脱基因**）。
- **版本**：DOC_VERSION `0.9.79 → 0.9.80`；VERSION 0.9.1 冻结不动。
- **来源**：千问第十二轮核验 6 项缺陷（P0×1/P1×3/P2×2），四人组实测验真全属实（ci.yml 四闸 0 命中 / scripts 无 unity_check 与 readme_claims / 清单 .py 145 vs 核心包递归 159 / 提交序列 V41-A→V86→V87-A→V85 时间倒挂 / 团标 0 引用 / README 1511 行）。
- **执行序**：**在 LA-V6.4（收口批）之后执行**；本批收口后解锁 NEIKE 批3（V41-B）。NEIKE 批3 的 base_link 三方锁将在本批收口后由其自行现场回读本批新 HEAD。

---

## 一、扬弃裁决（千问 §10.1 六件）

| 千问建议 | 裁决 | 说明 |
|---|---|---|
| P0 四闸进 CI | **取**（先本地跑绿再加，V78b 铁律） | 四个新闸是 V84/V86/V87 核心治理资产，"本地跑一次写回执"=一次性人工证据，非持续机器保证 |
| P1 仓外脚本入仓（方案 A 复制） | **取方案 A**（60 分钟档） | 方案 C（CTUP 升一等公民）留待碳基决断，本批不越权 |
| P1 tautology_scan 第五类 activity_probe | **取**（委托不重造） | 双仓协同第一个真实代码级案例 |
| P1 清单口径披露（方案 A） | **取** | 方案 B（SHA256SUMS-CODE）**弃**——重做 git 已做之事+批次摩擦+违背"清单只钉输入侧"原则（V38 C-07/C-09） |
| P2 批次序号单调化 | **取** | batch_order_monotonic 新面 + CTUP 子号化 + README 回读式 |
| P2 README 瘦身 | **取，带约束改写** | 移历史批次入 `docs/BATCH_LEDGER.md`（append-only）；**禁删卖点段**（合作方版纪律"诚实不等于笨拙"：可复算锚点/边界声明/能力矩阵全保留，只移批次台账）；中英双份同批改（V40 DNA 教训） |
| 千问建议"SUPPLY-CHAIN pin + README 0.3 节补证据句" | **取**（第 7 条 pin，与 LA-V6.4 P1-E 同源同批镜像） | 两仓各登记一份，措辞边界三条款完全一致 |
| 千问建议 L1-L5 安全分级自评 | **取**（自评表登记，零成本） | 《智能助手类智能体安全分级规范与建设指南》公开分级表自评，落 L3-L4，逐条证据 |
| 评分/排名/敏感性叙事 | **不进仓** | 报告层内容，禁入 README/claims（防把序数结论写成宣称） |
| 12-01 AI+ 大会 / 法人主体 / GB/T 2000 题量化自评 | **不进本批**（悬置点单） | 碳基决策/跨批工程 |

---

## 二、P0 四闸进 CI（40 分钟，纯增量）

**顺序铁律：先本地逐闸跑绿，再进 CI**（V78b 教训：不修就加=CI 立刻全红）。

1. 本地预跑四闸：`python -m holoaeon.tautology_scan` / `python scripts/genome_dna_gate.py` / `python scripts/credential_exclusion_check.py` / `python scripts/asset_census.py`——全绿才继续；任何一红先治红（治红过程留痕入回执）。
2. `.github/workflows/ci.yml` 现有 12 步后追加 4 步（照抄第 10/11 步形状，步名回读式、禁写死计数）：

```yaml
      - name: Tautology scan (4 categories + allowlist liveness, readback)
        run: python -m holoaeon.tautology_scan
      - name: Genome DNA gate (G-DNA-01..04 falsifiable)
        run: python scripts/genome_dna_gate.py
      - name: Credential exclusion (3-layer, 0 hit required)
        run: python scripts/credential_exclusion_check.py
      - name: Asset census (ledger vs worktree readback)
        run: python scripts/asset_census.py
```

3. `scripts/ci_preflight.py` 契约面数同步扩容（12→16，A13 双向对齐机制已存在，V78b 用过同手法）。
4. **验收**：CI 步数回读 16；preflight 契约 16 面 PASS；四闸在 CI 日志可见。
5. **红证**：临时在 tautology_scan 白名单加一条无 liveness 关键词的条目 → CI 步必红；验毕移除。

## 三、P1-A 仓外脚本归位（方案 A，复制不是移动）

1. **复制**两个脚本入仓：`holoaeon_lathe/readme_claims_check.py` → `scripts/readme_claims_check.py`；CTUP 的 `unity_check.py`（豆包工作区 `.user_skills/cross-thread-unity-protocol/scripts/`）→ `scripts/unity_check.py`。
2. **仓外原件保留为开发副本**；两处（仓内副本头部 + 仓外原件头部）各加一行注释：「另一份在 <路径>；**以仓内为准**」——防 V75 治过的"静态副本无单一真源"病复发。
3. README 0.9 闸表第 8 门命令改为 `python scripts/readme_claims_check.py`；0.5d 节 CTUP 命令同步改仓内路径。
4. `data/ctup_onboarding.json` 的 `path_abs` 增登记仓内路径（仓外路径保留为 `dev_copy` 字段，双登记不删史）。
5. **验收**：第三方 clean clone 后八门全可跑；`rglob("unity_check*")` 与 `rglob("*readme_claims*")` 仓内命中 ≥1。

## 四、P1-B tautology_scan 第五类 activity_probe（双仓协同第 1 例）

1. `holoaeon/tautology_scan.py` 增第五类 `activity_probe`：**委托而非重造**——语义抄录 `longaeon/gates/_guard.py::activity_check` 的扰动测活性思路（跨仓零 import，指针纪律：源=repo+sha+行域登记在 docstring）。
2. 实现三护栏：① `--with-activity` 显式开关（默认纯静态，保"零执行"属性）；② 固定种子；③ 超时熔断。
3. 命中口径：对白名单外命中项与 `packs/` 判据函数构造两组扰动输入，输出相同 → 标 `activity_suspect`（**待复核，不是判定为病**，与"未登记命中=待复核"既有口径一致）。
4. **金丝雀（红证）**：取 V85 修掉的 `governable` 旧码（二态布尔+浮点判符号无容差，git 历史可取）做对照——修前版必标 `activity_suspect`，修后版必不标。
5. 白名单 8 条带 `liveness` 的既有纪律不变。

## 五、P1-C 清单口径显式披露（HA-P1-3 方案 A）

1. README「数字—命令对照表」+ 0.9 闸表第 6 门旁加披露句：「SHA256SUMS 钉的是**数据与文档侧**（`.json` 170 / `.md` 31 / `.csv` 8 + 18 个关键 `.py`），**源码完整性由 git + 四冻结哈希 + `genome_hash` + 维度锁四重守卫，不由清单守**」。
2. `data/claims_registry.json::narrative` 增一条判据锁这句话（防将来被误删）；中英双份同批改。
3. **不做** SHA256SUMS-CODE 第二份清单（扬弃裁决：弃）。

## 六、P2 三件

### P2-A 批次序号单调化

1. `claims_registry.json::narrative` 增面 `batch_order_monotonic`：判据 = README「最新批次」单元格 V 号 == `git log -1 --format=%s` 解析 V 号，不等即红。金丝雀：把 README 最新批次改成错误 V 号 → 必红。
2. CTUP 序列子号化：`ctup_schema` 序列登记改 `V87-A.1/.2/.3` 子号形式（v1.1/v1.2/v1.3 双序列交叉消除；历史条目加 `renumbered_from` 字段留痕，**禁删史**）。
3. README「最新批次/上一批次」两行改**回读式**（"最新批次 = `git log -1 --format=%s` 现场回读"），修正当前"最新=V85/上一=V87-A"与 commit 时间相反的错误。

### P2-B README 瘦身（带约束）

1. 中文/英文双份同批改：批次台账只留最近 3 批，其余移 `docs/BATCH_LEDGER.md`（**append-only，逐字保留，禁改写**）。
2. **保留清单（禁动）**：能力矩阵、数字—命令对照表、0.3 节对标表、0.9 八门闸表、五地纪律、卖点段与边界声明——合作方版纪律不变。
3. `claims_registry.json::narrative` 增判据「批次台账深度 ≤ 3」。
4. 目标：中文 README ≤1100 行；WebFetch 抓取不再截断。

### P2-C SUPPLY-CHAIN-2026-11 pin + L1-L5 自评

1. `regulation_pins` 增第 7 条（与 LA-V6.4 P1-E 镜像）：`id: "SUPPLY-CHAIN-2026-11"` / `risk_tier: "fast"` / `max_age_days: 90` / note 记录 2026-11-17 微软 `agent-framework` PyPI 投毒事件要点（恶意版 1.26.1/1.26.2、`.pth` 启动级窃取、周下载 4.1 万、60 凭据文件/300 进程环境变量）+ 基座立场 `dependencies=[]` 结构性不适用。**三条边界原样写入**：① 零依赖仅覆盖核心包 `holoaeon/`（bridges/ 部署环境除外）；② 已含恶意包的宿主环境 `.pth` 照样执行，基座不保护宿主；③ 表述是"**不引入该风险**"不是"能防御该风险"。
2. README 0.3 节「别人的通病 → HoloAeon 的回应」第一行回应补一句当下可验证证据（措辞按千问 §11.1 投标句式，边界三条款随行）。
3. **L1-L5 安全分级自评**：新增 `reports/security_tier_self_assessment_20261119.md`（或 data/ 侧登记）——按《智能助手类智能体安全分级规范与建设指南》（2026-06-10 新华网+信通院等发布）公开分级表逐条自评：**结论落 L3-L4**（全生命周期：append-only+逐行 SHA+快照回滚+维度锁；抵御中高级风险：零依赖免疫供应链投毒+凭据零明文+出站白名单空集）。每条对应代码级证据（回读命令）。**标注 `self_assessed=true`，非第三方认证，禁写成获证**。

---

## 七、收口与回执

1. 治理批纪律：`spec.py` 若有改动（DOC_VERSION 一行）→ 同批回填 `GENOME_DNA_MASTER` 的 `spec_sha256_measured` + `test_spec_sha256_matches_dna_master` 断言 + `genome_hash` 不变三件套。
2. 清单重建（本批新增 scripts/ 两文件 + 自评表等入册）；`claims_gate` 12→13 面（新增 batch_order_monotonic）+ narrative 新判据同步登记；`ci_preflight` 16 面。
3. 全量回归：主套 unittest + selftest + v3_gate + redline_scan + 四新闸；结果写 `reports/v88_receipt.json`。
4. 五地收口：S2 Gitee → S3 GitHub（先 Gitee 后 GitHub）→ S4 manifest 重建 → S5 HF；五地回读登记。
5. **红证清单（≥10）**：① 四闸本地预跑全绿留痕；② CI 16 步回读；③ tautology 白名单无 liveness 条目金丝雀红；④ activity_probe 金丝雀（governable 旧码必标/新码必不标）；⑤ 第 8 门仓内路径可跑（clean clone 口径）；⑥ unity_check 仓内 rglob 命中；⑦ batch_order_monotonic 金丝雀红；⑧ 清单口径披露句在位+判据锁；⑨ README 台账深度 ≤3 判据 PASS；⑩ P07 pin 三条边界字段在位。

## 八、纪律与边界（不变量）

- 纯标准库 / 零网络 / 零第三方 / neural=false / claim=0；`spec.py` 治理批三件套铁律。
- append-only：BATCH_LEDGER/ctup_onboarding renumbered_from 均留痕不删史。
- 悬置不动（碳基点单）：法人主体、GB/T 45654-2025 量化自评、NHANES、真实医保目录接入、12-01 大会。
- 执行序：**LA-V6.4 → 本批（V88）→ NEIKE 批3（V41-B）→ NEIKE 批4（LA-V8）**。

---

> 潮起开门，潮落闭嘴。
> 四人组策划端验真+扬弃+装配 · 2026-11-19 · 玉安回填见 #168（SR-20261119-35，git 25a5e935）
