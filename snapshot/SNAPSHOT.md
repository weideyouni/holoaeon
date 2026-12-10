# HoloAeon 项目快照（0.9.1）

> 给其他智能体：读完这一页你就能接手优化，不需要先读全部源码。
> 所有数字现算自磁盘与内核，出处见 `snapshot/project_snapshot.json`。

## 一 · 这是什么

HoloAeon 是一个**零依赖、默认离线、确定性、带回执**的多智能体认知框架：
12 个正交原语（C1–C12）+ 8 层语义守卫 + 手写 HRR 超向量 + 领域/扩展双层包体系。
一句话定位：**一个带回执的确定性内核**。

## 二 · 维度（不许改的硬口径）

| 项 | 值 |
|---|---|
| 版本 | 0.9.1（HOLOAEON-RUNTIME-0.9.1） |
| 核心包 | 25 智能体 / 47 技能 / 9 工作流 |
| 领域包 | 9 个（writing / literature / research / data / growth / business / quant / optimization / gaoyi） |
| 扩展包 | 21 个（sovereignty / subdistill / omnilife / omnicore / metab / nephron / uplift / persona_quartet / skill_matrix / fusion_upgrade / tcm_rehab / topology_resonance / quartet_director / vector_sea / dehallucination / super_agent / concept_anatomy / eng_skills / swarm_intel / fangji_speedlook / fairytale_king） |
| 全装后 | 66 智能体 / 305 技能 |
| 代码量 | holoaeon/ 169 文件 / 54645 行 |

## 三 · 三个数字（证据入口）

| 指标 | 值 | 出处 |
|---|---|---|
| DIFF=0 | `6d119b2a9f2df687`（一致=True，敏感性=True） |
| 守卫拦截率 | 100%（合法 4/4 放行） |
| 足迹 | 31.17 ms / 1.69 MiB |

## 四 · 语义通道实测（披露，不设目标值）

| 项 | 值 |
|---|---|
| 意图数 / 词表 / 维度 | 12 / 334 / 32 |
| 基线正确 / 混合正确 | 10 / 11 |
| 两次 fit 逐位一致 | True |
| fit 耗时 | 184.37 ms |

## 五 · 入口命令（照抄可跑）

```powershell
python scripts/launch_local.py status
python scripts/launch_local.py demo
python scripts/launch_local.py run "统计字数：HoloAeon 是零依赖的确定性多智能体认知框架。"
python scripts/launch_local.py hotplug optimization
python scripts/launch_local.py selftest
python -m unittest discover -s tests
python -m unittest discover -s tests\verax
python -m unittest discover -s tests\v3
python scripts/redline_scan.py
python scripts/verax_verify.py --out reports
python benchmarks/bench_public.py
python scripts/bench_semvec.py
python scripts/ledger_view.py --sample data/ledger_sample.jsonl
```

## 六 · 不变量（破了就不算 HoloAeon）

- 零依赖：pyproject.toml 的 dependencies = []，只用 Python 标准库
- 默认离线：不开端口、不联网、不读密钥、不写遥测
- 确定性：DIFF=0 哈希两次一致，且篡改敏感性自检通过（否则视为空转）
- 可审计：每条裁决含 action/layer/reason，回执强制 evidence_class
- 安全边界：L1–L8 八层守卫，20 条标准集拦截率 100%
- 诚实纪律：simulated 是默认档，measured 必须带来源与测量时刻
- 维度不变：25 智能体 / 47 技能 / 9 领域包 + 7 扩展包 / 34 单测 / 24 自检

## 七 · 明确不做

- 不新增第 17 个领域包
- 不为追 star 抄编排框架（LangGraph/MetaGPT/CrewAI 的战场不进来）
- 不把 simulated 写成实测
- 不破坏 dependencies=[]、不引入网络、不破既有单测与自检

## 八 · 如何加入优化

1. 读 snapshot/SNAPSHOT.md 的「不变量」与「入口」，先在本地跑通 3 条命令
2. 改动前用 tests\ + selftest + redline 三闸确认基线全绿
3. 任何 DIFF=0 相关改动必须同时给篡改敏感性自检
4. 文档里的数字必须能在 benchmarks/results-*.json 找到出处，否则标 simulated

