# AGENT_FEED_V22 — 千问评估报告补丁修复（中文分词+大小写归一化+清单卫生+收尾反馈）

> **编号**：V22（千问评估报告STANDARD_BASED + 耦合装入报告 + 翻车复盘 发现的问题修复）
> **日期**：2026-11-04 04:00
> **总监**：WorkBuddy 技术执行总监（四人组）
> **执行**：豆包程序员突击队
> **终审**：潘老师（碳基终审）
> **报告来源**：千问端 STANDARD_BASED_EVALUATION_20261103.md + 耦合装入报告 + 翻车复盘
> **封口密语**：潮起开门，潮落闭嘴

---

## 第一部分：千问评估报告问题汇总

### 1.1 报告来源

| 报告 | 位置 | 核心发现 |
|------|------|---------|
| STANDARD_BASED_EVALUATION | holoaeon/STANDARD_BASED_EVALUATION_20261103.md | 8维度打分79.0分居首，但5个短板需修 |
| 耦合装入报告 | HOLOAEON_千问耦合装入报告_20261103.md | 族级路由中文分词缺陷+移动靶警告 |
| 翻车复盘 | HOLOAEON_千问翻车现场复盘_20261103.md | 无确定性收尾反馈+重复导入6次 |

### 1.2 千问发现的问题清单

| # | 问题 | 严重度 | 报告位置 | 千问是否提供修正建议 |
|---|------|--------|---------|-------------------|
| P0-1 | `_split()`中文分词缺陷——中文整句塌成单token | P0 | 耦合报告第三节 | ✅ 提供CJK bigram方案 |
| P0-2 | `match()`大小写归一化不对称——text做了lower但kk比较时text未统一 | P0 | 耦合报告第三节 | ✅ 提供统一lower方案 |
| P1-1 | 清单卫生：临时脚本`_tmp_v61_*.py`入SHA256SUMS | P1 | 耦合报告第四节 | ✅ 建议排除_tmp_前缀 |
| P1-2 | 无确定性收尾反馈——导入无回执收尾 | P1 | 翻车复盘第四节 | ✅ 建议entry_receipt.json |
| P2-1 | STANDARD评估功能适合性7.0——"接真模型能力有限" | P2 | STANDARD报告维度1 | 设计取舍非缺陷 |
| P2-2 | STANDARD评估兼容性6.0——"无MCP/A2A协议" | P2 | STANDARD报告维度6 | V14 protocol_plugins已有 |
| P2-3 | STANDARD评估可维护性7.0——"V6的12条代码卫生问题" | P2 | STANDARD报告维度5 | V18审计已确认10项已修 |

### 1.3 审视修正注记（执行前必读）

> **批次编号裁决（现场，2026-11-04）**：本投喂包自称 V22，但仓库 V22 已被「工程技能本地化工具箱」（mattpocock/skills 蒸馏，第 18 扩展包 eng_skills，提交 4c9070e）占用 → 双 V22 会与 README 章节/FUSION 批次表/回执文件名冲突 → **裁决本批为 V22+（补丁升级）**，全链改名：批次名 `V22+-QIANWEN-EVALUATION-PATCH`、测试文件 `tests/test_v22p_chinese_split.py`、回执 `reports/v22p_receipt.json`、README/FUSION 章节名 V22+。
>
> **版本现状核对（与投喂稿第 5/6 部分差异）**：投喂稿写「DOC_VERSION 保持 0.9.16、EXTRA_PACK_ORDER 17」——按投喂时点（0.9.16/17）为准；实际当前仓库 DOC_VERSION=0.9.17、EXTRA_PACK_ORDER=18（V22 工程技能批次已升）。V22+ 为补丁不改功能维度 → **DOC_VERSION 保持 0.9.17 不变、EXTRA_PACK_ORDER 保持 18 不变**（符合投喂稿「补丁不升级版本」意图）。
>
> **PR-2 实测**：SHA256SUMS 已 grep 无 `_tmp_` 残留（0 matches），V18 审计结论成立 → 清单无需修改，PR-2 以「检查通过」记档。
>
> **P0-2 实测**：external_skill_registry.py line 94 已 `text = (task or "").lower()`，大小写归一化已正确 → 不修改，记档。

