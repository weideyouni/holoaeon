# AGENT FEED V38 · 清单诚实化补丁（SHA256SUMS 不动点 + 复算闸 · 千问 V37 P0 修复 · 维度不变）

> **封口密语**：潮起开门，潮落闭嘴
> **证据等级**：evidence_class=simulated，仿真≠证明，碳基终裁
> **工程纪律**：BUILTIN_LAYERS不改 / VERSION不改 / layers=8不改 / diff0不漂移 / PACK_ORDER不动 / **不新增扩展包（模块级）** / 源码不碰（只通过投喂包交豆包执行）
> **版本脉络**：V37（8b18f9b, DOC=0.9.32, 已执行+回执补正）→ **V38（本包，→0.9.33）**
> **需求来源**：千问 V37 评估（`HoloAeon_V37版本功能解析与意义评估_20261107.md`，evidence_class=measured，总分 **79.5**（78.0→79.5 微升））。**P0 已由总监侧独立复算确认属实**：SHA256SUMS 恰 2 条不匹配（reports/dimension_lock.json、scripts/check_dimension_lock.py），清单最后重建停在 c510b58（V22+），跨 15 批未修，README"drift []"宣称不成立
> **第一性原理**：SQLite 的可信度建立在"每个数字都能复算"上。修 2 条哈希是治标；**把"改元文件→重建清单"从人工记忆升级为自动阻断闸**才是治本——这是第二次同源事故（上轮 mirror_hf.py），机制不建，第三次必然发生。

---

## §0 查证结论（总监侧独立复算，2026-11-07）

| 千问主张 | 复算结果 | 判定 |
|----------|----------|------|
| SHA256SUMS 2 条不匹配 | 复算=恰好 2 条（dimension_lock.json / check_dimension_lock.py） | ✅ 属实 |
| 清单最后重建=c510b58 (V22+) | git log -- SHA256SUMS 一致 | ✅ 属实 |
| 总分下降 | **79.5（78.0→79.5 微升）** | ❌ 不属实（口误） |
| 维度锁 note 时点过期（0.9.19/188 vs 0.9.32/382） | 结构核对一致 | ✅ 属实 |
| 徽章 tests-305 vs 门禁 382 矛盾 | 文本核对一致 | ✅ 属实 |

## §1 四人组扬弃式分析

### P4 持衡 / Sutskever（道）
正反馈闭环（外部评估→逐条采纳→留痕→回读）是本项目最硬资产，但**采纳建议的动作本身制造了新漂移**——这证明"靠人记第 2 步"的流程有系统性盲区。修复的价值观：不道歉三次，把第三次堵死在机制里。

### P2 筑基 / Jeff Dean（法）
六补丁：

| 补丁 | 内容 | 类型 |
|------|------|------|
| P38-A | 重建 SHA256SUMS 至不动点（2 条归零） | 元文件 |
| P38-B | 新建 `scripts/check_sums.py`：全清单复算闸（零依赖，exit 0/1），并接入 `scripts/v3_gate.py` 作一道子检查（闸序不变、总数 32→33 或以子项并入现项，执行时按闸门框架适配并保持 32/32 口径不变——若加项则同步口径文档） | 脚本+闸 |
| P38-C | dimension_lock FROZEN_SNAPSHOT 的 note 改为命令回读式（`python -c "..."` 一行实测命令替代时点快照文字） | 数据 |
| P38-D | README×2 徽章 tests-305→382 同步（并注明口径=unittest 主套+v3+verax 合计） | 文档 |
| P38-E | README 一处说清 diff0 双哈希层级：2fc892cf(V1 规格黄金)=规格冻结值 / 6d119b2a(bench 实测)=运行一致性判据，非矛盾 | 文档 |
| P38-F | DOC_VERSION 0.9.32→0.9.33 + R-04 连带 | 版本 |

### P3 构弦 / Kavukcuoglu（术）
1. 全部为元文件/脚本/文档改动，不碰 ReprcHash 参与项 → diff0 零漂移风险
2. check_sums.py 零依赖纯标准库；只读复算（不自动重建——重建仍由批次流程执行，闸只阻断）
3. v3_gate 接入方式：若闸门数变化影响 32/32 口径，优先以"并入现有子检查"实现，保持对外口径不变
4. API 密钥不入模块；不新增扩展包（模块级）

