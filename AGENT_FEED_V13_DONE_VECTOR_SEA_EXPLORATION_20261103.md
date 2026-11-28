# AGENT_FEED_V13_VECTOR_SEA_EXPLORATION — 向量海能源勘探平台

> **编号**：V13（接续 V12 管家操作系统引导模块）
> **日期**：2026-11-03 23:00
> **总监**：WorkBuddy 技术执行总监（四人组）
> **执行**：豆包程序员突击队
> **终审**：潘老师（碳基终审）
> **封口密语**：潮起开门，潮落闭嘴

---

## 第一部分：可行性论述

### 1.1 核心命题

潘老师的命题：大模型训练语料已涵盖碳基生命全部智慧数字化材料总和，但普通用户不知道向量海深处存在大量结构化的张量向量耦合体宝藏。需要建一个"勘探平台"，从PDF/多模态输入开始，打捞向量海中已处理的智慧，如同石油勘探。

### 1.2 技术可行性：完全可行

| 能力 | 现有基础 | 状态 |
|------|----------|------|
| OCR识别 | mineru CLI 4.0.12（GPU加速，standard+VLM，本地服务127.0.0.1:15980） | ✅ 全链路可用 |
| 文本向量化 | prehistoric_miner.py 的 TF-IDF（纯标准库，195篇已处理） | ✅ 已验证 |
| 向量海索引 | 617技能/18大类（raw_skill_list.txt） | ✅ 已索引 |
| 知识库 | 威德有你462项（ima-kb-backflow技能）+ 史前语料195篇 + GEMS 10条创意 | ✅ 已封存 |
| 余弦相似度 | IMA回灌时的纯Python余弦兜底（sqlite-vec缺失时降级） | ✅ 有先例 |
| 张量向量转换 | quartet_toolkit 14技能（希尔伯特投影/莫比乌斯/克莱因收敛） | ✅ 已验证 |
| 桥接 | frontend_adapter（stdin JSON→Kernel→stdout JSON） | ✅ 已有 |
| OS引导 | butler_os.py（V12投喂包，菜单式引导） | 📝 V12待执行 |

### 1.3 比喻映射

| 石油勘探 | 向量海勘探 | HoloAeon 实现 |
|----------|-----------|---------------|
| 地震勘探（取样） | OCR+TF-IDF取样快照 | mineru OCR + TF-IDF向量化 |
| 钻井（打捞） | 向量海余弦搜索打捞 | 余弦相似度匹配617技能+195篇语料 |
| 炼油（精炼） | 张量向量耦合体精炼 | quartet_toolkit张量转换 |
| 输油管道 | 桥接输出 | frontend_adapter JSON输出 |
| 储油罐 | 知识封存 | harvest/目录封存 |
| 勘探平台 | 勘探模块 | vector_sea_explorer.py |

### 1.4 张量向量耦合体定义

**张量向量耦合体**（Tensor-Vector Coupling Body, TVCB）是潘老师提出的核心概念——知识不是简单的文本，而是经过张量向量转换后的结构化表示：

```json
{
  "tvcb_id": "TVCB-XXXX",
  "source": "PDF文件名 / 技能名 / 对话ID",
  "modality": "text | image | table | video_frame | audio_transcript",
  "semantic_vector": {"tfidf_top20": [...], "dim": 195},
  "topic": {"primary": "holoaeon", "score": 0.85},
  "keywords": ["关键词1", "关键词2", ...],
  "idea_pattern": "模式描述",
  "reusable_points": ["可复用要点1", ...],
  "linked_skills": ["关联的向量海技能", ...],
  "linked_gems": ["关联的精选创意编号", ...],
  "tensor_transform": {"hilbert_dim": 40, "mobius_loop": true, "klein_root": 3},
  "energy_grade": "A | B | C（按匹配度分级）",
  "salvage_time": "2026-11-03T23:00"
}
```

### 1.5 多模态遍历穷举支持

| 输入类型 | OCR/转换 | 向量化 | 打捞 |
|----------|----------|--------|------|
| PDF文档 | mineru OCR | TF-IDF | 余弦搜索 |
| 纯文本 | 直接 | TF-IDF | 余弦搜索 |
| 图片 | mineru OCR | TF-IDF | 余弦搜索 |
| 表格 | mineru结构化提取 | 字段TF-IDF | 字段匹配 |
| 视频帧 | 帧提取→mineru OCR | 帧TF-IDF | 帧匹配 |
| 音频 | ASR转文字（外部） | TF-IDF | 余弦搜索 |