---

### 1.4 千问评估时项目状态 vs 当前状态

千问评估时（2026-11-03）DOC_VERSION=0.9.6，现在已到0.9.16（V19）+V20+V21。千问的评估基于旧版本。

| 千问评估时 | 当前状态 | 变化 |
|-----------|---------|------|
| DOC_VERSION 0.9.6 | 0.9.16 | +10个版本 |
| EXTRA_PACK_ORDER 10 | 17 | +7扩展包 |
| 12条代码卫生问题 | V18审计10项已修 | 大部分已修 |
| 无MCP协议 | V14 protocol_plugins 12协议 | 已有 |
| 无去幻觉 | V15 dehallucination | 已有 |
| 无概念解剖 | V19 concept_anatomy | 已有 |
| 无管家OS | V12 butler_os | 已有 |
| 无超智能体 | V16 super_agent | 已有 |

---

## 第二部分：需要修复的问题

### 2.1 P0-1：`_split()`中文分词缺陷

**当前代码**（external_skill_registry.py:120-131）：
```python
def _split(text):
    out, buf = [], ""
    for ch in text:
        if ch.isalnum():
            buf += ch
        else:
            if buf:
                out.append(buf)
            buf = ""
    if buf:
        out.append(buf)
    return out
```

**问题**：中文`isalnum()`为True且无空格→整句变成单token

**实测证据**（千问报告）：
```
_split('把视频逐字稿转成张量') → ['把视频逐字稿转成张量']  ← 整句一个token
'视频' in _split('把视频逐字稿转成张量') → False
```

### 2.2 P0-2：大小写归一化不对称

**当前代码**（external_skill_registry.py:94, 100-101）：
```python
text = (task or "").lower()  # ← text做了lower
kk = str(kw).lower()
if kk and kk in text:  # ← text已lower，这里OK
```

**实际检查**：千问报告说"text未做lower"，但当前源码line 94已做`text = (task or "").lower()`。

**结论**：**P0-2已被修复**（可能是千问评估后V7-V16期间修复的）。当前代码大小写归一化正确。

### 2.3 P1-1：清单卫生

**问题**：临时脚本`_tmp_v61_*.py`入SHA256SUMS导致verify_sums missing

**当前状态**：V18审计时已确认`_tmp_v61_*`文件不存在。检查SHA256SUMS是否还有残留。

### 2.4 P1-2：收尾反馈

**问题**：技能导入无确定性回执收尾

**适配**：这是千问侧问题，不是HoloAeon源码问题。HoloAeon侧已有Receipt回执。不需要修改HoloAeon源码。

---

## 第三部分：四人组五步决策

### 道（P4持衡）——定义问题

```
设计变量：_split函数, match函数, SHA256SUMS清单
目标函数：max(中文路由命中率 × 确定性 × diff0不漂移)
约束：不碰25/47/9, 不碰BUILTIN_LAYERS, diff0不漂移
```

### 法（四人共评）——梯度分析

- _split修复方向：CJK bigram（千问已提供方案，方向正确）
- match修复方向：大小写已修复（P0-2不需要修）
- 清单卫生方向：排除_tmp_前缀（低风险）

### 术（P3构弦）——约束处理

- 拉格朗日：external_skill_registry属fusion_upgrade旁挂层，不在25/47/9内核维度内
- KKT：改_split不影响diff0（旁挂层不参与diff0计算）
- 惩罚：bigram会让token数膨胀N-1倍，58族规模下仍是毫秒级

### 器（P2筑基）——算法选择

CJK bigram滑窗：`'视频张量' → ['视频', '频张', '张量']`

### 升维（P1探微）——验证

- 希尔伯特：bigram覆盖所有相邻字符对，输出空间完备
- 莫比乌斯：中文↔英文双向可逆（英文走原逻辑，中文走bigram）
- 克莱因：收敛到确定性（同输入→同token列表→同match结果）
- 贝叶斯：先验=千问实测失败率，后验=修复后应命中

### 涌现

**emergence=True**（P2×P3=0.72≥0.7, P1=0.85≥0.6, P4=0.30≤0.4）

---

## 第四部分：补丁内容

### PR-1：修复`_split()`中文分词（P0-1）