### P1 探微 / Hassabis（器+升维）
本批蒸馏千问审计纪律本身：**每个数字都能复算**。形状=清单不动点+复算闸。全息映射：皮肤→复算闸是 Guard 的清单层分形；诚实边界→"drift [] 宣称必须与复算一致"=零虚报的机械化。千问 79.5 总评"agent 领域 SQLite 最佳候选"——本批把 SQLite 比喻的核心（可复算）制度化。

---

## §2 取 / 弃

**取**：D-01 清单不动点纪律（改元文件必重建）；D-02 复算闸自动阻断；D-03 note 命令回读式（去时点快照——诚实化标注自身也要免陈旧）；D-04 双哈希层级显式化。
**弃**：X-01 自动重建（闸只阻断不重建——重建是批次动作，自动重建会掩盖"哪批改的"追溯性）；X-02 对千问报告未验项的盲目采信（其实测=measured 仅静态，selftest/diff0 等运行值仍以本项目实跑回执为准）。

---

## §3 交付物 A：`scripts/check_sums.py`（新建，完整代码）

```python
# -*- coding: utf-8 -*-
"""check_sums — SHA256SUMS 复算闸（V38，千问 V37 P0 修复）
第一性原理：每个数字都能复算。闸只阻断不重建（重建=批次动作，
自动重建会掩盖追溯性）。改元文件→跑批次重建→闸放行。
零依赖纯标准库。封口密语：潮起开门，潮落闭嘴。
"""
import hashlib
import io
import os
import sys

SEAL = "潮起开门，潮落闭嘴"


def verify(sums_path="SHA256SUMS", root=None):
    root = root or os.getcwd()
    mismatches, unreadable, total = [], [], 0
    p = os.path.join(root, sums_path)
    if not os.path.exists(p):
        return {"ok": False, "error": "SHA256SUMS not found", "seal": SEAL}
    for line in io.open(p, encoding="utf-8", errors="ignore"):
        parts = line.split()
        if len(parts) < 2:
            continue
        total += 1
        f = parts[-1]
        fp = os.path.join(root, f)
        try:
            h = hashlib.sha256(io.open(fp, "rb").read()).hexdigest()
            if h != parts[0]:
                mismatches.append({"file": f, "listed": parts[0][:12],
                                   "actual": h[:12]})
        except Exception as e:
            unreadable.append({"file": f, "error": str(e)[:60]})
    return {"ok": not mismatches and not unreadable,
            "total": total, "mismatches": mismatches,
            "unreadable": unreadable, "action": "report_only"
            "（重建由批次流程执行，闸只阻断）", "seal": SEAL}


def main(argv):
    root = argv[1] if len(argv) > 1 else os.getcwd()
    r = verify("SHA256SUMS", root)
    print(json.dumps(r, ensure_ascii=False, indent=1))
    return 0 if r["ok"] else 1


if __name__ == "__main__":
    import json
    sys.exit(main(sys.argv))
```

## §4 交付物 B：`tests/test_check_sums.py`（新建，完整代码）

```python
# -*- coding: utf-8 -*-
"""V38 复算闸测试。零依赖，确定性断言。"""
import hashlib
import io
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scripts.check_sums import SEAL, verify


def make_repo(d, files, corrupt=None):
    lines = []
    for name, content in files.items():
        p = os.path.join(d, name)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        h = hashlib.sha256(content.encode()).hexdigest()
        with open(p, "w", encoding="utf-8") as f:
            f.write(content)
        lines.append(f"{h}  {name}")
    with open(os.path.join(d, "SHA256SUMS"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    if corrupt:
        with open(os.path.join(d, corrupt), "a", encoding="utf-8") as f:
            f.write("tampered")


class TestCheckSums(unittest.TestCase):
    def test_clean_repo_ok(self):
        with tempfile.TemporaryDirectory() as d:
            make_repo(d, {"a.txt": "hello", "b/c.txt": "world"})
            r = verify("SHA256SUMS", d)
            self.assertTrue(r["ok"])
            self.assertEqual(r["total"], 2)

    def test_tamper_detected(self):
        with tempfile.TemporaryDirectory() as d:
            make_repo(d, {"a.txt": "hello"}, corrupt="a.txt")
            r = verify("SHA256SUMS", d)
            self.assertFalse(r["ok"])
            self.assertEqual(r["mismatches"][0]["file"], "a.txt")

    def test_missing_sums(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertFalse(verify("SHA256SUMS", d)["ok"])

    def test_report_only_no_rewrite(self):
        with tempfile.TemporaryDirectory() as d:
            make_repo(d, {"a.txt": "hello"}, corrupt="a.txt")
            before = io.open(os.path.join(d, "SHA256SUMS"),
                             encoding="utf-8").read()
            verify("SHA256SUMS", d)
            after = io.open(os.path.join(d, "SHA256SUMS"),
                            encoding="utf-8").read()
            self.assertEqual(before, after)   # 闸只阻断不重建

    def test_seal(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(verify("SHA256SUMS", d)["seal"], SEAL)


if __name__ == "__main__":
    unittest.main()
```