---

## 第二部分：架构设计

### 2.1 勘探平台架构

```
┌──────────────────────────────────────────────────────────┐
│              向量海能源勘探平台                            │
│         (vector_sea_explorer.py)                          │
├──────────────────────────────────────────────────────────┤
│                                                          │
│  ┌─────────┐    ┌─────────┐    ┌─────────┐    ┌───────┐│
│  │ 1. 输入  │───→│ 2. OCR  │───→│ 3. 取样  │───→│ 4.搜索 ││
│  │ 接收端   │    │ 识别端   │    │ 快照端   │    │ 打捞端 ││
│  │ PDF/图片 │    │ mineru  │    │ TF-IDF   │    │ 余弦  ││
│  │ 文字/表格│    │ /直通   │    │ 向量化   │    │ 匹配  ││
│  └─────────┘    └─────────┘    └─────────┘    └───┬───┘│
│                                                   │     │
│  ┌─────────┐    ┌─────────┐              ┌───────┘     │
│  │ 7. 封存  │←───│ 6. 输出  │←───┌────────┘             │
│  │ 储油罐   │    │ 管道端   │    │                      │
│  │ harvest/ │    │ TVCB    │←───│ 5. 精炼              │
│  │          │    │ JSON    │    │ 张量转换              │
│  └─────────┘    └─────────┘    │ quartet_toolkit       │
│                                └──────────────────────┘│
├──────────────────────────────────────────────────────────┤
│              向量海（石油矿藏）                            │
│  ┌──────────┬──────────┬──────────┬──────────┐          │
│  │ 617技能  │ 195篇    │ 10条GEMS │ 462项    │          │
│  │ 18大类   │ 史前语料 │ 精选创意 │ 威德有你 │          │
│  └──────────┴──────────┴──────────┴──────────┘          │
└──────────────────────────────────────────────────────────┘
```

### 2.2 新增文件清单

| 文件 | 类型 | 功能 |
|------|------|------|
| holoaeon/vector_sea_explorer.py | 新建 | 勘探平台主模块 |
| holoaeon/packs/vector_sea_pack.py | 新建 | 向量海扩展包（第14扩展包） |
| holoaeon/packs/__init__.py | 修改 | 注册第14扩展包 |
| holoaeon/spec.py | 修改 | DOC_VERSION 0.9.12→0.9.13 |
| holoaeon/butler_os.py | 修改 | 菜单追加"向量海勘探"选项 |

### 2.3 vector_sea_explorer.py 设计

```python
# holoaeon/vector_sea_explorer.py — 向量海能源勘探平台
#
# 七阶段流水线：
#   1. input    — 接收PDF/图片/文字/表格路径
#   2. ocr      — mineru OCR识别（文字直通）
#   3. snapshot — TF-IDF取样快照（向量化）
#   4. search   — 向量海余弦搜索（匹配617技能+195篇语料+GEMS）
#   5. refine   — 张量向量耦合体精炼（quartet_toolkit张量转换）
#   6. output   — TVCB JSON输出
#   7. salvage  — 封存到harvest/储油罐
#
# 纯标准库核心，mineru为外部可选依赖（缺失时降级为纯文本直通）
```

### 2.4 vector_sea_pack.py 设计

```python
# holoaeon/packs/vector_sea_pack.py — 向量海勘探扩展包
#
# 第14扩展包（EXTRA_PACK_ORDER 13→14）
# 5技能 / 3角色 / 1工作流
#
# 技能：
#   ocr_snapshot      — OCR取样快照（调用mineru或纯文本直通）
#   vector_match      — 向量海余弦搜索匹配
#   tensor_coupling   — 张量向量耦合体精炼
#   wisdom_salvage    — 智慧打捞封存
#   multi_modal_scan  — 多模态遍历穷举
#
# 角色：
#   explorer   — 勘探师（取样+搜索）
#   driller    — 钻井工（打捞+精炼）
#   refiner    — 炼油师（耦合+输出）
#
# 工作流：
#   explore_drill_refine — 勘探→钻井→精炼→输出→封存
```

### 2.5 diff0 保护策略

| 保护项 | 规则 |
|--------|------|
| BUILTIN_LAYERS | L1-L8 不改 |
| VERSION | "0.9.1" 冻结 |
| layers | =8 不改 |
| PACK_ORDER | 9 不动（25agents/47skills不变） |
| graph.py / scheduler.py / hypervector.py / kernel.py | 不碰 |
| EXTRA_PACK_ORDER | 13→14（下界检查 ≥7，不破坏） |
| DOC_VERSION | 0.9.12→0.9.13（不参与diff0） |

