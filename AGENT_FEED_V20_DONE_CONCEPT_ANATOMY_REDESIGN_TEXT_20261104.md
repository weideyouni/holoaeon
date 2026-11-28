# AGENT_FEED_V20 — 概念解剖器重设计（文字版·落地场景优先）

> **编号**：V20（V19执行后重设计，非补丁）
> **日期**：2026-11-04 02:30
> **总监**：WorkBuddy 技术执行总监（四人组）
> **执行**：豆包程序员突击队
> **终审**：潘老师（碳基终审）
> **路线**：先文字落地场景 → 后多模态（V21）
> **封口密语**：潮起开门，潮落闭嘴

---

## 第一部分：为什么V19看不懂

### 1.1 潘老师指出四个问题

| 问题 | 原因 |
|------|------|
| 看不懂 | 手册写的是"十步工序+26Token+四检查"，全是学术黑话，没说这东西到底能干嘛 |
| 不会用 | 给了4个入口（API/CLI/-m/菜单），反而让人迷糊——我到底该用哪个？ |
| 没实际用途 | 解剖出个JSON，然后呢？拿这个JSON干嘛？ |
| 落地场景缺失 | 手册是给开发者看的，不是给用户看的 |

### 1.2 根本原因

V19做了**能力**（能解剖概念），但没做**用途**（解剖出来能干嘛）。

就像造了一台精密机床，但没告诉任何人这机床能车什么零件、车出来装到哪。

---

## 第二部分：概念解剖器到底能干什么

### 一句话说清

**概念解剖器 = HoloAeon项目的"汉字字典"——你看到"经络""赫布场""城邦"这些词看不懂时，查一下，它告诉你这个词是哪个模块、由哪些零件组成、怎么验证它在工作。**

### 三个真实落地场景

---

#### 场景一：新人看代码看不懂"经络"是什么

**谁用**：新加入项目的开发者、想读懂源码的贡献者

**怎么用**：
```
python -m holoaeon.concept_anatomy 经络
```

**看到什么**（文字版）：
```
经络（机制类概念）
═══════════════════════════════════════

一句话：相似的记忆/节点会自动关联，像共振一样

靠什么实现：topology_resonance_pack.py 里的 resonance_node 函数

由8个零件组成：
  1. resonance_node     共振节点（核心）
  2. mandala_fanout     曼陀罗扇出
  3. mobius_edge       莫比乌斯边
  4. klein_convergence  克莱因收敛
  5. kalman_state        卡尔曼状态
  6. bayesian_guard       贝叶斯守卫
  7. hilbert_project       希尔伯特投影
  8. dissipation_measure    耗散度量

怎么验证它在工作：同一个关键词查两次，结果一模一样

去哪看源码：packs/topology_resonance_pack.py
```

**产出**：一段可直接读的文字解释，新人立刻知道"经络=共振关联机制"，去哪看源码。

---

#### 场景二：修改代码前确认影响范围

**谁用**：要改某个模块的开发者

**怎么用**：先解剖相关概念，看它涉及哪些组件

**例子**：要改guard.py，先查"皮肤机制"

```
皮肤机制（安全类概念）
═══════════════════════════════════════

一句话：8层内置守卫+2层附加守卫，每个信封都要过10道检

由10个零件组成：
  L1结构 → L2大小 → L3危险 → L4权限 → L5未授权 → L6元数据 → L7审计 → L8一致性
  L9路径闸门（附加） → L10贝叶斯（附加）

影响范围：L1-L8是BUILTIN_LAYERS不能改，L9-L10走extra_layers可改

去哪看源码：guard.py
```

**产出**：改代码前知道哪些能改、哪些不能碰。

---

#### 场景三：写文档/汇报时需要概念解释

**谁用**：写技术文档、写汇报、做培训材料的人

**怎么用**：
```python
from holoaeon.concept_anatomy import ConceptAnatomizer

# 拿到结构化数据，直接贴进文档
r = ConceptAnatomizer().anatomize("去幻觉")
print(r["anatomy"]["description"])  # 一句话解释
print(r["anatomy"]["components"])    # 组件清单
```

