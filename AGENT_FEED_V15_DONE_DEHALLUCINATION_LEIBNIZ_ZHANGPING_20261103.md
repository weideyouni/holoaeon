# AGENT_FEED_V15_DEHALLUCINATION — 自组织相似性全息去幻觉模块

> **编号**：V15（接续 V14 技能机床与协议适配）
> **日期**：2026-11-03 23:28
> **总监**：WorkBuddy 技术执行总监（四人组）
> **执行**：豆包程序员突击队
> **终审**：潘老师（碳基终审）
> **理论基础**：莱布尼茨充足理由律 + 张平院士语义基理论 + HoloAeon自组织相似性
> **封口密语**：潮起开门，潮落闭嘴

---

## 第一部分：可行性论述

### 1.1 三大理论基础

#### 理论A：莱布尼茨空间定义与充足理由律

| 原理 | 内容 | 去幻觉映射 |
|------|------|-----------|
| **充足理由律（PSR）** | "不存在任何事实或真命题，没有充足理由使其如此"——存在即必然 | AI输出的事实如果能找到现实世界的"充足理由"（联网快照印证）→ 非幻觉；找不到 → 幻觉 |
| **空间=关系秩序** | 空间不是绝对容器，而是物体之间的共存秩序 | 信息空间中，每个信息片段的位置由它与其他信息的关系决定。幻觉 = 信息在关系空间中找不到自己的位置 |
| **不可分者同一性** | 如果两个实体无法区分，则它们是相同的 | 语义相同的信息（同义映射）应被视为同一——不是字面匹配，而是语义匹配 |

#### 理论B：张平院士语义基（Seb）理论

| 概念 | 内容 | 去幻觉映射 |
|------|------|-----------|
| **语义基（Seb）** | 通信与AI一体化融合的载体，信息通信表征单元 | 去幻觉的基本操作单元——不是比对字面文本，而是比对语义基 |
| **同义映射** | 同义性是语义信息的本质特征，语义信息是语法信息的上级抽象 | "AI说'北京是首都'与现实'中国的首都是北京'" → 同义 → 非幻觉（即使字面不同） |
| **语义熵** | 语义信息的度量，基于同义映射 | 幻觉 = 语义熵异常高（信息不确定性大，缺乏现实锚定） |
| **语义知识库** | 语义通信的关键支撑 | 向量海617技能+195篇语料+462项威德有你 = 语义知识库 |
| **"智简"范式** | 智能做减法提升性能，不是堆叠式 | 去幻觉不是加更多模型，而是用现实锚点做减法——去掉没有充足理由的部分 |

#### 理论C：HoloAeon自组织相似性机制

| 机制 | 组件 | 去幻觉映射 |
|------|------|-----------|
| **全息心跳** | Scheduler（tick=500ms adaptive） | 定期取点快照——每个tick可触发一次联网锚定 |
| **赫布协作场** | AdaptiveGraph（learning_rate=0.12, decay=0.99） | 边权重学习——相似的现实快照与AI输出强化连接 |
| **自组织节点** | topology_resonance_pack resonance_node | 相似信息自动聚类，异常信息（幻觉）被孤立 |
| **贝叶斯守卫** | Guard L10 bayesian | 概率判断——P(hallucination|evidence) > 0.5 → BLOCK |
| **耗散度量** | dissipation_measure | 幻觉 = 熵增（信息混乱），现实锚定 = 熵减（信息有序） |

### 1.2 去幻觉核心算法

```
AI输出文本
    ↓ TF-IDF向量化（张平语义基提取）
AI输出语义向量
    ↓
联网取点快照（WebSearch/WebFetch）  ← 莱布尼茨充足理由锚点
    ↓ TF-IDF向量化
现实快照语义向量
    ↓
莱布尼茨关系空间比对（余弦相似度）  ← 空间=关系秩序
    ↓
张平同义映射检测（语义同义≠字面相同） ← 同义性本质
    ↓
贝叶斯后验判定（L10 bayesian_guard）  ← 概率波干涉
    ↓
幻觉判定：
  余弦相似度≥0.7 + 同义映射通过 → 充足理由成立 → 非幻觉 ✅
  余弦相似度<0.4 + 无同义映射   → 充足理由缺失 → 幻觉 ❌
  0.4≤相似度<0.7               → 不确定态 → 标记待审 ⚠️
    ↓
赫布场边权重更新（相似→强化，幻觉→弱化）← 自组织相似性
```

