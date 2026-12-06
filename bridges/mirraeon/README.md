# bridges/mirraeon —— 基座侧耦合桥

**契约：** `COUPLING_CONTRACT.json`（`YUAN-MIRRAEON-COUPLING-CONTRACT/1.0`，coupling_id `HOLOAEON-MIRRAEON-COUPLING-20261130`）
**桥文件：** `mirraeon_bridge.py`（`YUAN-MIRRAEON-BRIDGE/1.0`，纯标准库 / 离线 / 除 tests 计时外确定性）
**回执：** `F:\doubaowork\holoaeon\reports\mirraeon_coupling_YYYYMMDD.json`（`YUAN-MIRRAEON-COUPLING-RECEIPT/1.0`）
**自测：** `selftest.py`（12 断言）
**密令：** 潮起开门，潮落闭嘴　**署名：** 桃花庵出品

## 为什么放在 `bridges/`

`holoaeon/` 核心包是零网络、零依赖、确定性的；`bridges/` 是宿主桥层，允许联网与非确定性，但必须**如实回执**（见 `F:\doubaowork\holoaeon\bridges\README.md`）。mirraeon 是独立 git 仓（standalone，不嵌套、不共用工作区），因此耦合只能走**旁挂桥 + registry 注册 + 闸门纳管**，不得把对端代码搬进基座。

## 七个子命令

| 子命令 | 作用 | 权威判据 |
| --- | --- | --- |
| `doctor` | 对端仓/包/入口在位、git HEAD、registry 最新 `head_YYYYMMDD`、`head_match`、对端工作树洁净度 | git 实测 > registry |
| `metrics` | 1639 职业 / 8 典类 / 4 士农工商 / 4 蒸馏层 / 2 双脑 / 19 实体 / 1331 网格 | 源码常量回读，不采叙述 |
| `gates` | `mirror_ledger.check_batch`（MR-V2）+ `mirror_meridian.check_all`（MR-V1）+ core/brain 原生 | 对端原生闸原位实跑 |
| `tests` | `unittest discover -s tests -q`（239 例） | 子进程实测 |
| `route` | 双脑边界四分流（pass / reject / downgrade / human） | `brain_gate.route` 唯一入账通路 |
| `contract` | 回读本契约 | 契约文件 |
| `all` | 四检聚合 → 合成回执（`--write` 落盘） | 四检全 ok 才 PASS |

通用开关：`--json`（机读）、`--write`（落回执）、`--action <JSON>`、`--verdict <pass|reject|downgrade|human>`。

## 运行时注意（已实证的两个坑）

1. **cwd 依赖**：`check_batch()` / `check_all()` 内部走 `data/alias_map.csv` 等相对路径，必须在 `mirraeon` 仓根下调用。桥内用 `_repo_cwd()` 上下文管理器 `chdir` 后复原，不留痕。
2. **本会话 PATH 无 git**：本机 agent 会话 `$env:Path` 被运行时替换，裸 `git` 不可用。桥内 `_git_exe()` 依次回退 `GIT_EXE` 环境变量 → `C:\Program Files\Git\cmd\git.exe` → `shutil.which`；`holoaeon_boot.ps1` 已同步做会话级 PATH 注入。

## 写边界（刚性）

对端 `read-only`：允许读源码与 data、进程内调用 `check_*` / `route`、子进程跑对端单测；**禁止**写入/新建/删除对端任何文件、对端 `git add/commit/push`、改对端 `data/` 资产、代对端签收据。`selftest.py::test_10_no_write_to_sibling` 以 `git status --porcelain` 前后比对 + 文件名标记扫描双重断言。

## 验收读数（2026-11-30 实跑）

```
[doctor]  head=36be5536 expected=36be5536 match=True
[metrics] professions=1639 categories=8 realms=4 entities=19 grid=1331
[gates]   batch=202/202 PASS（19 子闸全 PASS）| meridian=31/31 PASS
[tests]   Ran 239 tests OK
[selftest] Ran 12 tests OK
[mirraeon git status] 0 dirty lines
```

## 常用命令

```powershell
cd F:\doubaowork\holoaeon
$env:PYTHONIOENCODING='utf-8'
python bridges\mirraeon\mirraeon_bridge.py all --write
python bridges\mirraeon\mirraeon_bridge.py gates --json
python bridges\mirraeon\selftest.py
```

## 与基座的继承关系

- **boot 判据**：本桥不改 B1–B8；B3 头对齐由 `project_registry.json` 的 `projects[]` 内最新 `head_YYYYMMDD` 决定（本轮已追加 `head_20261130`，boot 由 BLOCKED 转 PASS 5/5）。
- **记忆**：13 域不新增第 14 个 JSON；本耦合登记在 registry `mirraeon` 条目内。
- **五地同步**：对端 §7 明令 S2/S3/S4/S5 不 push；S4 向量海由基座 manifest 承接（本仓不经 S4）。
- **版本**：mirraeon `0.1.0`，本桥不读不改对端版本。