**产出**：结构化的概念解释数据，直接贴进文档/汇报/培训材料。

---

### 文字版设计原则

| 原则 | 说明 |
|------|------|
| **大白话** | "经络=相似的东西自动关联"，不写"自组织相似性类节点共振" |
| **一句话优先** | 先说"它是什么"，再说"靠什么实现"，最后说"去哪看" |
| **看得见的产出** | 每个场景都说清"拿到这个结果能干嘛" |
| **一条命令** | `python -m holoaeon.concept_anatomy 经络` 就够，其他入口是高级用法 |

---

## 第三部分：重设计方案

### 3.1 核心改变：文字解释模式

V19的解剖器输出是**JSON数据**（给程序看），V20增加**文字解释模式**（给人看）。

**新增函数**：`explain(concept) → str` — 返回大白话文字解释

**核心逻辑**：从CONCEPT_MAP取数据 → 格式化为可读文字 → 返回字符串

### 3.2 新增`explain()`函数

```python
def explain(concept: str = None) -> str:
    """大白话解释一个概念，返回可读文字。

    用法：python -c "from holoaeon.concept_anatomy import explain; print(explain('经络'))"
    或：python -m holoaeon.concept_anatomy 经络 --explain
    """
    if concept is None:
        concept = "经络"  # 默认演示

    entry = CONCEPT_MAP.get(concept)
    if not entry:
        lines = [f"「{concept}」不是内置概念。", "", "可用概念："]
        for i, name in enumerate(CONCEPT_MAP.keys(), 1):
            lines.append(f"  {i}. {name}")
        return "\n".join(lines)

    lines = [
        f"{concept}（{entry['dimension']}类概念）",
        "═" * 50,
        "",
        f"一句话：{entry['description']}",
        "",
        f"靠什么实现：{entry['mechanism']}",
        "",
        f"由{len(entry['components'])}个零件组成：",
    ]
    for i, comp in enumerate(entry["components"], 1):
        lines.append(f"  {i}. {comp}")

    lines.extend([
        "",
        f"怎么验证它在工作：{entry['verification']}",
        "",
        f"去哪看源码：{entry['source']}",
    ])

    return "\n".join(lines)
```

### 3.3 CLI增强：`--explain`参数

在`main()`函数中追加`--explain`处理：

```python
def main(argv: Optional[List[str]] = None) -> int:
    args = list(argv) if argv is not None else list(sys.argv[1:])

    # --explain 模式：大白话解释
    if "--explain" in args:
        args = [a for a in args if a != "--explain"]
        concept = args[0] if args else None
        print(explain(concept))
        return 0

    # 默认模式：JSON输出
    if not args:
        print(json.dumps({"available_concepts": list(CONCEPT_MAP.keys())},
                         ensure_ascii=False, indent=2))
        return 0
    concept = args[0]
    ca = ConceptAnatomizer()
    result = ca.anatomize(concept)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0
```

### 3.4 写导学手册（使用手册版，非技术手册）

**文件**：`docs/V20_概念解剖器_使用手册.md`

**内容设计**：
1. 这东西是干嘛的（一段话）
2. 三个场景（新人看代码/改代码前/写文档时）
3. 一条命令（`python -m holoaeon.concept_anatomy 经络 --explain`）
4. 看不懂的词查一下，五秒搞定
5. 附录：10个概念速查表（大白话版）

---

## 第四部分：落地场景文字设计

### 4.1 三个场景的完整文字输出

**场景一：新人看代码**

输入：`python -m holoaeon.concept_anatomy 经络 --explain`

输出：
```
经络（机制类概念）
═══════════════════════════════════════

一句话：相似的记忆/节点会自动关联，像共振一样

靠什么实现：topology_resonance.resonance_node

由8个零件组成：
  1. resonance_node
  2. mandala_fanout
  3. mobius_edge
  4. klein_convergence
  5. kalman_state
  6. bayesian_guard
  7. hilbert_project
  8. dissipation_measure

怎么验证它在工作：同一个关键词查两次，结果一模一样

去哪看源码：packs/topology_resonance_pack.py
```