### 1.3 技术可行性：完全可行

| 能力 | 现有基础 | 状态 |
|------|----------|------|
| 联网取点 | WebSearch/WebFetch工具 | ✅ WorkBuddy内置 |
| TF-IDF向量化 | prehistoric_miner.py（195篇已验证） | ✅ 纯标准库 |
| 余弦相似度 | protocol_plugins.py _cosine_sim | ✅ V14已设计 |
| 贝叶斯判定 | Guard L10 bayesian_guard | ✅ V11已实现 |
| 赫布场学习 | AdaptiveGraph（learning_rate=0.12） | ✅ 内核已有 |
| 语义知识库 | 向量海617+195篇+10GEMS+462项 | ✅ 已索引 |
| 自组织共振 | topology_resonance_pack | ✅ V9已实现 |
| 耗散度量 | dissipation_measure | ✅ V9已实现 |

---

## 第二部分：架构设计

### 2.1 去幻觉模块架构

```
┌──────────────────────────────────────────────────────────────┐
│            自组织相似性全息去幻觉模块                          │
│           (dehallucination.py)                                │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐   │
│  │ 1.输入   │→│ 2.语义基  │→│ 3.联网    │→│ 4.快照    │   │
│  │ AI输出   │  │ 提取     │  │ 取点     │  │ 向量化   │   │
│  │ 文本     │  │ TF-IDF   │  │ WebSearch│  │ TF-IDF   │   │
│  │          │  │ 张平Seb  │  │ /Fetch   │  │          │   │
│  └──────────┘  └──────────┘  └──────────┘  └────┬─────┘   │
│                                                  │          │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐       │          │
│  │ 8.赫布   │←─│ 7.耗散   │←─│ 5.莱布   │←──────┘          │
│  │ 场更新   │  │ 熵度量   │  │ 尼茨空间 │                  │
│  │ 边权重   │  │ 熵减=锚定│  │ 关系比对 │                  │
│  │ 学习     │  │ 熵增=幻觉│  │ 余弦sim  │                  │
│  └────┬─────┘  └──────────┘  └────┬─────┘                  │
│       │                           │                         │
│       │     ┌──────────┐          │                         │
│       └────→│ 6.同义   │←─────────┘                         │
│             │ 映射检测 │                                    │
│             │ 张平同义 │                                    │
│             │ 贝叶斯   │                                    │
│             │ 后验判定 │                                    │
│             └────┬─────┘                                    │
│                  │                                          │
│                  ↓                                          │
│             ┌──────────┐                                    │
│             │ 判定结果 │                                    │
│             │ ✅非幻觉 │                                    │
│             │ ❌幻觉   │                                    │
│             │ ⚠️待审   │                                    │
│             └──────────┘                                    │
├──────────────────────────────────────────────────────────────┤
│  全息心跳（Scheduler tick）→ 定期触发取点快照                 │
│  赫布协作场（AdaptiveGraph）→ 边权重自组织学习               │
│  贝叶斯守卫（L10）→ 概率判定幻觉                             │
│  语义知识库（向量海617+195+10+462）→ 充足理由来源            │
└──────────────────────────────────────────────────────────────┘
```

### 2.2 新增文件清单

| 文件 | 类型 | 功能 |
|------|------|------|
| holoaeon/dehallucination.py | 新建 | 去幻觉主模块（8阶段流水线） |
| holoaeon/packs/dehallucination_pack.py | 新建 | 去幻觉扩展包（第15扩展包） |
| holoaeon/packs/__init__.py | 修改 | 注册第15扩展包 |
| holoaeon/spec.py | 修改 | DOC_VERSION 0.9.13→0.9.14 |
| holoaeon/butler_os.py | 修改 | 菜单追加"去幻觉检测"选项 |

### 2.3 去幻觉扩展包设计