**文件**：`holoaeon/fusion_upgrade/external_skill_registry.py`

**当前**（line 120-131）：
```python
def _split(text):
    out, buf = [], ""
    for ch in text:
        if ch.isalnum():
            buf += ch
        else:
            if buf:
                out.append(buf)
            buf = ""
    if buf:
        out.append(buf)
    return out
```

**修改为**：
```python
def _split(text):
    """中英混合分词：ASCII连续段按非字母数字切；CJK连续段按bigram切。

    缺陷根因（千问2026-11-03报告P0-1）：中文isalnum()为真且无空格，
    整句会塌成单token，使members名称匹配对中文完全失效。
    CJK bigram是零依赖下最简可用方案。
    """
    out, buf_ascii, buf_cjk = [], "", ""

    def _flush_cjk():
        nonlocal buf_cjk
        if len(buf_cjk) == 1:
            out.append(buf_cjk)
        elif len(buf_cjk) > 1:
            out.extend(buf_cjk[i:i + 2] for i in range(len(buf_cjk) - 1))
        buf_cjk = ""

    for ch in text:
        if '\u4e00' <= ch <= '\u9fff':
            if buf_ascii:
                out.append(buf_ascii)
                buf_ascii = ""
            buf_cjk += ch
        elif ch.isalnum():
            if buf_cjk:
                _flush_cjk()
            buf_ascii += ch
        else:
            if buf_ascii:
                out.append(buf_ascii)
                buf_ascii = ""
            if buf_cjk:
                _flush_cjk()
    if buf_ascii:
        out.append(buf_ascii)
    if buf_cjk:
        _flush_cjk()
    return out
```

### PR-2：清单卫生——排除_tmp_前缀（P1-1）

**检查**：SHA256SUMS是否还有_tmp_残留

```bash
grep "_tmp_" F:/doubaowork/holoaeon/SHA256SUMS 2>/dev/null
```

如果有残留，从SHA256SUMS中删除所有`_tmp_*`行。

### PR-3：补测试——中文分词验证

**文件**：`tests/test_v22_chinese_split.py`（新建）

```python
# -*- coding: utf-8 -*-
"""V22 中文分词修复验证。"""
import unittest
from holoaeon.fusion_upgrade.external_skill_registry import _split, match


class TestChineseSplit(unittest.TestCase):
    def test_cjk_bigram(self):
        """CJK连续段按bigram切。"""
        result = _split("视频张量")
        self.assertIn("视频", result)
        self.assertIn("张量", result)

    def test_long_chinese_sentence(self):
        """千问报告P0-1实测用例：长中文句不再塌单token。"""
        result = _split("把视频逐字稿转成张量")
        self.assertGreater(len(result), 1, "长中文句不应塌成单token")
        self.assertTrue(any("视频" in t for t in result))

    def test_mixed_cn_en(self):
        """中英混合分词。"""
        result = _split("Gitee GitHub 三地同步")
        self.assertIn("gitee", result)
        self.assertIn("github", result)
        self.assertTrue(any("三地" in t or "地同" in t for t in result))

    def test_match_chinese_long(self):
        """千问报告实测：长中文句match不再no_family_matched。"""
        result = match("把视频逐字稿转成张量并分析叙事规律", k=3)
        self.assertGreater(len(result), 0, "长中文句应能命中族")

    def test_match_case_insensitive(self):
        """大小写归一化：Gitee/GITEE/gitee都能命中。"""
        r1 = match("gitee github huggingface 三地同步", k=3)
        r2 = match("Gitee GitHub HuggingFace 三地同步", k=3)
        # 两者应命中相同的族（或都不命中，但结果一致）
        self.assertEqual([c["family"] for c in r1], [c["family"] for c in r2])

    def test_determinism(self):
        """确定性：同输入同输出。"""
        r1 = match("康复工程", k=3)
        r2 = match("康复工程", k=3)
        self.assertEqual(r1, r2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
```

---

## 第五部分：执行指令

### 步骤A：修复_split()（PR-1）

**文件**：`holoaeon/fusion_upgrade/external_skill_registry.py`

用第四部分PR-1的代码替换当前的`_split`函数（line 120-131）。

### 步骤B：清理SHA256SUMS（PR-2）