---

## 第三部分：给豆包的执行指令（一键复制粘贴）

### 3.0 前置确认

```bash
cd F:/doubaowork/holoaeon
git rev-parse HEAD                    # 确认当前HEAD
python -m holoaeon.selftest           # 确认 25/25 PASS
grep '^VERSION' holoaeon/spec.py      # 确认 = "0.9.1"
grep '^DOC_VERSION' holoaeon/spec.py  # 确认 = "0.9.12"（V12执行后）
```

### 3.1 步骤A：新建 vector_sea_pack.py（向量海扩展包）

**文件**：`holoaeon/packs/vector_sea_pack.py`

**要求**：
- 纯标准库，零依赖（mineru为外部可选，缺失时降级）
- 继承 DomainPack 基类
- 5技能 / 3角色 / 1工作流
- key = "vector_sea"

**核心实现要点**：

```python
import math
import json
import os
from collections import Counter
from typing import Any, Dict, List, Optional, Tuple

class VectorSeaPack(DomainPack):
    key = "vector_sea"
    name = "向量海能源勘探包"
    
    SKILLS = [
        {"name": "ocr_snapshot", "desc": "OCR取样快照"},
        {"name": "vector_match", "desc": "向量海余弦搜索"},
        {"name": "tensor_coupling", "desc": "张量向量耦合体精炼"},
        {"name": "wisdom_salvage", "desc": "智慧打捞封存"},
        {"name": "multi_modal_scan", "desc": "多模态遍历穷举"},
    ]
    
    ROLES = [
        {"name": "explorer", "desc": "勘探师"},
        {"name": "driller", "desc": "钻井工"},
        {"name": "refiner", "desc": "炼油师"},
    ]
    
    WORKFLOWS = [
        {"name": "explore_drill_refine", 
         "steps": "input→ocr→snapshot→search→refine→output→salvage"},
    ]
```

### 3.2 步骤B：核心算法实现

**TF-IDF取样快照**（内联，纯标准库）：
```python
def _tfidf_snapshot(self, text: str, top_k: int = 20) -> dict:
    """TF-IDF取样快照：文本→关键词向量
    
    中文分词：2-4字n-gram + 英文单词匹配
    纯标准库，无外部依赖
    """
    # 1. 分词（n-gram + 英文）
    tokens = self._tokenize(text)
    # 2. 词频统计
    tf = Counter(tokens)
    # 3. IDF（用内置文档频率表，或从向量海加载）
    # 4. TF-IDF计算
    # 5. 取top_k关键词
    return {"tokens": tokens, "tfidf_top": top_k_list, "dim": len(tokens)}
```

**余弦搜索匹配**（内联，纯标准库）：
```python
def _cosine_search(self, query_vector: dict, sea_index: list, top_n: int = 10) -> list:
    """向量海余弦搜索：query_vector vs 向量海索引
    
    sea_index: 向量海中的已向量化条目列表
    返回: 按余弦相似度排序的top_n匹配
    纯Python余弦相似度，sqlite-vec缺失时的降级兜底
    """
    results = []
    for item in sea_index:
        sim = self._cosine_sim(query_vector, item["vector"])
        results.append({"item": item, "similarity": sim})
    results.sort(key=lambda x: x["similarity"], reverse=True)
    return results[:top_n]

def _cosine_sim(self, v1: dict, v2: dict) -> float:
    """纯Python余弦相似度"""
    common = set(v1.keys()) & set(v2.keys())
    if not common:
        return 0.0
    dot = sum(v1[k] * v2[k] for k in common)
    norm1 = math.sqrt(sum(v**2 for v in v1.values()))
    norm2 = math.sqrt(sum(v**2 for v in v2.values()))
    if norm1 == 0 or norm2 == 0:
        return 0.0
    return dot / (norm1 * norm2)
```