**场景二：改代码前**

输入：`python -m holoaeon.concept_anatomy 皮肤机制 --explain`

输出：
```
皮肤机制（安全类概念）
═══════════════════════════════════════

一句话：8层内置守卫+2层附加守卫，每个信封都要过10道检

靠什么实现：guard L1-L8 + L9(path_gate) + L10(bayesian)

由10个零件组成：
  1. L1_structure
  2. L2_size
  3. L3_danger
  4. L4_permission
  5. L5_unauthorized
  6. L6_metadata
  7. L7_audit
  8. L8_consistency
  9. L9_product_path
  10. L10_bayesian

（前8层是BUILTIN_LAYERS不能改，后2层走extra_layers可改）

怎么验证它在工作：信封→Verdict（同信封→同判定）

去哪看源码：guard.py
```

**场景三：写文档时**

输入：
```python
from holoaeon.concept_anatomy import explain
print(explain("去幻觉"))
```

输出：
```
去幻觉（验证类概念）
═══════════════════════════════════════

一句话：用莱布尼茨PSR+张平Seb+赫布场，8步检查AI输出是否在编造

靠什么实现：dehallucination(Leibniz PSR + 张平Seb + 赫布场)

由8个零件组成：
  1. input
  2. seb_extract
  3. reality_anchor
  4. snapshot_vec
  5. leibniz_compare
  6. synonym_map
  7. verdict
  8. hebbian_update

怎么验证它在工作：同文本→同判定（确定性）

去哪看源码：dehallucination.py
```

---

## 第五部分：执行指令

### 步骤A：修改concept_anatomy.py

**文件**：`holoaeon/concept_anatomy.py`

**修改1**：在`main()`函数前追加`explain()`函数（第三部分3.2）

**修改2antiago：在`main()`函数中追加`--explain`处理（第三部分3.3）

**修改3**：文件末尾追加`__main__`守卫：
```python


if __name__ == "__main__":
    import sys as _sys
    _sys.exit(main())
```

### 步骤B：测试

```bash
# 1. explain()函数验证
cd F:/doubaowork/holoaeon && python -c "from holoaeon.concept_anatomy import explain; print(explain('经络'))"

# 2. --explain参数验证
python -m holoaeon.concept_anatomy 经络 --explain

# 3. 全概念explain验证
python -c "
from holoaeon.concept_anatomy import explain, CONCEPT_MAP
for c in CONCEPT_MAP:
    out = explain(c)
    assert '一句话' in out, f'{c} 缺一句话'
    assert len(out) > 100, f'{c} 输出太短'
    print(f'{c}: OK ({len(out)}字)')
"

# 4. selftest不受影响
python -m holoaeon.selftest

# 5. 原有功能回归
python -m unittest tests.test_v19_concept_anatomy -v
```

### 步骤C：写使用手册

**文件**：`docs/V20_概念解剖器_使用手册.md**

包含：
1. 这东西是干嘛的（一段话）
2. 三个场景（新人看代码/改代码前/写文档时）
3. 一条命令速查
4. 10个概念大白话速查表

---

## 第六部分：diff0保护声明

| 保护项 | 影响 |
|--------|------|
| VERSION | 不动 |
| DOC_VERSION | 不动（0.9.16） |
| EXTRA_PACK_ORDER | 不动（17） |
| diff0_hash | 不漂移 |

新增`explain()`函数不改变任何现有输出路径。

---

## 第七部分：回执JSON

```json
{
  "batch": "V20-CONCEPT-ANATOMY-REDESIGN-TEXT",
  "status": "DONE",
  "route": "先文字 → 后多模态(V21)",
  "new_function": "explain(concept) → str",
  "modified_files": [
    "holoaeon/concept_anatomy.py (+explain函数+--explain参数+__main__守卫)",
    "docs/V20_概念解剖器_使用手册.md (新建)"
  ],
  "seal": "潮起开门，潮落闭嘴"
}
```

---

## 第八部分：下一步预告

V20=文字版落地场景（本包）
V21=多模态版（SVG交互图+语音解说）

---

**封口**：潮起开门，潮落闭嘴。