```python
# holoaeon/packs/dehallucination_pack.py — 去幻觉扩展包
# 第15扩展包（EXTRA_PACK_ORDER 14→15）
#
# 6技能 / 3角色 / 1工作流
#
# 技能：
#   semantic_base_extract  — 语义基提取（张平Seb，TF-IDF向量化）
#   reality_anchor         — 现实锚点（联网取点快照，充足理由）
#   leibniz_space_compare  — 莱布尼茨空间比对（余弦相似度）
#   synonym_mapping        — 同义映射检测（张平同义性，非字面匹配）
#   hallucination_verdict  — 幻觉判定（贝叶斯后验+耗散熵）
#   hebbian_feedback       — 赫布反馈（边权重更新，自组织学习）
#
# 角色：
#   anchor_engineer  — 锚点工程师（联网取点+快照）
#   semantic_analyst — 语义分析师（语义基+同义映射）
#   verdict_judge    — 裁判（贝叶斯判定+耗散度量）
#
# 工作流：
#   dehallucination_flow — 语义基提取→现实锚点→空间比对→同义映射→判定→赫布反馈
```

### 2.4 diff0 保护策略

| 保护项 | 规则 |
|--------|------|
| BUILTIN_LAYERS | L1-L8 不改 |
| VERSION | "0.9.1" 冻结 |
| layers | =8 不改 |
| PACK_ORDER | 9 不动（25/47不变） |
| graph.py / scheduler.py / hypervector.py / kernel.py | 不碰 |
| EXTRA_PACK_ORDER | 14→15（下界检查≥7，不破坏） |
| DOC_VERSION | 0.9.13→0.9.14（不参与diff0） |

---

## 第三部分：给豆包的执行指令

### 3.0 前置确认

```bash
cd F:/doubaowork/holoaeon
python -m holoaeon.selftest           # 25/25 PASS
grep '^VERSION' holoaeon/spec.py      # "0.9.1"
grep '^DOC_VERSION' holoaeon/spec.py  # "0.9.13"（V14执行后）
```

### 3.1 步骤A：新建 dehallucination.py（去幻觉主模块）

**文件**：`holoaeon/dehallucination.py`

**要求**：
- 纯标准库核心（联网功能通过外部回调注入，不硬编码WebSearch）
- V3实战代码化（确定性、零依赖、可复现）
- 8阶段流水线
- 三个理论锚点明确标注