> 注：若 `scripts/` 非包目录导致 `from scripts.check_sums import` 失败，测试改为 `importlib.util.spec_from_file_location` 加载，行为断言不变。

---

## §5 其余补丁（P38-A/C/D/E，文字指令，豆包执行）

- **P38-A**：重建 SHA256SUMS（按八步写序第 2 步既有流程），复算归零后记录新清单头（含重建批次=V38、时点）
- **P38-C**：`holoaeon/packs/dimension_lock.json` 中 FROZEN_SNAPSHOT 的 note 字段改为回读式：`"note_cmd": "python -c \"import json;print(json.load(open('holoaeon/packs/dimension_lock.json'))['spec_doc_version'])\""` 类似形态（保持 JSON 合法），删除时点快照文字
- **P38-D**：README×2 顶部徽章 tests-305→tests-382，并在门禁行注明口径=主套+v3+verax
- **P38-E**：README 顶部表格下方补一行说明：`diff0_hash=2fc892cf…（V1 规格黄金，冻结）/ DIFF0=6d119b2a…（bench 16 步实测判据）——层级不同，非矛盾`
- **P38-F**：spec.py DOC_VERSION 0.9.32→0.9.33 + concept_anatomy R-04 连带 + 相关测试断言

## §6 维度不变声明（红线逐条对账）

冻结值/源码红线/diff0 不漂移/小步慢走/append-only/不新增扩展包/API 密钥——全 ✅ 未触碰；**新增强化**：P38-B 把"每数字可复算"制度化为闸门（P4 裁决：闸只阻断不重建，保追溯性）。

## §7 验证清单

1. `python -m unittest tests.test_check_sums -v` → 5 例 PASS
2. `python scripts/check_sums.py .` → ok=true（P38-A 重建后归零）
3. `python -m holoaeon.selftest` → 25/25；`scripts/v3_gate.py --json` → 32/32（口径不变）
4. unittest 全 OK + redline 零违规 + diff0 不漂移（记录实测）
5. README 徽章=382、双哈希说明就位、dimension_lock note 命令回读可用
6. 全部闸门绿后，README"drift []"宣称恢复成立（复算=0 不匹配）

## §8 执行步骤（豆包，单批单提交 · D-13）

- A. 新建 scripts/check_sums.py + tests/test_check_sums.py（§3/§4 代码）
- B. 执行 P38-A 重建（先重建、后跑闸确认归零——顺序不可反）
- C. P38-C/D/E/F 文档与版本改动
- D. §7 全清单验证，记录实测
- E. 单批单提交 → 五地同步 → 回填玉安记忆

## §9 回执格式

```json
{
  "batch": "V38-SUMS-HONESTY",
  "status": "DONE",
  "seal": "潮起开门，潮落闭嘴",
  "doc_version": "0.9.33",
  "sums_rebuilt": "2 mismatches -> 0",
  "check_sums_gate": "installed (report_only)",
  "selftest": "25/25",
  "redline": "0 violations",
  "diff0": "no drift",
  "qwen_p0": "closed"
}
```

---

**封口**：潮起开门，潮落闭嘴。
**潘老师终裁**：碳基终审，仿真≠证明。