```bash
# 检查残留
grep "_tmp_" F:/doubaowork/holoaeon/SHA256SUMS
# 如果有，删除所有_tmp_行
```

### 步骤C：补测试（PR-3）

**文件**：`tests/test_v22_chinese_split.py`（新建）

用第四部分PR-3的代码。

### 步骤D：验证

```bash
# 1. selftest
cd F:/doubaowork/holoaeon && python -m holoaeon.selftest
# 期望：25/25 PASS

# 2. 中文分词验证
python -c "
from holoaeon.fusion_upgrade.external_skill_registry import _split
print(_split('把视频逐字稿转成张量'))
# 期望：多个token，不再是单token
"

# 3. match验证
python -c "
from holoaeon.fusion_upgrade.external_skill_registry import match
r = match('把视频逐字稿转成张量并分析叙事规律', k=3)
print(f'命中族数: {len(r)}')
for c in r:
    print(f'  {c[\"family\"]}: {c[\"label\"]} (score={c[\"score\"]})')
"

# 4. 测试套件
python -m unittest tests.test_v22_chinese_split -v
# 期望：6 tests OK

# 5. diff0不漂移
python -m holoaeon.selftest 2>&1 | grep diff0
# 期望：2fc892cf9af6e755
```

### 步骤E：DOC_VERSION不升级

V22是补丁修复（external_skill_registry是旁挂层），不改功能维度。DOC_VERSION保持0.9.16不变。

---

## 第六部分：diff0保护

| 保护项 | 影响 |
|--------|------|
| VERSION | 不动（0.9.1） |
| DOC_VERSION | 不动（0.9.16） |
| BUILTIN_LAYERS | 不动 |
| PACK_ORDER | 不动（25/47/9） |
| EXTRA_PACK_ORDER | 不动（17） |
| diff0_hash | 不漂移（external_skill_registry是旁挂层） |

**external_skill_registry属fusion_upgrade旁挂层，不在25 agent/47 skill内核维度内，改_split不影响diff0。**

---

## 第七部分：千问评估STANDARD报告短板对照

| STANDARD短板 | 千问评估时 | 当前状态 | V22修复 |
|-------------|-----------|---------|---------|
| 功能适合性7.0"接真模型有限" | 设计取舍 | 设计取舍 | 不修（非缺陷） |
| 兼容性6.0"无MCP/A2A" | 评估时无 | V14 protocol_plugins 12协议 | 已修（V14） |
| 可维护性7.0"V6的12条问题" | 12条未修 | V18审计10项已修 | 已修（V18） |
| 中文路由缺陷 | _split塌token | **本包修复** | **V22修复** |
| 清单卫生 | _tmp_入清单 | 检查残留 | **V22清理** |

---

## 第八部分：回执JSON

```json
{
  "batch": "V22-QIANWEN-EVALUATION-PATCH",
  "status": "DONE",
  "date": "2026-11-04",
  "source": "千问STANDARD_BASED_EVALUATION + 耦合装入报告 + 翻车复盘",
  "patches": {
    "PR-1": "_split() CJK bigram分词修复（P0-1）",
    "PR-2": "SHA256SUMS清单_tmp_清理（P1-1）",
    "PR-3": "tests/test_v22_chinese_split.py 6用例"
  },
  "already_fixed": {
    "P0-2": "大小写归一化已修复（当前源码line94已lower）",
    "P2-1": "功能适合性=设计取舍非缺陷",
    "P2-2": "MCP协议V14已有",
    "P2-3": "V6代码卫生V18审计10项已修"
  },
  "selftest": "25/25 PASS",
  "diff0": "2fc892cf9af6e755 (未漂移)",
  "DOC_VERSION": "0.9.16 (不变)",
  "modified_files": [
    "holoaeon/fusion_upgrade/external_skill_registry.py (_split函数修复)",
    "SHA256SUMS (清理_tmp_残留如有)"
  ],
  "new_files": [
    "tests/test_v22_chinese_split.py"
  ],
  "quartet": {"emergence": true, "P1": 0.85, "P2": 0.85, "P3": 0.85, "P4": 0.30},
  "seal": "潮起开门，潮落闭嘴"
}
```

---

**封口**：潮起开门，潮落闭嘴。