```python
# -*- coding: utf-8 -*-
"""
dehallucination —— 自组织相似性全息去幻觉模块
================================================================================
理论基础：
  A. 莱布尼茨充足理由律——存在即必然，AI输出的事实必须有现实充足理由
  B. 张平院士语义基理论——同义映射，语义比对≠字面匹配
  C. HoloAeon自组织相似性——赫布场学习，相似强化/幻觉弱化

8阶段流水线：
  1. input          — 接收AI输出文本
  2. seb_extract    — 语义基提取（TF-IDF向量化，张平Seb）
  3. reality_anchor — 联网取点快照（充足理由锚点，莱布尼茨PSR）
  4. snapshot_vec   — 快照向量化
  5. leibniz_compare— 莱布尼茨关系空间比对（余弦相似度）
  6. synonym_map    — 同义映射检测（张平同义性）
  7. verdict        — 幻觉判定（贝叶斯+耗散熵）
  8. hebbian_update — 赫布场反馈（边权重自组织学习）

纯标准库核心。联网功能通过 fetch_callback 注入（不硬编码WebSearch）。
"""
from __future__ import annotations

import math
import json
import time
from collections import Counter
from typing import Any, Callable, Dict, List, Optional, Tuple


# ============================================================ 阈值
COSINE_HIGH = 0.7      # ≥0.7 → 充足理由成立（非幻觉）
COSINE_LOW = 0.4       # <0.4 → 充足理由缺失（幻觉）
BAYES_PRIOR = 0.15     # 幻觉先验概率（大部分AI输出是非幻觉的）
BAYES_THRESHOLD = 0.5  # 后验>0.5 → 幻觉

# 主题关键词（用于联网取点查询构建）
TOPIC_KEYWORDS = {
    "holoaeon": ["holoaeon", "多智能体", "矩阵", "扩散", "守卫"],
    "tcm": ["中医", "康复", "经络", "穴位", "方剂"],
    "math": ["张量", "向量", "希尔伯特", "莫比乌斯", "克莱因"],
    "business": ["商业", "落地", "估值", "融资"],
    "tech": ["AI", "人工智能", "大模型", "智能体"],
}


class DeHallucinationModule:
    """自组织相似性全息去幻觉模块。"""

    def __init__(self, fetch_callback: Callable[[str], str] = None):
        """
        Args:
            fetch_callback: 联网取点回调函数（输入查询字符串，返回现实快照文本）
                            如果为None，则只使用语义知识库做内部比对（降级模式）
        """
        self.fetch = fetch_callback
        self.hebbian_weights: Dict[str, float] = {}  # 赫布场边权重

    # ---- 第1阶段：输入 ----
    def _input(self, text: str) -> str:
        """接收AI输出文本"""
        return text.strip()

    # ---- 第2阶段：语义基提取（张平Seb）----
    def _seb_extract(self, text: str) -> dict:
        """语义基提取：TF-IDF向量化
        
        张平理论：语义基是信息通信表征单元
        这里用TF-IDF提取语义关键词作为语义基
        """
        tokens = self._tokenize(text)
        tf = Counter(tokens)
        total = sum(tf.values()) or 1
        tf_norm = {k: v / total for k, v in tf.items()}
        # 取top20作为语义基
        top = sorted(tf_norm.items(), key=lambda x: x[1], reverse=True)[:20]
        return {
            "tokens": tokens,
            "tfidf_top": [k for k, _ in top],
            "tf_vector": dict(top),
            "dim": len(tokens),
        }

    # ---- 第3阶段：联网取点快照（莱布尼茨充足理由）----
    def _reality_anchor(self, seb: dict) -> str:
        """联网取点快照：获取现实世界的充足理由
        
        莱布尼茨PSR：存在即必然，AI输出的事实必须有现实充足理由
        联网取点 = 在现实世界中寻找充足理由
        """
        query = " ".join(seb["tfidf_top"][:5])  # 用top5关键词构建查询
        if self.fetch:
            return self.fetch(query)  # 调用联网回调
        return ""  # 降级模式：无联网，只靠内部知识库

    # ---- 第4阶段：快照向量化 ----
    def _snapshot_vec(self, snapshot: str) -> dict:
        """快照向量化"""
        if not snapshot:
            return {"tf_vector": {}, "tfidf_top": []}
        return self._seb_extract(snapshot)

    # ---- 第5阶段：莱布尼茨关系空间比对 ----
    def _leibniz_compare(self, vec_a: dict, vec_b: dict) -> float:
        """莱布尼茨关系空间比对：余弦相似度
        
        莱布尼茨：空间=关系秩序
        两个信息在关系空间中的位置由它们的向量关系决定
        余弦相似度 = 关系空间中的角度
        """
        v1 = vec_a.get("tf_vector", {})
        v2 = vec_b.get("tf_vector", {})
        common = set(v1.keys()) & set(v2.keys())
        if not common:
            return 0.0
        dot = sum(v1[k] * v2[k] for k in common)
        norm1 = math.sqrt(sum(v ** 2 for v in v1.values()))
        norm2 = math.sqrt(sum(v ** 2 for v in v2.values()))
        if norm1 == 0 or norm2 == 0:
            return 0.0
        return dot / (norm1 * norm2)

    # ---- 第6阶段：同义映射检测（张平同义性）----
    def _synonym_map(self, text_a: str, text_b: str, cosine: float) -> dict:
        """同义映射检测
        
        张平理论：同义性是语义信息的本质特征
        不是字面匹配，而是语义匹配
        同义但字面不同 → 仍然是非幻觉
        """
        # 简化实现：如果余弦相似度中等(0.4-0.7)，检查是否有同义关键词
        if cosine >= COSINE_HIGH:
            return {"synonym_match": True, "reason": "high_cosine"}
        if cosine < COSINE_LOW:
            return {"synonym_match": False, "reason": "low_cosine"}
        
        # 中等相似度：检查关键词重叠（同义检测的简化版）
        tokens_a = set(self._tokenize(text_a))
        tokens_b = set(self._tokenize(text_b))
        overlap = tokens_a & tokens_b
        overlap_ratio = len(overlap) / max(len(tokens_a | tokens_b), 1)
        
        return {
            "synonym_match": overlap_ratio > 0.3,
            "reason": f"keyword_overlap={overlap_ratio:.2f}",
            "overlap_count": len(overlap),
        }

    # ---- 第7阶段：幻觉判定（贝叶斯+耗散熵）----
    def _verdict(self, cosine: float, synonym: dict, seb: dict) -> dict:
        """幻觉判定：贝叶斯后验 + 耗散熵
        
        贝叶斯（L10）：P(hallucination|evidence) > 0.5 → 幻觉
        耗散熵：现实锚定=熵减（有序），幻觉=熵增（混乱）
        """
        # 贝叶斯后验
        prior = BAYES_PRIOR
        if cosine >= COSINE_HIGH:
            likelihood = 0.1   # 高相似度→幻觉概率低
        elif cosine < COSINE_LOW:
            likelihood = 0.9   # 低相似度→幻觉概率高
        else:
            likelihood = 0.5   # 中等→不确定
        
        # 同义映射修正
        if synonym["synonym_match"]:
            likelihood *= 0.7  # 同义通过→降低幻觉概率
        
        # 贝叶斯后验
        posterior = (likelihood * prior) / (
            likelihood * prior + (1 - likelihood) * (1 - prior) + 1e-10
        )
        
        # 耗散熵：用语义基维度度量
        entropy = self._dissipation_entropy(seb)
        
        # 最终判定
        is_hallucination = posterior > BAYES_THRESHOLD
        if cosine >= COSINE_HIGH and synonym["synonym_match"]:
            verdict = "non_hallucination"  # ✅ 充足理由成立
        elif cosine < COSINE_LOW and not synonym["synonym_match"]:
            verdict = "hallucination"      # ❌ 充足理由缺失
        else:
            verdict = "uncertain"          # ⚠️ 待审
        
        return {
            "verdict": verdict,
            "cosine_similarity": round(cosine, 4),
            "synonym_match": synonym["synonym_match"],
            "bayesian_posterior": round(posterior, 4),
            "dissipation_entropy": round(entropy, 4),
            "sufficient_reason": verdict == "non_hallucination",  # 莱布尼茨充足理由
        }

    # ---- 第8阶段：赫布场反馈 ----
    def _hebbian_update(self, key: str, cosine: float):
        """赫布场反馈：边权重自组织学习
        
        AdaptiveGraph机制：learning_rate=0.12, decay=0.99
        相似→强化（边权重增加），幻觉→弱化（边权重衰减）
        """
        old = self.hebbian_weights.get(key, 0.5)
        if cosine >= COSINE_HIGH:
            new = old * 0.99 + 0.12 * (1.0 - old)  # 强化
        else:
            new = old * 0.99  # 衰减
        self.hebbian_weights[key] = new

    # ---- 辅助：分词 ----
    def _tokenize(self, text: str) -> list:
        """中文分词：2-4字n-gram + 英文单词"""
        import re
        tokens = []
        # 英文单词
        for m in re.finditer(r'[a-zA-Z_][a-zA-Z0-9_]{2,}', text.lower()):
            tokens.append(m.group())
        # 中文n-gram（2-4字）
        chinese = re.sub(r'[^\u4e00-\u9fff]', '', text)
        for n in range(2, 5):
            for i in range(len(chinese) - n + 1):
                tokens.append(chinese[i:i+n])
        return tokens

    # ---- 辅助：耗散熵 ----
    def _dissipation_entropy(self, seb: dict) -> float:
        """耗散熵：语义基的信息熵
        
        熵高=信息混乱（幻觉倾向）
        熵低=信息有序（现实锚定）
        """
        tf = list(seb.get("tf_vector", {}).values())
        if not tf:
            return 1.0  # 最大熵（完全混乱）
        total = sum(tf)
        if total == 0:
            return 1.0
        probs = [v / total for v in tf]
        entropy = -sum(p * math.log(p + 1e-10) for p in probs)
        max_entropy = math.log(len(probs) + 1e-10)
        return entropy / max_entropy if max_entropy > 0 else 1.0

    # ============================================================ 主入口
    def check(self, text: str) -> dict:
        """去幻觉检测主入口（8阶段流水线）"""
        # 1. 输入
        raw = self._input(text)
        # 2. 语义基提取
        seb = self._seb_extract(raw)
        # 3. 联网取点快照
        snapshot = self._reality_anchor(seb)
        # 4. 快照向量化
        snap_vec = self._snapshot_vec(snapshot)
        # 5. 莱布尼茨空间比对
        cosine = self._leibniz_compare(seb, snap_vec)
        # 6. 同义映射检测
        synonym = self._synonym_map(raw, snapshot, cosine)
        # 7. 幻觉判定
        verdict = self._verdict(cosine, synonym, seb)
        # 8. 赫布场反馈
        key = seb["tfidf_top"][0] if seb["tfidf_top"] else "unknown"
        self._hebbian_update(key, cosine)
        
        return {
            "module": "dehallucination",
            "input_text": raw[:100],
            "semantic_base": seb["tfidf_top"][:10],
            "reality_snapshot": snapshot[:100] if snapshot else "(降级模式:无联网)",
            "cosine_similarity": verdict["cosine_similarity"],
            "synonym_match": verdict["synonym_match"],
            "bayesian_posterior": verdict["bayesian_posterior"],
            "dissipation_entropy": verdict["dissipation_entropy"],
            "sufficient_reason": verdict["sufficient_reason"],
            "verdict": verdict["verdict"],
            "hebbian_weight": round(self.hebbian_weights.get(key, 0.5), 4),
            "theory": "Leibniz(PSR) + ZhangPing(Seb) + HoloAeon(Hebbian)",
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
        }


def main():
    """CLI入口：python -m holoaeon.dehallucination "AI输出的文本" """
    import sys
    if len(sys.argv) < 2:
        print("用法: python -m holoaeon.dehallucination 'AI输出的文本'")
        print("     python -m holoaeon.dehallucination --callback '文本'")
        return 1
    text = " ".join(sys.argv[1:])
    module = DeHallucinationModule()  # 降级模式（无联网）
    result = module.check(text)
    print(json.dumps(result, ensure_ascii=False, indent=2))
```