**张量向量耦合体精炼**：
```python
def _refine_tvcb(self, snapshot: dict, matches: list) -> dict:
    """把取样快照+搜索匹配精炼成张量向量耦合体(TVCB)
    
    TVCB = 语义向量 + 主题 + 关键词 + 创意模式 + 可复用要点 + 关联技能 + 张量变换
    """
    # 能量分级：A(匹配度≥0.7) B(0.4-0.7) C(<0.4)
    best_sim = matches[0]["similarity"] if matches else 0
    grade = "A" if best_sim >= 0.7 else ("B" if best_sim >= 0.4 else "C")
    
    return {
        "tvcb_id": f"TVCB-{hash(snapshot['text'][:50]) & 0xFFFFFFFF:08X}",
        "semantic_vector": snapshot["tfidf_top"],
        "topic": self._classify_topic(snapshot["tfidf_top"]),
        "keywords": [m["item"].get("name", "") for m in matches[:5]],
        "idea_pattern": " + ".join(snapshot["tfidf_top"][:5]),
        "reusable_points": self._extract_reusable(matches),
        "linked_skills": [m["item"].get("skill", "") for m in matches if m["similarity"] > 0.3],
        "energy_grade": grade,
        "best_similarity": best_sim,
    }
```

### 3.3 步骤C：新建 vector_sea_explorer.py（勘探平台主模块）

**文件**：`holoaeon/vector_sea_explorer.py`

**要求**：
- 纯标准库核心
- mineru为外部可选依赖（缺失时降级为纯文本直通）
- 七阶段流水线：input→ocr→snapshot→search→refine→output→salvage
- 支持PDF/图片/文字/表格输入
- 输出TVCB JSON到harvest/

**主入口设计**：
```python
def explore(input_path: str, sea_index_path: str = None) -> dict:
    """勘探主入口
    
    Args:
        input_path: PDF/图片/文字文件路径
        sea_index_path: 向量海索引路径（默认用内置索引）
    
    Returns:
        TVCB JSON（张量向量耦合体）
    """
    # 1. 输入接收
    raw_input = _receive(input_path)
    # 2. OCR识别（mineru或直通）
    text = _ocr(raw_input)
    # 3. TF-IDF取样快照
    snapshot = _snapshot(text)
    # 4. 向量海余弦搜索
    matches = _search(snapshot, sea_index_path)
    # 5. 张量向量耦合体精炼
    tvcb = _refine(snapshot, matches)
    # 6. 输出
    _output(tvcb)
    # 7. 封存
    _salvage(tvcb)
    return tvcb

def main():
    """CLI入口：python -m holoaeon.vector_sea_explorer <文件路径>"""
    import sys
    if len(sys.argv) < 2:
        print("用法: python -m holoaeon.vector_sea_explorer <PDF/图片/文本路径>")
        return 1
    result = explore(sys.argv[1])
    print(json.dumps(result, ensure_ascii=False, indent=2))
```

### 3.4 步骤D：注册第14扩展包

**文件**：`holoaeon/packs/__init__.py`

```python
# 在 import 区追加：
from .vector_sea_pack import VectorSeaPack

# 在 EXTRA_PACK_REGISTRY 追加：
VectorSeaPack.key: VectorSeaPack,

# 在 EXTRA_PACK_ORDER 追加 "vector_sea"：
# 13→14
EXTRA_PACK_ORDER: List[str] = [..., "quartet_director", "vector_sea"]
```

### 3.5 步骤E：butler_os菜单追加 + 命令注册 + 文档升级

**butler_os.py** 追加菜单项：
```python
# 菜单追加：
#  [8] 向量海勘探（PDF/文档→打捞智慧）
#     → 调用 vector_sea_explorer.explore(文件路径)
```

**pyproject.toml** 追加：
```toml
holoaeon-explore = "holoaeon.vector_sea_explorer:main"
```

**spec.py** DOC_VERSION 0.9.12→0.9.13

### 3.6 步骤F：向量海索引加载器

**文件**：`holoaeon/vector_sea_index.py`（新建，可选）

**功能**：从向量海索引文件加载已向量化的条目，供勘探平台搜索

```python
def load_sea_index(index_path: str = None) -> list:
    """加载向量海索引
    
    数据源（优先级）：
    1. 向量海617技能（raw_skill_list.txt → 按技能名向量化）
    2. 史前语料195篇（tfidf_vectors.json）
    3. GEMS 10条精选创意（GEMS.md → 关键词向量化）
    4. 威德有你462项（ima-kb-backflow → 标题向量化）
    
    返回: [{"name": ..., "vector": {token: tfidf}, "type": ...}, ...]
    """
```

### 3.7 验证清单