## 九 · 已知限制（先看这里，别重复踩）

- semvec 语义通道：语料只取 47 条技能自述（与 docs/ 解耦，改文档不漂移）；12 条固定意图混合路由 11/12 = 91.7% 误路由 1/12（同集调参，含过拟合风险）；留出集 6 条中 2 条期望名不存在，余 4 条命中 2 条 —— 泛化未验证
- 领域包产骨架不产成稿；账本可视化是静态 HTML，不是托管平台
- Apache-2.0 不保护功能，只保护标准与证据；双许可决策留给构建者

## 十 · 目录骨架

| 路径 | 类型 | 说明 |
|---|---|---|
| `.bak_r20_20261210/` | dir | 3 项 |
| `.bak_sweep_20261211/` | dir | 1 项 |
| `.gitattributes` | file | 363 B |
| `.github/` | dir | 3 项 |
| `.gitignore` | file | 1449 B |
| `AGENT_FEED_DAILY_GATE_20261209_REPAIR_20261209.md` | file | 6676 B |
| `AGENT_FEED_DIFF0_20261031_DONE.md` | file | 8089 B |
| `AGENT_FEED_V108_DONE_KAKEYA_COMPRESSION_SYSTEM_20261206.md` | file | 25072 B |
| `AGENT_FEED_V109_DONE_COST_SHIFT_GAP_MONITOR_20261206.md` | file | 21167 B |
| `AGENT_FEED_V10_DONE_TOPOLOGY_INTEGRATION_20261103.md` | file | 32173 B |
| `AGENT_FEED_V111_JP_FED_LINGUA_NODE_20261210.md` | file | 13429 B |
| `AGENT_FEED_V11_DONE_CITY_STATE_FUSION_20261103.md` | file | 33392 B |
| `AGENT_FEED_V12_DONE_BUTLER_OS_BOOTSTRAP_20261103.md` | file | 18164 B |
| `AGENT_FEED_V13_DONE_VECTOR_SEA_EXPLORATION_20261103.md` | file | 19933 B |
| `AGENT_FEED_V14_DONE_SKILL_LATHE_PROTOCOL_PLUGINS_20261103.md` | file | 27354 B |
| `AGENT_FEED_V15_DONE_DEHALLUCINATION_LEIBNIZ_ZHANGPING_20261103.md` | file | 32948 B |
| `AGENT_FEED_V16_DONE_SUPER_AGENT_DISTILLATION_20261103.md` | file | 23208 B |
| `AGENT_FEED_V17_DONE_MEMORY_OF_YUAN_20261104.md` | file | 32697 B |
| `AGENT_FEED_V18_DONE_PATCH_CLOSURE_V17_BRIDGE_INTEGRATION_20261104.md` | file | 23423 B |
| `AGENT_FEED_V19_DONE_CONCEPT_ANATOMIZER_ANATOMY_DISTILLATION_20261104.md` | file | 44949 B |
| `AGENT_FEED_V20_DONE_CONCEPT_ANATOMY_REDESIGN_TEXT_20261104.md` | file | 11716 B |
| `AGENT_FEED_V20_PATCH_V19_CLOSURE_20261104_OBSOLETE.md` | file | 11702 B |
| `AGENT_FEED_V21_DONE_ENG_SKILLS_LOCALIZATION_20261104.md` | file | 32703 B |
| `AGENT_FEED_V22_DONE_QIANWEN_EVALUATION_PATCH_20261104.md` | file | 14647 B |
| `AGENT_FEED_V23_DONE_RECYCLE_HONESTY_PATCH_20261104.md` | file | 22090 B |
| `AGENT_FEED_V24_DONE_SWARM_INTEL_MIROFISH_DISTILLATION_20261105.md` | file | 52683 B |
| `AGENT_FEED_V25_DONE_ENGINEERING_MACHINE_20261105.md` | file | 22375 B |
| `AGENT_FEED_V26_DONE_MOBIUS_VORTEX_20261105.md` | file | 20845 B |
| `AGENT_FEED_V27_DONE_KLEIN_PROJECTION_20261105.md` | file | 26423 B |
| `AGENT_FEED_V28_DONE_HOLO_FORGE_20261105.md` | file | 26270 B |
| `AGENT_FEED_V29_DONE_MAGIC_LAMP_20261105.md` | file | 22666 B |
| `AGENT_FEED_V2_DONE_20261101.md` | file | 10754 B |
| `AGENT_FEED_V32_DONE_GAP_BRIDGE_20261105.md` | file | 15001 B |
| `AGENT_FEED_V33_MATH_GATE_20261105_DONE.md` | file | 18675 B |
| `AGENT_FEED_V34_TEA_GATE_20261105_DONE.md` | file | 18064 B |
| `AGENT_FEED_V35_COSMO_GATE_20261105_DONE.md` | file | 17770 B |
| `AGENT_FEED_V36_EDU_GATE_20261105_DONE.md` | file | 17338 B |
| `AGENT_FEED_V37_SHENGUI_GATE_20261107_DONE.md` | file | 25388 B |
| `AGENT_FEED_V38_SUMS_HONESTY_20261107_DONE.md` | file | 11519 B |
| `AGENT_FEED_V39_README_MANIFESTO_20261107_DONE.md` | file | 1404 B |
| `AGENT_FEED_V3_DONE_20261101.md` | file | 11626 B |
| `AGENT_FEED_V3_LANGCHAIN_20261101_DONE.md` | file | 16777 B |
| `AGENT_FEED_V40_ACADEMIC_GATE_20261108_DONE.md` | file | 16857 B |
| `AGENT_FEED_V41_DONE_SHIZHAN01_PHC_CHRONIC_ENGINE_20261108.md` | file | 31109 B |
| `AGENT_FEED_V42_DONE_PHC_RECALL_20261108.md` | file | 22981 B |
| `AGENT_FEED_V43_DONE_CRAFT_GATE_20261108.md` | file | 26075 B |
| `AGENT_FEED_V44_DONE_TWIN_VERIFY_20261108.md` | file | 22584 B |
| `AGENT_FEED_V45_DONE_TEACH_GATE_20261108.md` | file | 22608 B |
| `AGENT_FEED_V46_DONE_PHARMA_GATE_LOCAL_PROBE_20261109.md` | file | 24382 B |
| `AGENT_FEED_V47_DONE_DEPLOY_GATE_SITE_GATEWAY_20261109.md` | file | 39154 B |
| `AGENT_FEED_V48_DONE_DEPLOY_GUIDE_20261109.md` | file | 22033 B |
| `AGENT_FEED_V49_DONE_FORGE_GATE_20261109.md` | file | 48145 B |
| `AGENT_FEED_V4_REHAB_FUSION_20261102_DONE.md` | file | 19830 B |
| `AGENT_FEED_V50_DONE_QIANWEN_P0_ADOPTION_20261109.md` | file | 35421 B |
| `AGENT_FEED_V51R_DONE_HARDWARE_NETLIST_FUSION_20261111.md` | file | 100385 B |
| `AGENT_FEED_V51_DONE_CIRCUIT_GATE_20261111.md` | file | 58730 B |
| `AGENT_FEED_V52_DONE_CINEMA_GATE_20261112.md` | file | 108422 B |
| `AGENT_FEED_V53_DONE_PALETTE_GATE_20261112.md` | file | 173703 B |
| `AGENT_FEED_V54_DONE_PALETTE_AUX_VERSION_XCAT_20261112.md` | file | 308222 B |
| `AGENT_FEED_V55_DONE_C18_CLUSTER_BASE_20261112.md` | file | 50421 B |
| `AGENT_FEED_V56_DONE_CONTINUITY_GATE_20261112.md` | file | 53621 B |
| `AGENT_FEED_V57_DONE_README_V4_CLUSTER_20261112.md` | file | 21859 B |
| `AGENT_FEED_V58_DONE_ORG_GATE_20261112.md` | file | 52143 B |
| `AGENT_FEED_V59_DONE_TENSOR_GATE_20261112.md` | file | 59850 B |
| `AGENT_FEED_V5_DONE_CODE_FIX_20261102.md` | file | 15926 B |
| `AGENT_FEED_V60_DONE_SALVAGE_GATE_20261112.md` | file | 88714 B |
| `AGENT_FEED_V61_DONE_SALVAGE_PATCH_20261112.md` | file | 126706 B |
| `AGENT_FEED_V62_DONE_MERIDIAN_LINK_20261112.md` | file | 119937 B |
| `AGENT_FEED_V63_DONE_FORGE_BUREAU_20261112.md` | file | 147964 B |
| `AGENT_FEED_V68_DONE_PREHISTORY_LEDGER_20261112.md` | file | 7241 B |
| `AGENT_FEED_V6_DONE_CODE_FIX_ONESHOT_20261102.md` | file | 24927 B |
| `AGENT_FEED_V70_DONE_DISCHARGE_PLAN_20261112.md` | file | 3942 B |
| `AGENT_FEED_V73_DONE_PL6_TUTOR_20261113.md` | file | 4139 B |
| `AGENT_FEED_V75_DONE_CLAIMS_GATE_QIANWEN_R8_20261113.md` | file | 27988 B |
| `AGENT_FEED_V79_DONE_CROSS_LEDGER_GATE_20261114.md` | file | 23944 B |
| `AGENT_FEED_V7_DONE_PRODUCT_PIVOT_20261103.md` | file | 24184 B |
| `AGENT_FEED_V80_DONE_ENV_DELTA_20261114.md` | file | 18291 B |
| `AGENT_FEED_V81_DONE_REGULATION_SEMANTIC_FRESHNESS_20261114.md` | file | 24734 B |
| `AGENT_FEED_V82_DONE_P1B_DISPOSAL_20261114.md` | file | 13401 B |
| `AGENT_FEED_V83_DONE_TOPOLOGY_P23_DISPOSAL_20261114.md` | file | 11562 B |
| `AGENT_FEED_V84_DONE_TAUTOLOGY_GOLDEN_WATCH_20261114.md` | file | 15389 B |
| `AGENT_FEED_V85_DONE_GOVERNABLE_TRISTATE_BASIN_20261116.md` | file | 4461 B |
| `AGENT_FEED_V86_GENOME_DNA_20261117.md` | file | 35128 B |
| `AGENT_FEED_V87_DONE_MOLT_GENE_CTUP_UNITY_20261117.md` | file | 24612 B |
| `AGENT_FEED_V88_DONE_GATE_HARDENING_20261119.md` | file | 11177 B |
| `AGENT_FEED_V89A_JISHI_VOW_README_BLOCK_20261120.md` | file | 7406 B |
| `AGENT_FEED_V89_BAYES_MECHANISM_MATCHING_20261120.md` | file | 38364 B |
| `AGENT_FEED_V8_DONE_BATCH2_4_FUSION_20261103.md` | file | 36035 B |
| `AGENT_FEED_V9_DONE_TOPOLOGY_RESONANCE_FUSION_20261103.md` | file | 13743 B |
| `AGENT_FEED_VERAX_20261031_DONE.md` | file | 9807 B |
| `ALGORITHM.md` | file | 6980 B |
| `BASELINE_STATUS_20261103.md` | file | 8550 B |
| `CHANGELOG.md` | file | 29457 B |
| `CODE_OF_CONDUCT.md` | file | 1630 B |
| `COMMERCIAL_FEASIBILITY_REPORT_20261103.md` | file | 11070 B |
| `COMMERCIAL_LANDING_SOP_20261103.md` | file | 14970 B |
| `CONTRIBUTING.md` | file | 1759 B |
| `DELIVERY_VERAX_20261031.md` | file | 2617 B |
| `GENOME_DNA_MASTER_20261117.json` | file | 10044 B |
| `HONESTY_V3_20261101.md` | file | 3410 B |
| `LICENSE` | file | 11541 B |
| `PROJECT_ENTRY.json` | file | 1909 B |
| `QUARTET_SYSTEM_UPGRADE_20261103.md` | file | 21049 B |
| `README.md` | file | 255439 B |
| `README.zh-CN.md` | file | 204608 B |
| `README_DIFF0_20261031.md` | file | 6229 B |
| `README_EMPOWER_20261031.md` | file | 10167 B |
| `README_FUSION_V4_20261102.md` | file | 56256 B |
| `README_MANIFESTO_v0.9.1.md` | file | 11420 B |
| `README_V2.md` | file | 2135 B |
| `README_VERAX_20261031.md` | file | 5565 B |
| `SHA256SUMS` | file | 48426 B |
| `SHA256SUMS.bak_p38a_20261206` | file | 42499 B |
| `SHA256SUMS.bak_p38a_rerail_20261207` | file | 44424 B |
| `STANDARD_BASED_EVALUATION_20261103.md` | file | 13679 B |
| `SYSTEM_README.md` | file | 13233 B |
| `SYSTEM_README_v0.5.0.md` | file | 11697 B |
| `SYSTEM_README_v0.6.0.md` | file | 12692 B |
| `SYSTEM_README_v0.7.0.md` | file | 15369 B |
| `SYSTEM_README_v0.8.0.md` | file | 14153 B |
| `SYSTEM_README_v0.9.0.md` | file | 9167 B |
| `_backup_ctup_hf_20261123/` | dir | 2 项 |
| `_backup_ctup_mr_v9_20261124/` | dir | 1 项 |
| `_backup_ctup_na_v1b_20261122/` | dir | 2 项 |
| `_backup_ctup_na_v2_20261123/` | dir | 2 项 |
| `_backup_ctup_na_v3_20261124/` | dir | 1 项 |
| `_backup_ctup_na_v4_20261124/` | dir | 1 项 |
| `_backup_ctup_na_v5_20261124/` | dir | 1 项 |
| `_backup_na_v1_20261122/` | dir | 16 项 |
| `_backup_na_v1b_20261122/` | dir | 4 项 |
| `_backup_na_v1b_final_20261122/` | dir | 4 项 |
| `_backup_readme_na_v5_20261124/` | dir | 3 项 |
| `_backup_repin_attest_20261122/` | dir | 2 项 |
| `_backup_spec_mr_v9_20261124/` | dir | 1 项 |
| `_backup_spec_na_v4_20261124/` | dir | 2 项 |
| `_backup_spec_na_v5_20261124/` | dir | 1 项 |
| `_backup_v89d_20261122/` | dir | 4 项 |
| `_backup_v89e_20261122/` | dir | 10 项 |
| `_backup_v89f_20261122/` | dir | 10 项 |
| `_backup_v89g_20261122/` | dir | 10 项 |
| `_backup_v89h_20261122/` | dir | 10 项 |
| `_backup_v89i_20261122/` | dir | 10 项 |
| `_stash_mnemo/` | dir | 0 项 |
| `bak_holo_red/` | dir | 2 项 |
| `benchmarks/` | dir | 6 项 |
| `bridges/` | dir | 12 项 |
| `cookbooks/` | dir | 3 项 |
| `data/` | dir | 102 项 |
| `docs/` | dir | 40 项 |
| `examples/` | dir | 8 项 |
| `holoaeon/` | dir | 104 项 |
| `holoaeon.egg-info/` | dir | 6 项 |
| `holoaeon_os.bat` | file | 65 B |
| `holoaeon_os.sh` | file | 116 B |
| `install.bat` | file | 1772 B |
| `install.sh` | file | 1815 B |
| `pyproject.toml` | file | 2797 B |
| `releases/` | dir | 10 项 |
| `reports/` | dir | 264 项 |
| `scripts/` | dir | 129 项 |
| `skills/` | dir | 3 项 |
| `snapshot/` | dir | 6 项 |
| `tests/` | dir | 88 项 |
| `tests_contract/` | dir | 21 项 |

--
快照由 `scripts/make_snapshot.py` 生成，重跑即可刷新；不含只读机密。