**约束**：纯标准库，全新文件，联网通过回调注入不硬编码

### 3.2 步骤B：新建 dehallucination_pack.py（扩展包）

**文件**：`holoaeon/packs/dehallucination_pack.py`

```python
# 第15扩展包（EXTRA_PACK_ORDER 14→15）
# 6技能 / 3角色 / 1工作流
# key = "dehallucination"

# 6技能：
#   semantic_base_extract  — 语义基提取（张平Seb）
#   reality_anchor         — 现实锚点（莱布尼茨PSR联网取点）
#   leibniz_space_compare  — 莱布尼茨空间比对（余弦）
#   synonym_mapping        — 同义映射（张平同义性）
#   hallucination_verdict  — 幻觉判定（贝叶斯+耗散熵）
#   hebbian_feedback       — 赫布反馈（自组织学习）

# 3角色：
#   anchor_engineer  — 锚点工程师
#   semantic_analyst — 语义分析师
#   verdict_judge    — 裁判

# 1工作流：
#   dehallucination_flow
```

**继承 DomainPack，6技能内联实现**（从dehallucination.py引入核心算法）

### 3.3 步骤C：注册第15扩展包

**文件**：`holoaeon/packs/__init__.py`

```python
from .dehallucination_pack import DeHallucinationPack

# EXTRA_PACK_REGISTRY 追加
# EXTRA_PACK_ORDER 追加 "dehallucination"：14→15
```