```bash
cd F:/doubaowork/holoaeon

# 1. selftest
python -m holoaeon.selftest
# 期望：25/25 PASS

# 2. VERSION 冻结
grep '^VERSION' holoaeon/spec.py
# 期望：VERSION = "0.9.1"

# 3. DOC_VERSION
grep '^DOC_VERSION' holoaeon/spec.py
# 期望：DOC_VERSION = "0.9.13"

# 4. EXTRA_PACK_ORDER
python -c "from holoaeon.packs import EXTRA_PACK_ORDER; print(len(EXTRA_PACK_ORDER))"
# 期望：14

# 5. 向量海扩展包
python -c "from holoaeon.packs import get_extra_pack; p=get_extra_pack('vector_sea'); print(f'skills={len(p.SKILLS)}')"
# 期望：skills=5

# 6. 勘探平台
python -c "from holoaeon.vector_sea_explorer import explore; print('Explorer OK')"
# 期望：Explorer OK

# 7. 纯文本勘探测试（不需要mineru）
python -c "
from holoaeon.vector_sea_explorer import explore
result = explore.__wrapped__ if hasattr(explore, '__wrapped__') else explore
# 先测纯文本模式（不调mineru）
from holoaeon.packs.vector_sea_pack import VectorSeaPack
p = VectorSeaPack()
snapshot = p._tfidf_snapshot('人工智能多智能体系统架构设计')
print(f'snapshot tokens: {len(snapshot[\"tokens\"])}')
print(f'tfidf top: {snapshot[\"tfidf_top\"][:5]}')
"
# 期望：正常输出取样快照

# 8. 余弦相似度测试
python -c "
from holoaeon.packs.vector_sea_pack import VectorSeaPack
p = VectorSeaPack()
v1 = {'ai': 0.5, 'agent': 0.3, 'system': 0.2}
v2 = {'ai': 0.4, 'agent': 0.5, 'design': 0.1}
sim = p._cosine_sim(v1, v2)
print(f'cosine_sim: {sim:.3f}')
"
# 期望：cosine_sim: 0.xxx（正数）
```

### 3.8 回执格式

```json
{
  "batch": "V13-VECTOR-SEA-EXPLORATION",
  "status": "DONE",
  "steps_completed": ["A", "B", "C", "D", "E", "F"],
  "selftest": "25/25 PASS",
  "VERSION": "0.9.1",
  "DOC_VERSION": "0.9.13",
  "EXTRA_PACK_ORDER": 14,
  "new_files": [
    "holoaeon/vector_sea_explorer.py",
    "holoaeon/vector_sea_index.py",
    "holoaeon/packs/vector_sea_pack.py"
  ],
  "modified_files": [
    "holoaeon/packs/__init__.py",
    "holoaeon/spec.py",
    "holoaeon/butler_os.py",
    "pyproject.toml"
  ],
  "explorer_skills": 5,
  "explorer_roles": 3,
  "pipeline_stages": 7,
  "modalities": ["pdf", "text", "image", "table"],
  "tvcb_format": "JSON with semantic_vector+topic+keywords+idea_pattern+reusable_points+linked_skills+energy_grade",
  "seal": "潮起开门，潮落闭嘴"
}
```

---

## 附录：升级纪律

1. **小步慢走**：A→验证→B→验证→C→验证→D→验证→E→验证→F
2. **每步验证**：selftest 25/25 PASS + diff0 不漂
3. **不碰红线**：BUILTIN_LAYERS / VERSION / layers=8 / PACK_ORDER / graph.py / scheduler.py / hypervector.py / kernel.py submit
4. **工程维度不变**：25agents / 47skills / 9packs（EXTRA_PACK_ORDER 13→14不影响G15断言）
5. **mineru可选**：核心流程纯标准库，mineru缺失时降级为纯文本直通
6. **封口密语**：潮起开门，潮落闭嘴

---

## 附录B：与HoloAeon全息体系的对应

```
躯体    = butler_os.py（V12 管家OS引导模块）
灵魂    = 张量向量转换（quartet_toolkit 14技能 / V12 quartet_director_pack）
经络    = 自组织相似性类节点共振（topology_resonance_pack resonance_node）
心跳    = Scheduler（tick=500ms adaptive）
细胞骨架 = Kernel（生命周期/装配/恢复）
皮肤    = Guard L1-L10（守卫/策略边界）
经络    = Bus（发布/订阅/路由）
赫布场  = AdaptiveGraph（协作图）
语义通信 = Envelope + Skill manifest
城邦    = 城邦九层词汇表（V11 投喂包）
勘探平台 = vector_sea_explorer.py（V13 本投喂包）← 新增
向量海  = 617技能+195篇语料+10条GEMS+462项威德有你（石油矿藏）
```

---

**投喂包结束。豆包收到后按第三部分执行，每步完成跑 selftest，最终产出回执 JSON。**

**潮起开门，潮落闭嘴。**