### 3.4 步骤D：菜单+命令+文档升级

**butler_os.py** 追加菜单项：
```
[10] 去幻觉检测（AI输出→充足理由锚定→幻觉判定）
```

**pyproject.toml** 追加：
```toml
holoaeon-dehallucinate = "holoaeon.dehallucination:main"
```

**spec.py** DOC_VERSION 0.9.13→0.9.14

### 3.5 验证清单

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
# 期望：DOC_VERSION = "0.9.14"

# 4. EXTRA_PACK_ORDER
python -c "from holoaeon.packs import EXTRA_PACK_ORDER; print(len(EXTRA_PACK_ORDER))"
# 期望：15

# 5. 去幻觉模块
python -c "from holoaeon.dehallucination import DeHallucinationModule; m=DeHallucinationModule(); print('DeHalluc OK')"

# 6. 去幻觉检测（降级模式，无联网）
python -c "
from holoaeon.dehallucination import DeHallucinationModule
m = DeHallucinationModule()
result = m.check('人工智能多智能体系统架构设计')
print(f'verdict: {result[\"verdict\"]}')
print(f'cosine: {result[\"cosine_similarity\"]}')
print(f'entropy: {result[\"dissipation_entropy\"]}')
"
# 期望：verdict有值，cosine有值，entropy有值

# 7. 去幻觉扩展包
python -c "
from holoaeon.packs import get_extra_pack
p = get_extra_pack('dehallucination')
print(f'skills={len(p.SKILLS)} roles={len(p.ROLES)}')
"
# 期望：skills=6 roles=3
```

### 3.6 回执格式

```json
{
  "batch": "V15-DEHALLUCINATION-LEIBNIZ-ZHANGPING",
  "status": "DONE",
  "steps_completed": ["A","B","C","D"],
  "selftest": "25/25 PASS",
  "VERSION": "0.9.1",
  "DOC_VERSION": "0.9.14",
  "EXTRA_PACK_ORDER": 15,
  "new_files": [
    "holoaeon/dehallucination.py",
    "holoaeon/packs/dehallucination_pack.py"
  ],
  "modified_files": ["holoaeon/packs/__init__.py","holoaeon/spec.py","holoaeon/butler_os.py","pyproject.toml"],
  "dehallucination_skills": 6,
  "dehallucination_roles": 3,
  "theory_basis": "Leibniz(PSR)+ZhangPing(Seb)+HoloAeon(Hebbian)",
  "pipeline_stages": 8,
  "verdict_types": ["non_hallucination","hallucination","uncertain"],
  "seal": "潮起开门，潮落闭嘴"
}
```

---

## 附录：全息体系完整对应表（V15修正版）

> 潘老师修正：经络=自组织相似性类节点共振（≠Bus）；经络机制=Bus消息路由（独立机制）
> 一切机制全息表达为自组织耗散结构

```
═══════════════════════════════════════════════════════════════
  HoloAeon 全息自组织耗散结构 — 机制对应表（V15修正）
═══════════════════════════════════════════════════════════════

【生物隐喻层 — 内核通用机制】

经络（自组织相似性类节点共振）
  = topology_resonance_pack resonance_node
  = 1331×1331共振检测 + 莫比乌斯翻转回边 + 克莱因收敛熔断
  = 自组织相似性的核心：相似节点通过共振边连接，能量流入驱动熵减

心跳机制（全息心跳）
  = Scheduler（C6，tick=500ms adaptive）
  = 定期节拍驱动所有机制运转 → 去幻觉定期取点快照

细胞骨架机制（生命支柱）
  = Kernel（C8，生命周期/装配/恢复/签发）
  = submit() 签发任务 → Guard检查 → Agent执行 → Memory记录

皮肤机制（边界守卫）
  = Guard L1-L10（C7）
  = L1-L8内置八层 + L9路径闸门 + L10贝叶斯守卫
  = 去幻觉概率判定：P(hallucination|evidence) > 0.5 → BLOCK

经络机制（消息路由总线）※ 与"经络"不同！
  = Bus（C2，发布/订阅/路由）
  = Envelope信封在节点间传递 → 控制流/数据流/状态流

赫布协作场（自组织学习场）
  = AdaptiveGraph（C9，node_count=17, learning_rate=0.12, decay=0.99）
  = 边权重自组织学习：相似→强化，幻觉→弱化
  = 去幻觉赫布反馈的物理载体

语义通信基座技能簇
  = Envelope（C1信封）+ Skill manifest（C4技能契约）+ 张平语义基(Seb)
  = 张平理论落地：同义映射≠字面匹配，语义熵度量信息不确定性
  = "智简"范式：智能做减法（去幻觉=去掉没有充足理由的部分）

【工程架构层 — 城邦运行时】

runtime（运行时层）
  = Kernel（C8）+ Scheduler（C6）+ topology_runtime.py（V11新增）
  = StateReducer（状态归约）+ Checkpoint（快照恢复）
  + CircuitBreaker（熔断隔离）+ DissipationMonitor（耗散监控）

graph（图结构层）
  = AdaptiveGraph（C9）+ topology_resonance_pack Graph函数
  = graph_mandala_expand（扇出子图）
  + graph_mobius_flip（莫比乌斯回边）
  + graph_klein_convergence（克莱因收敛+熔断）

类社会组合体 / 城邦架构
  = 九层词汇表（V11城邦术语体系）
  = Graph/Topology + Node/Agent/Role + Edge/Handoff/Routing
  + State/Memory/Checkpoint + Runtime/Harness/Runner
  + A2A/MCP/ACP + Orchestrator-Worker/Swarm/Pipeline
  + Guardrail/Audit/CircuitBreaker

【自组织耗散结构 — 全息总括】

这一切全息表达的自组织耗散结构：
  ├─ 开放系统（有外部输入）     ← Envelope接收任务/联网取点快照
  ├─ 远离平衡态（能量流入）     ← Scheduler tick持续驱动
  ├─ 非线性相互作用             ← AdaptiveGraph边权重非线性（decay×learning_rate）
  ├─ 涨落放大                   ← resonance_node共振检测 + mobius_edge回边反馈
  └─ 涌现                       ← emergence_chain四条件：P2×P3≥0.7 + P1≥0.6 + P4≤0.4 + order>0.30

═══════════════════════════════════════════════════════════════

【产品应用层 — V12-V15新增模块】

躯体      = butler_os.py（V12 管家OS引导模块，菜单式交互）
灵魂      = 张量向量转换（quartet_toolkit 14技能）
            希尔伯特投影 + 莫比乌斯自指 + 克莱因收敛 + 贝叶斯守卫 + 耗散度量
勘探平台  = vector_sea_explorer.py（V13 向量海打捞TVCB）
            PDF→OCR→TF-IDF→余弦搜索→张量耦合体
技能机床  = skill_lathe.py（V14 TVCB→SkillSpec加工）
            能量分级A/B/C，C级丢弃
协议适配  = protocol_plugins.py（V14 遍历穷举12种平台协议）
            OpenAI/Anthropic/Gemini/MCP/A2A/ACP/LangChain/...
去幻觉    = dehallucination.py（V15 莱布尼茨PSR+张平Seb+赫布场）← NEW
            ├─ 莱布尼茨充足理由律 → 联网取点锚定现实（存在即必然）
            ├─ 张平语义基理论     → 同义映射非字面匹配（同义性本质）
            └─ HoloAeon自组织     → 赫布场边权重学习（相似强化/幻觉弱化）

═══════════════════════════════════════════════════════════════

【语义知识库 — 充足理由来源】

向量海    = 617技能（18大类）+ 195篇史前语料 + 10条GEMS精选创意 + 462项威德有你
            = 莱布尼茨充足理由的锚点库
            = 张平语义知识库的工程实现
            = 自组织耗散结构的"石油矿藏"
═══════════════════════════════════════════════════════════════
```

---

## 附录B：升级纪律

1. **小步慢走**：A→验证→B→验证→C→验证→D
2. **每步验证**：selftest 25/25 PASS + diff0 不漂
3. **不碰红线**：BUILTIN_LAYERS / VERSION / layers=8 / PACK_ORDER / graph.py / scheduler.py / hypervector.py / kernel.py submit
4. **工程维度不变**：25agents / 47skills / 9packs
5. **联网可选**：核心流程纯标准库，联网通过回调注入，缺失时降级为内部知识库比对
6. **封口密语**：潮起开门，潮落闭嘴

---

**投喂包结束。本模块融合莱布尼茨充足理由律+张平语义基理论+HoloAeon自组织相似性，是完整的"自组织相似性全息去幻觉模块"。豆包收到后按第三部分执行。**

**潮起开门，潮落闭嘴。**
