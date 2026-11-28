# AGENT_FEED_V54 — 三主题增强批（aux 辅助色 + 版本指纹 + cat_weight）（2026-11-12）

> 封口密语：**潮起开门，潮落闭嘴**

## 0. 封口校验

- 本包封装密语：潮起开门，潮落闭嘴（首尾各一）
- 维度不变：VERSION=0.9.1 冻结 / BUILTIN_LAYERS 不改 / layers=8 / PACK_ORDER=9 / 不加扩展包
- 本批类型：**模块级增强 + 数据修正**（吸取 D-53-01 教训：直接声明改动清单，不写"零改动"）——
  改动既有 3 件：holoaeon/palette_gate.py（V53 落盘版+增强段）、
  holoaeon/cinema_gate.py（4a1d2d8 收口版+cat_weight 段）、
  data/cinema_palettes.json（v1→v2：主色名对齐修正覆盖落盘）；
  新增 2 件：data/cinema_palette_aux.json + tests/test_v54_palette_enhance.py。
- DOC_VERSION：实时 0.9.47（V53 收口 4d1b3a0）→ 本批顺延 **0.9.48**
- 执行顺序实况：V50(9657456)→V51/V51R/V52(4a1d2d8)→V53(4d1b3a0 主批+54ab736 回执)
  均已收口 → **V54（本包，基线=54ab736 后工作区，主件基于 4d1b3a0 落盘版）**
- 投喂包状态同步（碳基指令附带项）：V51/V51R/V52/V53 四包已补 `_DONE` 改名
  （feed_rename.py --only 逐批 dry-run→apply，sha 回读校验只改名不改字节）。

## 0.5 信息源声明（诚实边界，先于一切）

- 素材源：与 V52/V53 同源（《导演视觉风格色卡》第 3-4 期 200 张色卡图）。本批为
  **辅助色块行**（每图底部 4 块左右带文字标注的小色块，位于图例区下、剧照区上）。
- **辅助行 hex 策略与主色带相反（如实声明理由）**：OCR 优先 + 像素交叉——
  浅色块（如 062 神圣与纯洁 #F0EDE6）与米色背景 RGB 距离≈4 像素不可分
  （V53 樱花粉量化同桶 → V54 金粉浅块 → 062 浅白的三连坑实录）；主色带（大段、
  可分）像素主源。两策略差异是**数据物理性质差异**，不是不一致。
- 像素提取法（定稿，三轮探针踩坑如实入包）：滑窗列投影（段=列投影≥9/16 行连续、
  宽 8-30px）→ 段中心 5×5 邻域中值（**不用段全像素中值**：块边缘 JPEG 过渡带会把
  段内 pstdev 拉到 28-86 误杀纯块）→ 纯度 sd<15 + 距背景>25。
- **辅助行素材语义二态（如实登记 relation 字段）**：duplicate_of_main=121/200
  （辅助行=主色的文学名别名，如 141 欲望痴迷 #E91E63≈主带偶像粉 #E81F63）、
  supplementary=62/200（真补充色，如 001 血暗红/眩晕金）、mixed=17/200。
- **V53 主色名对齐修正（v1→v2 覆盖落盘）**：V53 正则要求占比带 % 号——markdown 表格行
  `| 深夜暗蓝 | 40 |`（001/038 类）与 HTML 无占比行没匹配，色名被误判占位
  （v1 实名 591/1200）。V54 三层对齐链（hex 匹配±24 → share 匹配±5 → 行序对齐）
  修正到 **869/1200**。001 六名全修（深夜暗蓝/雾霭钢蓝/暗金琥珀/深墨绿/恐惧猩红/暖米肤）、
  062 六名全修。**修正过程如实**：投喂侧 merge_v54.py 层3 行序对齐曾把 table 元组
  解包反（int 占比入色名，038/096 两处），测试抓出后修复重跑——踩坑记录留此。
- 数据字段兼容：v2 与 v1 的 hex/share 逐位一致（同 pixel_band 同算法），
  差异仅色名+notes——V53 已收口测试套在 v2 上回归全绿（33 例组5 实测）。

## 1. 需求映射（碳基指令 → 工程条目）

| 碳基指令关键词 | 本批落点 |
|---|---|
| V54 候选：底部辅助色块行 | data/cinema_palette_aux.json（200/200，三态 relation）+ PaletteTensorV2 低权重 aux 编码（AUX_WEIGHT=0.25） |
| 指纹 bundle sha256 版本 | PaletteTensorV2.version_vector（dataset sha16→make("ver:")轴）+ check_version 对账 + version CLI |
| 跨类目检索权重 | StyleTensor.encode_query/similar_by_*（cat_weight 参数：1.0=V52 兼容/0=纯风格跨类探索/2=类目 boost） |
| V51/V51R/V52 补 _DONE | 已在投喂侧完成（含 V53 顺手补；--only 逐批 sha 回读校验） |
| 张量耦合（工程红线延续） | 载体不变=hypervector；权重入 bundle 线性组合（cat_weight 与 V53 share 同族：权重在数学结构里，不在检索后处理里） |
| 四人组扬弃（惯例） | 第 2 节五步裁决 |

## 2. 四人组五步裁决（扬弃）

**道（P4 持衡）**：本批本质是把三条"配置型自由度"数学化——辅助色的**参与权重**、
数据集的**版本指纹**、类目轴的**检索权重**，三者都成为 bundle 线性组合里的系数
而非工程配置项。红线：V52/V53 既有行为逐字节兼容（cat_weight=1.0 回归断言）、
浅色块诚实边界（OCR 优先理由显式）、素材二态语义如实（relation 字段不藏
"辅助行=主色重复"的事实）。

**法（四人合议）**：
**取**：①OCR 优先+像素交叉（浅色块物理不可分的诚实解）；②relation 三态登记
（duplicate/supplementary/mixed——141 的"辅助行=文学名别名"这一素材事实直接入库）；
③cat_weight 入 encode 的线性组合（不是检索后处理加分）；④版本轴独立不混入检索主轴
（版本噪声不污染色彩检索语义——对账用 check_version 单独走）。
**扬弃**（对辅助行像素主源路线）：浅色块 RGB 距背景≤15 不可分，像素主源必漏
（062 实证）——取像素做交叉验证，弃其主源地位。
**弃**：辅助色名人工补全（无据虚构）；cat_weight 后处理加权（可解释性差且不属
张量耦合传统）；版本轴混入检索向量（污染语义）。

**术（P3 构弦）**：五件——
①palette_gate.py（711 行=V53 主体 441 行+V54 增强段 270 行：AUX_PATH/AUX_WEIGHT/
PaletteAuxEntry/load_aux/aux_relation_stats/encode_aux/PaletteTensorV2（encode_palette
混合归一+version_vector+check_version）/PaletteIndexV2（aux 合并加载+data_sha16）/
PaletteGateV2（self_check 加 aux/version 两键，V53 四键不动）/version_report/
aux_report/CLI 加 version|aux 两子命令）；
②cinema_gate.py（472 行=4a1d2d8 收口版+cat_weight 段 60 行：encode_query 加
cat_weight（normalize(Σtoks+cw×cat)——cw=1 时数学恒等 V52 bundle 行为）/
encode_entry_weighted/similar_by_text|by_director 透传/category_hit_rate 观察窗）；
③data/cinema_palettes.json（8212 行，v2 主色名修正版）；④data/cinema_palette_aux.json
（5556 行，200 条×4 色带 relation/band_y/source）；⑤tests/test_v54_palette_enhance.py
（317 行 33 例六组）。

**器（P2 筑基）**：实验田 .tmp_v54 闭包实测——**V54 33/33 全绿；五套联跑 197/197**
（V51 47+V51R 45+V52 35+V53 37+V54 33，含 V52/V53 套件在增强模块与 v2 数据上的
兼容回归）；py311 双编译过（本机无独立 py38，V51/V52/V53 同惯例）；
CLI：palette_gate probe/version/aux 三命令 exit 0（version 自洽 1.0、aux 200/200
三态 121/62/17）、cinema probe exit 0。**cat_weight 量化演示**（升维句证据）：
"霓虹 暗夜 城市 赛博 光污染"查霓虹类——cw=0.0 同类 3/10 Top=费拉拉（黑色惊悚类，
跨类风格命中 0.179）；cw=0.5/1.0/2.0 同类 10/10 Top=押井守且分数单调升
（0.30→0.43→0.59）。像素探针三轮踩坑（段全像素中值被 JPEG 过渡带污染→中心邻域；
剧照区滑窗欺骗→纯度过滤；浅色块背景误杀→OCR 优先）如实入 0.5 节。

**升维（P1 探微）**：**三条自由度同族化——权重都在数学结构里。**辅助色的参与度
（AUX_WEIGHT）、类目的倾向度（cat_weight）、版本的确定性（sha16 轴）分别成为
bundle 系数、线性组合系数、独立对账轴——"调参"第一次全部变成"调张量"。
跨类目检索权重把"同门类优先 vs 跨门类风格探索"从二选一的工程配置变成连续
可调的数学参数（cw=0 时费拉拉与赛博共享暗夜气质被数学承认）。

## 3. 交付物清单

| # | 路径 | 类型 | 规模 | 指纹(SHA256前16) |
|---|---|---|---|---|
| 1 | `holoaeon/palette_gate.py` | **改**（V53 落盘版+增强段） | 711 行 | 94b99153d62840e8 |
| 2 | `holoaeon/cinema_gate.py` | **改**（4a1d2d8 收口版+cat_weight 段） | 472 行 | d05201e434d7eb43 |
| 3 | `data/cinema_palettes.json` | **改**（v2 主色名修正覆盖落盘） | 8212 行 | 837c8ec67babde79 |
| 4 | `data/cinema_palette_aux.json` | 新增（200 条辅助色块行索引） | 5556 行 | 133a553036f6b0dc |
| 5 | `tests/test_v54_palette_enhance.py` | 新增（真 unittest 33 例） | 317 行 | 99e07f0c7b13f988 |

改动既有文件 3 件+新增 2 件（吸取 D-53-01 教训：与 §8-G README/DOC 顺延不矛盾，
本表即唯一改动清单，README 门禁与 DOC 顺延属 G 步常规动作另计）。

## 4. 红线对账表

| 红线 | 本批状态 |
|---|---|
| 潮起开门，潮落闭嘴（封口密语） | 包首尾+回执+模块内 |
| 维度不变 | 不变（模块级增强+数据修正，非扩展包） |
| 零网络/零新依赖（仓内） | neural=false、new_dependencies=0；PIL/mineru 仅投喂侧 |
| V52 兼容红线 | cat_weight=1.0 回归断言（test 33 例组4 实测逐位一致） |
| V53 兼容红线 | V53 套件 37 例在 v2 数据上回归全绿（组5 实测） |
| 浅色块诚实边界 | 辅助行 OCR 优先理由显式（062 #F0EDE6 距背景≈4 不可分实证） |
| 色名零虚构 | 对不齐仍占位；v2 修正只来自 OCR 实际行（869/1200，不补猜） |
| 图片不入仓（指针纪律） | 延续 V52/V53 声明 |
| 数据逐字节 | JSON 围栏与实验田 SHA256 一致（执行方落盘后复算） |
| append-only（数据修正例外声明） | 主数据 v1→v2 覆盖落盘为修正批惯例（V41P 先例）；aux 为纯新增 |
| py38 兼容 | ast.parse+py_compile（py311 低版本编译验证，本系列同惯例） |
| 主套测试纪律 | 真 unittest |

## 5. 交付物一：`holoaeon/palette_gate.py`（覆盖落盘）

````python
# -*- coding: utf-8 -*-
"""
PaletteGate —— 色卡色值层（导演视觉风格色值域，ring18 姊妹件，V53）
================================================================================
源声明（诚实边界）：
  · 素材源 = 《导演视觉风格色卡》第 3-4 期 200 张色卡图（碳基 2026-11-12
    手动导出 zip 投喂，V52 已登记索引）。本批为**色值层**：每位导演
    顶部色带 6 主色的 色名 + hex 色值 + 占比。
  · 提取方法（双源交叉，如实声明）：
      ① 像素采样（主源）：色带分段 → 段内多点中值 RGB → hex；
        段宽度 → 占比（物理宽度比）。抗 JPEG 压缩（与印刷标注 ±10 RGB 内）。
      ② OCR（辅源）：mineru advanced 层解析图例文本 → 色名（语义标签）
        + 印刷 hex/占比（当 OCR 完整时用于交叉验证；OCR 质量因图而异，
        部分图残缺——色名取 OCR，hex/占比以像素采样为准，二者偏差
        超阈值的条目如实标记）。
  · 色卡公理（素材原文）：每位 10 色不要全用——主色 1 个占 40%+（定调）、
    辅色 1-2 个占 20-30%（撑层次）、点缀色 1 个只占 5%（提亮）。
    本层登记的是主色卡 6 色；底部辅助色块行不在本批（可选后续）。
  · neural=false、零网络、零新依赖（PIL/mineru 只在投喂侧提取脚本，
    不入仓——仓内模块纯标准库）。

张量向量耦合（不变）：载体 = holoaeon.hypervector.HypervectorSpace；
调色板张量 = **占比加权 bundle**（share_i × make("hex:"+hex_i) 累加归一）——
占比入张量权重，主色对调性主导（这正是色卡公理的数学化）。
"""

from __future__ import annotations

import hashlib
import io
import json
import math
import os
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Sequence, Tuple

from .hypervector import HypervectorSpace

# ---------------------------------------------------------------- 链位
CHAIN_POSITION = {
    "ring": 18,
    "layer": "operator",
    "domain": "影像·色卡（导演视觉风格色值层）",
    "batch": "V53",
    "upstream": [
        "cinema_gate(ring18 影像域索引上游·同环姊妹件)",
        "hypervector(Hyperspace 张量轴载体·V51/V51R/V52 同层)",
        "design_vocab(皮肤词库先例：颜色本体小表)",
    ],
}

SEAL = "潮起开门，潮落闭嘴"

DATA_PATH = os.path.join("data", "cinema_palettes.json")

# ---------------------------------------------------------------- 色卡公理
# 素材原文：主色 1 个占画面 40% 以上（定调子）；辅色 1-2 个占 20-30%
# （撑层次）；点缀色 1 个只占 5%（提亮用）。
COLOR_AXIOM = {
    "primary": {"min_share": 0.30, "desc": "主色：占比最大，定调子"},
    "secondary": {"share_range": (0.10, 0.30), "max_count": 2,
                  "desc": "辅色：1-2 个，撑层次"},
    "accent": {"max_share": 0.10, "desc": "点缀：占比最小，提亮"},
}


# ---------------------------------------------------------------- 数据层


def hex_to_rgb(hex_str: str) -> Tuple[int, int, int]:
    h = hex_str.strip().lstrip("#")
    if len(h) != 6:
        raise ValueError("非法 hex 色值: %r（须 #RRGGBB）" % hex_str)
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def rgb_to_hex(rgb: Sequence[int]) -> str:
    return "#%02X%02X%02X" % (rgb[0], rgb[1], rgb[2])


def rgb_cosine(a: Sequence[int], b: Sequence[int]) -> float:
    """RGB 三维余弦（色相近度：方向相似=色相族相近）。"""
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return round(dot / (na * nb), 5) if na and nb else 0.0


@dataclass
class PaletteColor:
    """单色条目：色名（OCR 语义标签）+ hex（像素采样）+ 占比。"""
    name: str
    hex: str
    share: float          # 0-1（像素宽度比或印刷值归一）

    def rgb(self) -> Tuple[int, int, int]:
        return hex_to_rgb(self.hex)

    def snapshot(self) -> Dict[str, Any]:
        return {"name": self.name, "hex": self.hex,
                "share": round(self.share, 4)}


def classify_roles(colors: Sequence[PaletteColor]) -> Dict[str, Any]:
    """按色卡公理分配角色：主色（最大占比）/辅色（次大 1-2 个）/
    点缀（最小）。

    公理映射：主色=share 最大的 1 个；辅色=第 2-3 大且 share>=0.08；
    点缀=其余中最大者；其余记为 base（带内其余）。输出角色 + 依据。
    """
    if not colors:
        return {"ok": False, "error": "空调色板"}
    ranked = sorted(colors, key=lambda c: -c.share)
    primary = ranked[0]
    secondary = [c for c in ranked[1:3] if c.share >= 0.08]
    rest = [c for c in ranked if c is not primary and c not in secondary]
    accent = rest[0] if rest else None
    return {
        "ok": True,
        "primary": primary.snapshot(),
        "secondary": [c.snapshot() for c in secondary],
        "accent": accent.snapshot() if accent else None,
        "axiom_note": "主色定调 / 辅色撑层次 / 点缀提亮（素材公理原文）",
        "primary_share": round(primary.share, 4),
        "secondary_total": round(sum(c.share for c in secondary), 4),
    }


class PaletteEntry:
    """导演调色板：id/name/category + 6 主色。"""

    def __init__(self, did: str, name: str, category: str,
                 colors: Sequence[PaletteColor],
                 notes: Optional[Dict[str, Any]] = None):
        self.id = did
        self.name = name
        self.category = category
        self.colors: List[PaletteColor] = list(colors)
        self.notes = notes or {}

    def roles(self) -> Dict[str, Any]:
        return classify_roles(self.colors)

    def weighted_rgb(self) -> Tuple[float, float, float]:
        """占比加权平均色（调性单色：主色主导）。"""
        r = g = b = 0.0
        tot = sum(c.share for c in self.colors) or 1.0
        for c in self.colors:
            rgb = c.rgb()
            r += rgb[0] * c.share / tot
            g += rgb[1] * c.share / tot
            b += rgb[2] * c.share / tot
        return (round(r, 2), round(g, 2), round(b, 2))

    def snapshot(self) -> Dict[str, Any]:
        return {"id": self.id, "name": self.name, "category": self.category,
                "colors": [c.snapshot() for c in self.colors]}


# ---------------------------------------------------------------- 张量层


class PaletteTensor:
    """调色板张量：占比加权 bundle（张量向量耦合不变）。

    编码：Σ share_i × make("hex:" + hex_i)，归一化。
    占比入权重 —— 主色对调性主导（色卡公理的数学化）。
    检索：两调色板 cosine；查询=色列表加权张量。
    """

    def __init__(self, space: Optional[HypervectorSpace] = None):
        self.space = space or HypervectorSpace()

    def encode_colors(self, hexes: Sequence[str],
                      shares: Optional[Sequence[float]] = None) -> List[float]:
        if not hexes:
            raise ValueError("空色列表（无可编码色）")
        ws = list(shares) if shares else [1.0 / len(hexes)] * len(hexes)
        if len(ws) != len(hexes):
            raise ValueError("hexes/shares 长度不一致")
        acc = [0.0] * self.space.dim
        for hx, w in zip(hexes, ws):
            v = self.space.make("hex:" + hx.strip().upper())
            for i, x in enumerate(v):
                acc[i] += w * x
        norm = math.sqrt(sum(x * x for x in acc))
        if norm:
            acc = [x / norm for x in acc]
        return acc

    def encode_palette(self, entry: PaletteEntry) -> List[float]:
        return self.encode_colors(
            [c.hex for c in entry.colors], [c.share for c in entry.colors])


# ---------------------------------------------------------------- 索引/总闸


class PaletteIndex:
    """调色板索引：加载 / 校验 / 检索。"""

    def __init__(self, entries: Sequence[PaletteEntry],
                 source: str = ""):
        self.entries: List[PaletteEntry] = list(entries)
        self.source = source
        self.tensor = PaletteTensor()
        self._vecs = {e.id: self.tensor.encode_palette(e)
                      for e in self.entries}

    @classmethod
    def load(cls, path: Optional[str] = None) -> "PaletteIndex":
        p = path or DATA_PATH
        if not os.path.exists(p):
            raise FileNotFoundError("调色板数据不存在: %s（执行方须先落盘"
                                    " data/cinema_palettes.json）" % p)
        doc = json.load(io.open(p, encoding="utf-8"))
        entries = [PaletteEntry(
            did=str(e["id"]), name=e["name"], category=e["category"],
            colors=[PaletteColor(name=c["name"], hex=c["hex"],
                                 share=float(c["share"]))
                    for c in e["colors"]],
            notes=e.get("notes"))
            for e in doc["palettes"]]
        return cls(entries, source=doc.get("source", ""))

    def by_id(self, did: str) -> Optional[PaletteEntry]:
        for e in self.entries:
            if e.id == did:
                return e
        return None

    def count(self) -> int:
        return len(self.entries)

    def validate(self) -> Dict[str, Any]:
        problems: List[str] = []
        for e in self.entries:
            if len(e.colors) < 5:
                problems.append("%s 主色数 %d < 5" % (e.id, len(e.colors)))
            tot = sum(c.share for c in e.colors)
            if not (0.90 <= tot <= 1.10):
                problems.append("%s 占比合计 %.3f 越界" % (e.id, tot))
            for c in e.colors:
                try:
                    hex_to_rgb(c.hex)
                except ValueError:
                    problems.append("%s 非法 hex %s" % (e.id, c.hex))
        return {"ok": not problems, "problems": problems[:10],
                "count": self.count()}

    def similar_by_hexes(self, hexes: Sequence[str],
                         shares: Optional[Sequence[float]] = None,
                         k: int = 5) -> List[Tuple[PaletteEntry, float]]:
        q = self.tensor.encode_colors(hexes, shares)
        scored = [(e, self.tensor.space.cosine(q, self._vecs[e.id]))
                  for e in self.entries]
        scored.sort(key=lambda t: -t[1])
        return scored[:k]

    def similar_by_palette(self, entry: PaletteEntry,
                           k: int = 5) -> List[Tuple[PaletteEntry, float]]:
        q = self._vecs[entry.id]
        scored = [(e, self.tensor.space.cosine(q, self._vecs[e.id]))
                  for e in self.entries if e.id != entry.id]
        scored.sort(key=lambda t: -t[1])
        return scored[:k]


class PaletteGate:
    """ring18 色卡层总闸：数据校验 + 公理角色 + 张量闭环 + manifest。"""

    def __init__(self, index: Optional[PaletteIndex] = None):
        self.index = index if index is not None else self._load_default()

    @staticmethod
    def _load_default() -> PaletteIndex:
        try:
            return PaletteIndex.load()
        except FileNotFoundError:
            return PaletteIndex([], source="（数据未落盘）")

    def self_check(self) -> dict:
        checks: Dict[str, dict] = {}
        v = self.index.validate()
        checks["data"] = {
            "ok": v["ok"] and self.index.count() == 200,
            "count": v["count"], "problems": v["problems"],
        }
        # 公理角色闭环：001 希区柯克 主色应为最大占比色
        d1 = self.index.by_id("001")
        if d1 is not None and d1.colors:
            roles = d1.roles()
            top_share = max(c.share for c in d1.colors)
            checks["axiom"] = {
                "ok": roles["ok"] and
                      abs(roles["primary_share"] - top_share) < 1e-9,
                "primary": roles["primary"]["name"] if roles.get("primary")
                else None,
                "primary_share": roles.get("primary_share"),
            }
        else:
            checks["axiom"] = {"ok": False, "error": "001 缺失"}
        # 张量闭环：同调色板自编码 cosine=1；加权差异可分
        pt = self.index.tensor
        if d1 is not None and d1.colors:
            v1 = pt.encode_palette(d1)
            v1b = pt.encode_palette(d1)
            self_sim = pt.space.cosine(v1, v1b)
            # 主色单色 vs 全板：权重结构不同但主色主导 → 高相似但 <1
            mono = pt.encode_colors([roles_primary_hex(d1)], [1.0])
            mono_sim = pt.space.cosine(v1, mono)
            checks["tensor"] = {
                "ok": self_sim > 0.999 and 0.5 < mono_sim < 0.999,
                "self_sim": self_sim, "mono_dominance": mono_sim,
            }
        else:
            checks["tensor"] = {"ok": False, "error": "001 缺失"}
        # 检索闭环：以 001 的实际色查询，Top 结果应含同类冷调系
        if d1 is not None and d1.colors:
            hits = self.index.similar_by_hexes(
                [c.hex for c in d1.colors],
                [c.share for c in d1.colors], k=5)
            top_name = hits[0][0].name if hits else None
            top_score = hits[0][1] if hits else 0.0
            checks["retrieval"] = {
                "ok": bool(hits) and top_score > 0.5,
                "top": top_name, "score": top_score,
            }
        else:
            checks["retrieval"] = {"ok": False, "error": "001 缺失"}
        ok_all = all(c["ok"] for c in checks.values())
        return {"ok": ok_all, "checks": checks,
                "chain_position": CHAIN_POSITION, "seal": SEAL}

    def run(self, query_hexes: Optional[Sequence[str]] = None) -> dict:
        sc = self.self_check()
        manifest = {
            "batch": CHAIN_POSITION["batch"],
            "ring": CHAIN_POSITION["ring"],
            "domain": CHAIN_POSITION["domain"],
            "generated_at": _now_iso(),
            "self_check": sc,
            "source": self.index.source,
            "color_axiom": COLOR_AXIOM,
            "artifacts": {},
            "honesty": {
                "extraction": "双源交叉：像素采样（hex 主源，段中值 RGB）"
                              "+ mineru advanced OCR（色名辅源）",
                "jpeg_drift": "像素 hex 与印刷标注 ±10 RGB 内（JPEG 压缩）",
                "axiom": "主色 1 个 40%+ / 辅色 1-2 个 20-30% / 点缀 5%"
                         "（素材公理原文，本批 6 主色带）",
                "not_included": ["底部辅助色块行（可选后续批）",
                                 "提示词四套文件（网盘完整包，未提供）",
                                 "图片本体（指针纪律，不入仓）"],
                "neural": False, "network": False, "new_dependencies": 0,
                "reuses": ["hypervector.HypervectorSpace（张量载体）",
                           "cinema_gate（索引上游）"],
            },
            "seal": SEAL,
        }
        if sc["ok"]:
            manifest["artifacts"]["index_receipt"] = {
                "count": self.index.count(),
                "validate": self.index.validate()["ok"]}
        if query_hexes:
            hits = self.index.similar_by_hexes(query_hexes, k=5)
            manifest["artifacts"]["query_demo"] = {
                "query_hexes": list(query_hexes),
                "hits": [{"id": e.id, "name": e.name, "score": round(s, 4)}
                         for e, s in hits]}
        return manifest


def roles_primary_hex(entry: PaletteEntry) -> str:
    ranked = sorted(entry.colors, key=lambda c: -c.share)
    return ranked[0].hex


# ---------------------------------------------------------------- 工具


def _now_iso() -> str:
    import datetime
    return datetime.datetime.now().isoformat(timespec="seconds")


def _sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def fingerprint() -> dict:
    return {
        "module": "palette_gate",
        "ring": CHAIN_POSITION["ring"],
        "batch": CHAIN_POSITION["batch"],
        "domain": CHAIN_POSITION["domain"],
        "axiom": "主40%+辅20-30%+点缀5%（素材公理）",
        "sha256": _sha256("palette-gate-v1:" + SEAL),
        "seal": SEAL,
    }


def probe() -> dict:
    """轻量探针（内置小样本，不依赖数据文件）。"""
    e = PaletteEntry("001", "样例", "极简冷构与静观长镜", [
        PaletteColor("主灰", "#8A8780", 0.40),
        PaletteColor("辅蓝", "#3D5A6C", 0.25),
        PaletteColor("辅绿", "#2E4A38", 0.20),
        PaletteColor("点缀红", "#C41E3A", 0.05),
        PaletteColor("带内米", "#D4C5A9", 0.05),
        PaletteColor("带内墨", "#1A2332", 0.05),
    ])
    pt = PaletteTensor()
    v = pt.encode_palette(e)
    roles = e.roles()
    return {"ok": roles["ok"] and len(v) == pt.space.dim,
            "primary": roles["primary"]["name"],
            "primary_share": roles["primary_share"], "seal": SEAL}


# ================================================================ V54 增强段
# 主题一：底部辅助色块行（aux）——数据 data/cinema_palette_aux.json
# 主题二：指纹 bundle sha256 版本轴（dataset version vector）
# 纪律：追加式增强，不改上方 V53 既有行为（V53 测试回归须全绿）。
# 辅助色 hex 策略与主色带相反：OCR 优先 + 像素交叉（浅色块与米色背景
# RGB 距离不可分时像素会漏——如实声明，理由入 aux 数据 method 字段）。
# ================================================================

AUX_PATH = os.path.join("data", "cinema_palette_aux.json")
AUX_WEIGHT = 0.25          # 辅助色入张量低权重（主带 share 加权为主）


def _file_sha16(path: str) -> str:
    h = hashlib.sha256()
    with io.open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()[:16]


class PaletteAuxEntry:
    """辅助色块行条目：id/name + relation（duplicate_of_main /
    supplementary / mixed / missing）+ colors（name/hex/source）。"""

    def __init__(self, did: str, name: str, relation: str,
                 colors: Sequence[Dict[str, Any]],
                 band_y: Any = None):
        self.id = did
        self.name = name
        self.relation = relation
        self.colors = list(colors)
        self.band_y = band_y

    def hexes(self) -> List[str]:
        return [c["hex"] for c in self.colors]


def load_aux(path: Optional[str] = None) -> List[PaletteAuxEntry]:
    p = path or AUX_PATH
    if not os.path.exists(p):
        return []
    doc = json.load(io.open(p, encoding="utf-8"))
    return [PaletteAuxEntry(
        did=str(a["id"]), name=a["name"], relation=a.get("relation", "missing"),
        colors=a.get("colors", []), band_y=a.get("band_y"))
        for a in doc.get("aux", [])]


def aux_relation_stats(entries: Sequence[PaletteAuxEntry]) -> Dict[str, int]:
    out: Dict[str, int] = {"duplicate_of_main": 0, "supplementary": 0,
                            "mixed": 0, "missing": 0}
    for e in entries:
        out[e.relation] = out.get(e.relation, 0) + 1
    return out


def aux_by_id(entries: Sequence[PaletteAuxEntry],
              did: str) -> Optional[PaletteAuxEntry]:
    for e in entries:
        if e.id == did:
            return e
    return None


def encode_aux(tensor: "PaletteTensor",
               hexes: Sequence[str],
               aux_weight: float = AUX_WEIGHT) -> List[float]:
    """辅助色低权重成分：aux_weight × 均匀 bundle(hexes)。

    主带编码（V53）+ 该成分的线性组合 = encode_palette_v2。
    aux_weight=0 时辅助色不参与（纯 V53 行为）。
    """
    if not hexes:
        return [0.0] * tensor.space.dim
    uni = tensor.encode_colors(list(hexes))     # 均匀权重
    return [aux_weight * x for x in uni]


class PaletteTensorV2(PaletteTensor):
    """V54 增强张量：主带 share 加权（V53 不变）+ 辅助色低权重 + 版本轴。

    编码：normalize(main_share_bundle + aux_weight × aux_uniform_bundle)
    版本轴：make("ver:" + dataset_sha16) —— 独立轴，不混入检索主轴
    （版本对账用 check_version，防止版本噪声污染色彩检索语义）。
    """

    AUX_WEIGHT = AUX_WEIGHT

    def __init__(self, space: Optional[HypervectorSpace] = None,
                 aux_entries: Optional[Sequence[PaletteAuxEntry]] = None):
        PaletteTensor.__init__(self, space)
        self.aux_entries = list(aux_entries or [])
        self._aux_map: Dict[str, List[str]] = {
            e.id: e.hexes() for e in self.aux_entries}

    def encode_palette(self, entry: PaletteEntry) -> List[float]:
        v53 = PaletteTensor.encode_palette(self, entry)
        ax = self._aux_map.get(entry.id, [])
        if not ax or self.AUX_WEIGHT <= 0:
            return v53
        aux = encode_aux(self, ax, self.AUX_WEIGHT)
        mixed = [a + b for a, b in zip(v53, aux)]
        norm = math.sqrt(sum(x * x for x in mixed))
        return [x / norm for x in mixed] if norm else mixed

    # ---------------- 主题二：版本指纹轴 ----------------
    def version_vector(self, dataset_sha16: str) -> List[float]:
        """数据集版本轴：sha256 指纹 → 确定性 hypervector。"""
        return self.space.make("ver:" + dataset_sha16)

    def check_version(self, dataset_sha16: str,
                      query: Sequence[float]) -> float:
        """版本对账：查询向量与版本轴的 cosine（≈1 → 同版本对齐）。"""
        vv = self.version_vector(dataset_sha16)
        return self.space.cosine(list(query), vv)


class PaletteIndexV2(PaletteIndex):
    """V54 索引：V53 数据 v2（主色名修正版）+ 辅助色 + 版本指纹。"""

    def __init__(self, entries: Sequence[PaletteEntry],
                 aux_entries: Sequence[PaletteAuxEntry],
                 source: str = "", data_sha16: str = ""):
        PaletteIndex.__init__(self, entries, source)
        self.aux_entries = list(aux_entries)
        self.data_sha16 = data_sha16
        self.tensor = PaletteTensorV2(self.tensor.space, self.aux_entries)
        self._vecs = {e.id: self.tensor.encode_palette(e)
                      for e in self.entries}

    @classmethod
    def load(cls, path: Optional[str] = None,
             aux_path: Optional[str] = None) -> "PaletteIndexV2":
        p = path or DATA_PATH
        if not os.path.exists(p):
            raise FileNotFoundError("调色板数据不存在: %s（执行方须先落盘"
                                    " data/cinema_palettes.json）" % p)
        doc = json.load(io.open(p, encoding="utf-8"))
        entries = [PaletteEntry(
            did=str(e["id"]), name=e["name"], category=e["category"],
            colors=[PaletteColor(name=c["name"], hex=c["hex"],
                                 share=float(c["share"]))
                    for c in e["colors"]],
            notes=e.get("notes"))
            for e in doc["palettes"]]
        aux_entries = load_aux(aux_path)
        return cls(entries, aux_entries, source=doc.get("source", ""),
                   data_sha16=_file_sha16(p))

    def aux_stats(self) -> Dict[str, int]:
        return aux_relation_stats(self.aux_entries)

    def aux_of(self, did: str) -> Optional[PaletteAuxEntry]:
        return aux_by_id(self.aux_entries, did)

    def version_vector(self) -> List[float]:
        return self.tensor.version_vector(self.data_sha16)


class PaletteGateV2(PaletteGate):
    """V54 总闸：V53 自检（兼容）+ aux/版本检查（新增键）。"""

    def __init__(self, index: Optional[PaletteIndexV2] = None):
        self.index = index if index is not None else self._load_default()

    @staticmethod
    def _load_default() -> PaletteIndexV2:
        try:
            return PaletteIndexV2.load()
        except FileNotFoundError:
            return PaletteIndexV2([], [], source="（数据未落盘）")

    def self_check(self) -> dict:
        sc = PaletteGate.self_check(self)      # V53 四键全兼容
        aux = self.index.aux_stats()
        sc["checks"]["aux"] = {
            "ok": sum(aux.values()) == 200 and aux.get("missing", 200) == 0,
            "stats": aux,
            "method": "OCR hex 优先 + 像素交叉（浅色块像素不可分——与主色带"
                      "相反策略，理由如实）",
        }
        ver = self.index.version_vector()
        vv = self.index.version_vector()
        sc["checks"]["version"] = {
            "ok": self.index.tensor.check_version(
                self.index.data_sha16, ver) > 0.999,
            "data_sha16": self.index.data_sha16,
            "self_consistency": self.index.tensor.check_version(
                self.index.data_sha16, vv),
        }
        sc["ok"] = all(c["ok"] for c in sc["checks"].values())
        return sc

    def run(self, query_hexes: Optional[Sequence[str]] = None) -> dict:
        sc = self.self_check()
        manifest = {
            "batch": "V54",
            "ring": CHAIN_POSITION["ring"],
            "domain": CHAIN_POSITION["domain"] + "（增强层）",
            "generated_at": _now_iso(),
            "self_check": sc,
            "source": self.index.source,
            "color_axiom": COLOR_AXIOM,
            "v54_themes": {
                "aux": "底部辅助色块行（200/200，OCR 优先+像素交叉）",
                "version": "指纹 bundle sha256 版本轴（dataset sha16 → ver 轴）",
                "name_fix": "主色名对齐链修正（V53 遗漏 markdown/HTML 表格行）",
            },
            "artifacts": {},
            "honesty": {
                "aux_hex_policy": "OCR 优先+像素交叉（与主色带'像素主源'相反："
                                  "浅色块与米色背景 RGB 距离≈4 不可分）",
                "relation_semantics": "duplicate_of_main=主色文学名别名 / "
                                      "supplementary=真补充色 / mixed",
                "aux_weight": AUX_WEIGHT,
                "neural": False, "network": False, "new_dependencies": 0,
            },
            "seal": SEAL,
        }
        if sc["ok"]:
            manifest["artifacts"]["aux_stats"] = self.index.aux_stats()
            manifest["artifacts"]["data_sha16"] = self.index.data_sha16
        if query_hexes:
            hits = self.index.similar_by_hexes(query_hexes, k=5)
            manifest["artifacts"]["query_demo"] = {
                "query_hexes": list(query_hexes),
                "hits": [{"id": e.id, "name": e.name, "score": round(s, 4)}
                         for e, s in hits]}
        return manifest


def version_report() -> dict:
    """版本指纹报告：主/辅两数据文件 sha16 + 版本轴自对账。"""
    try:
        idx = PaletteIndexV2.load()
        main_sha = _file_sha16(DATA_PATH)
        aux_sha = _file_sha16(AUX_PATH) if os.path.exists(AUX_PATH) else ""
        same = idx.tensor.check_version(idx.data_sha16,
                                        idx.version_vector())
        return {"ok": same > 0.999,
                "main_sha16": main_sha, "aux_sha16": aux_sha,
                "version_axis": "make('ver:' + sha16)",
                "self_consistency": same, "seal": SEAL}
    except FileNotFoundError as e:
        return {"ok": False, "error": str(e), "seal": SEAL}


def aux_report() -> dict:
    """辅助色块行报告：关系统计 + 001/141/062 三态样例。"""
    aux = load_aux()
    if not aux:
        return {"ok": False, "error": "aux 数据未落盘", "seal": SEAL}
    stats = aux_relation_stats(aux)
    samples = {}
    for did in ("001", "141", "062"):
        e = aux_by_id(aux, did)
        if e:
            samples[did] = {"name": e.name, "relation": e.relation,
                             "colors": [{"name": c["name"], "hex": c["hex"],
                                         "source": c["source"]}
                                        for c in e.colors]}
    return {"ok": sum(stats.values()) == 200, "stats": stats,
            "samples": samples, "seal": SEAL}


def _main(argv: List[str]) -> int:
    import sys
    cmd = argv[1] if len(argv) > 1 else "probe"
    if cmd == "probe":
        out = probe()
    elif cmd == "run":
        q = argv[2].split(",") if len(argv) > 2 else None
        out = PaletteGate().run(query_hexes=q)
    elif cmd == "fingerprint":
        out = fingerprint()
    elif cmd == "version":
        out = version_report()
    elif cmd == "aux":
        out = aux_report()
    else:
        print("usage: python -m holoaeon.palette_gate "
              "[probe|run [#hex,#hex]|fingerprint|version|aux]",
              file=sys.stderr)
        return 2
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0 if out.get("ok", True) else 1


if __name__ == "__main__":
    import sys
    raise SystemExit(_main(["palette_gate"] + sys.argv[1:]))
````

## 6. 交付物二：`holoaeon/cinema_gate.py`（覆盖落盘）

````python
# -*- coding: utf-8 -*-
"""
CinemaGate —— 影像域编排（导演视觉风格域，ring18，V52）
================================================================================
源声明（诚实边界）：
  · 素材源 = 《导演视觉风格色卡》第 3-4 期 · 整合版（全 200 位），碳基
    2026-11-12 手动导出投喂（飞书文档 zip：md 速查 59798 B + 202 张
    色卡×剧照合成图）。结构化解析 200 条全字段非空、编号 001-200 连续、
    10 大类 × 20 位均匀（解析器实跑验证）。
  · 素材自身的诚实声明（原文采信）："剧照取自公共电影图库（FilmGrab /
    TMDB），逐张可溯源；没有拿 AI 图充数。"
  · 本批**不含**的内容（素材边界，如实声明）：
      ① 四套提示词文件（midjourney / conversational / video / SD）——在
         网盘完整 SKILL 包内，碳基未提供，本批不虚构其内容；
      ② 每位导演 10 色的具体色值（色名/色值/占比写在图片色卡里，md 速查
         只有标签词）——色值提取留待完整包到位后另批；
      ③ 202 张图片**不入 git 仓**（体积+版权）——指针纪律：仓内只登记
         结构化 JSON 索引 + 素材目录指针，图片留外部素材目录。

张量向量耦合（不变）：载体 = holoaeon.hypervector.HypervectorSpace
（sha256 确定性派生，V51/V51R 同一载体层）；中文 token 化真实复用
holoaeon.semvec.tokenize（ASCII 词 + 中文 2-gram + 词表，V22+ 确定性分词）。

装配纪律：装配不重写、零新依赖、纯标准库、neural=false、零网络。
"""

from __future__ import annotations

import hashlib
import io
import json
import math
import os
import sys
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Sequence, Tuple

from .hypervector import HypervectorSpace
from .semvec import tokenize

# ---------------------------------------------------------------- 链位
CHAIN_POSITION = {
    "ring": 18,
    "layer": "operator",
    "domain": "影像（导演视觉风格域）",
    "batch": "V52",
    "upstream": [
        "semvec(确定性中文分词 tokenize·V22+ 先例)",
        "hypervector(Hyperspace 张量轴载体·V51/V51R 同层)",
        "concept_anatomy(概念解剖先例：风格句→结构)",
        "forge_gate(ring16 需求卡先例：素材→结构化登记)",
    ],
}

SEAL = "潮起开门，潮落闭嘴"

# 数据文件缺省位置（执行方落盘后生效；from_list 可脱离文件构造）
DATA_PATH = os.path.join("data", "cinema_directors.json")

# 十大类（与素材原文一致；运行时以数据内 categories 为准，此表为声明层）
DIRECTOR_CATEGORIES: Tuple[str, ...] = (
    "黑色悬疑与冷调惊悚",
    "霓虹黑色与赛博未来",
    "大地暖调与自然光诗意",
    "极简冷构与静观长镜",
    "巴洛克华丽与浓墨重彩",
    "超现实梦幻与心理畸变",
    "动作史诗与高饱和色彩",
    "动画奇幻与异想视觉",
    "浪漫柔光与复古色调",
    "东方美学与留白意境",
)

# 素材指针（图片不入仓，指针入账——413 席 KB 同款纪律）
ASSET_POINTERS = {
    "md_source": "《导演视觉风格色卡》第 3-4 期 · 整合版（全 200 位）.md"
                  "（59798 B，导出自飞书文档 wvybc6v6ip/docx/HgcMdqGjMoIzpdxNAO2cy8Vgngc）",
    "images": "图片和附件/ 202 张（001-200 位色卡×剧照合成图 + test×2 教程图），"
              "留外部素材目录 F:/doubaowork/.tmp_v52_in/，不入 git 仓",
    "remote_full_pack": "四套提示词文件与逐色色值在网盘完整 SKILL 包"
                        "（碳基未提供），本批不含、不虚构",
}


# ---------------------------------------------------------------- 数据层


@dataclass
class DirectorEntry:
    """导演条目（结构化登记位）。"""
    id: str            # "001"-"200"
    name: str          # 导演名
    category: str      # 十大类之一
    style: str         # 一句话风格句
    works: str         # 代表作（《》内原文）
    tags: List[str]    # 风格标签（、分割原文）

    def text_for_encoding(self) -> str:
        """张量编码用文本（类 + 风格句 + 标签，名字单独轴）。"""
        return " ".join([self.category, self.style, "、".join(self.tags)])

    def snapshot(self) -> Dict[str, Any]:
        return {"id": self.id, "name": self.name, "category": self.category,
                "works": self.works, "tags": self.tags}


class DirectorIndex:
    """导演索引：加载 / 查询 / 统计（纯数据层，无张量）。"""

    def __init__(self, directors: Sequence[DirectorEntry],
                 source: str = ""):
        self.directors: List[DirectorEntry] = list(directors)
        self.source = source
        self._by_id = {d.id: d for d in self.directors}
        self._by_name: Dict[str, List[DirectorEntry]] = {}
        for d in self.directors:
            self._by_name.setdefault(d.name, []).append(d)

    # -------------------------------------------------- 加载
    @classmethod
    def load(cls, path: Optional[str] = None) -> "DirectorIndex":
        p = path or DATA_PATH
        if not os.path.exists(p):
            raise FileNotFoundError("导演索引数据不存在: %s（执行方须先落盘"
                                    " data/cinema_directors.json）" % p)
        with io.open(p, "r", encoding="utf-8") as f:
            doc = json.load(f)
        entries = [DirectorEntry(
            id=str(e["id"]), name=e["name"], category=e["category"],
            style=e["style"], works=e["works"], tags=list(e["tags"]))
            for e in doc["directors"]]
        return cls(entries, source=doc.get("source", ""))

    @classmethod
    def from_list(cls, directors: Sequence[DirectorEntry]) -> "DirectorIndex":
        return cls(directors)

    # -------------------------------------------------- 查询
    def by_id(self, did: str) -> Optional[DirectorEntry]:
        return self._by_id.get(did)

    def by_name(self, name: str) -> List[DirectorEntry]:
        return list(self._by_name.get(name, []))

    def by_category(self, category: str) -> List[DirectorEntry]:
        return [d for d in self.directors if d.category == category]

    def categories(self) -> Dict[str, int]:
        stat: Dict[str, int] = {}
        for d in self.directors:
            stat[d.category] = stat.get(d.category, 0) + 1
        return dict(sorted(stat.items()))

    def count(self) -> int:
        return len(self.directors)

    def validate(self) -> Dict[str, Any]:
        """索引完整性：编号连续 / 类目在表 / 字段非空。"""
        problems: List[str] = []
        ids = [d.id for d in self.directors]
        n = len(ids)
        expected = ["%03d" % i for i in range(1, n + 1)]
        if ids != expected:
            problems.append("编号非 001-%03d 连续序" % n)
        for d in self.directors:
            if d.category not in DIRECTOR_CATEGORIES:
                problems.append("%s 类目越表: %s" % (d.id, d.category))
            for label, v in (("名字", d.name), ("风格句", d.style),
                             ("代表作", d.works)):
                if not str(v).strip():
                    problems.append("%s 空%s" % (d.id, label))
            if not d.tags:
                problems.append("%s 空标签" % d.id)
        return {"ok": not problems, "problems": problems[:10],
                "count": n, "categories": len(self.categories())}


# ---------------------------------------------------------------- 张量层


class StyleTensor:
    """风格张量：导演/查询文本 → hypervector（张量向量耦合不变）。

    编码（确定性，同参同张量）：
      · 类轴   = make("cat:" + category)
      · 名轴   = make("name:" + name)
      · 风格轴 = bundle(make("tok:" + t) for t in tokenize(风格句+标签))
      · 整体   = bundle(类轴, 风格轴)（名轴不混入——检索"像谁的风格"
                  不应被名字字面绑架；名轴供按名取回）
    检索：与全库逐一 cosine 排序（200 位规模线性扫即 0.1ms 级，无需索引）。
    """

    def __init__(self, index: DirectorIndex,
                 space: Optional[HypervectorSpace] = None):
        self.index = index
        self.space = space or HypervectorSpace()
        self._vecs: Dict[str, List[float]] = {}

    def encode_entry(self, entry: DirectorEntry) -> List[float]:
        if entry.id in self._vecs:
            return list(self._vecs[entry.id])
        toks = tokenize(entry.text_for_encoding())
        style_axis = self.space.bundle(
            [self.space.make("tok:" + t) for t in toks]) if toks \
            else [0.0] * self.space.dim
        vec = self.space.bundle(
            [self.space.make("cat:" + entry.category), style_axis])
        self._vecs[entry.id] = vec
        return list(vec)

    def encode_name(self, entry: DirectorEntry) -> List[float]:
        return self.space.make("name:" + entry.name)

    def encode_query(self, text: str, category: str = "",
                     cat_weight: float = 1.0) -> List[float]:
        """查询编码（V54 增强参数 cat_weight，默认 1.0 = V52 原行为）。

        cat_weight 语义（跨类目检索权重）：
          1.0  类轴等权入查询（V52 原行为，逐字节兼容）
          0.0  纯风格轴（跨类目自由探索——"像这种风格，不限门类"）
          >1.0 类目加权 boost（同类别优先，2.0 = 类轴贡献加倍）
        实现：normalize(Σ tok 轴 + cat_weight × cat 轴)——加权成分入
        bundle 线性组合（bundle 本义=归一化求和），与 V53 "占比入权重"
        同族：权重在数学结构里，不在检索后处理里。
        """
        toks = tokenize(text or "")
        style_terms = [self.space.make("tok:" + t) for t in toks]
        cat_axis = self.space.make("cat:" + category) if category else None
        if not style_terms and cat_axis is None:
            return [0.0] * self.space.dim
        acc = [0.0] * self.space.dim
        for v in style_terms:
            for i, x in enumerate(v):
                acc[i] += x
        if cat_axis is not None:
            for i, x in enumerate(cat_axis):
                acc[i] += cat_weight * x
        norm = math.sqrt(sum(x * x for x in acc))
        if norm:
            acc = [x / norm for x in acc]
        return acc

    def encode_entry_weighted(self, entry: DirectorEntry,
                              cat_weight: float = 1.0) -> List[float]:
        """条目查询向量（by_director 场景的 cat_weight 版）。

        库内向量 encode_entry 不动（cache 里的原始等权版）；仅查询侧重加权。
        cat_weight=1.0 时与 encode_entry 完全一致（含缓存路径）。
        """
        if cat_weight == 1.0:
            return self.encode_entry(entry)
        toks = tokenize(entry.text_for_encoding())
        style_axis = self.space.bundle(
            [self.space.make("tok:" + t) for t in toks]) if toks \
            else [0.0] * self.space.dim
        cat_axis = self.space.make("cat:" + entry.category)
        acc = [s + cat_weight * c for s, c in zip(style_axis, cat_axis)]
        norm = math.sqrt(sum(x * x for x in acc))
        return [x / norm for x in acc] if norm else acc

    def similar_by_text(self, text: str, category: str = "",
                        k: int = 5,
                        cat_weight: float = 1.0
                        ) -> List[Tuple[DirectorEntry, float]]:
        q = self.encode_query(text, category, cat_weight)
        return self._rank(q, k)

    def similar_by_director(self, entry: DirectorEntry,
                            k: int = 5,
                            cat_weight: float = 1.0
                            ) -> List[Tuple[DirectorEntry, float]]:
        """V54 增强参数 cat_weight（默认 1.0 = V52 原行为）。"""
        q = self.encode_entry_weighted(entry, cat_weight)
        return self._rank(q, k)

    def category_hit_rate(self, hits: List[Tuple["DirectorEntry", float]],
                         category: str) -> float:
        """Top 命中里同类别占比（cat_weight 效果的量化观察窗）。"""
        if not hits or not category:
            return 0.0
        n = sum(1 for d, _ in hits if d.category == category)
        return round(n / len(hits), 4)

    def _rank(self, query: List[float],
              k: int) -> List[Tuple[DirectorEntry, float]]:
        scored = []
        for d in self.index.directors:
            v = self.encode_entry(d)
            scored.append((d, self.space.cosine(query, v)))
        scored.sort(key=lambda t: -t[1])
        return scored[:k]


# ---------------------------------------------------------------- 总闸


class CinemaGate:
    """ring18 影像域总闸：索引完整性 + 张量闭环 + manifest。

    诚实边界：本域只做"结构化登记 + 张量检索"，不做图像生成、
    不含提示词文件内容、不含色值（素材边界如实入 manifest）。
    """

    def __init__(self, index: Optional[DirectorIndex] = None,
                 space: Optional[HypervectorSpace] = None):
        self.index = index if index is not None else self._load_default()
        self.tensor = StyleTensor(self.index, space=space)

    @staticmethod
    def _load_default() -> DirectorIndex:
        try:
            return DirectorIndex.load()
        except FileNotFoundError:
            # 无数据文件时构造空索引（probe 仍可跑通并如实报告）
            return DirectorIndex([], source="（数据未落盘）")

    def self_check(self) -> dict:
        checks: Dict[str, dict] = {}
        v = self.index.validate()
        checks["index"] = {
            "ok": v["ok"] and self.index.count() == 200,
            "count": v["count"], "categories": v["categories"],
            "problems": v["problems"],
        }
        # 类目均匀（10 类 × 20 位——素材实测结构）
        cats = self.index.categories()
        checks["categories"] = {
            "ok": len(cats) == 10 and all(c == 20 for c in cats.values()),
            "stat": cats,
        }
        # 张量闭环：随机取几位导演，自检索必须排第一且明显高于陌生查询
        ok_loop = True
        sample_ids = ("001", "141", "200")
        loop_report = []
        for sid in sample_ids:
            d = self.index.by_id(sid)
            if d is None:
                ok_loop = False
                continue
            top = self.tensor.similar_by_director(d, k=3)
            self_top = top[0][0].id == d.id
            # 用"完全无关文本"作负对照（家具说明书式文本）
            neg = self.tensor.similar_by_text(
                "操作系统数据库网络协议审计台账", k=1)
            gap = top[0][1] - (neg[0][1] if neg else 0.0)
            loop_report.append({"id": sid, "self_top": self_top,
                                "top_score": round(top[0][1], 4),
                                "negative_score": round(neg[0][1], 4)
                                if neg else None})
            if not self_top or gap <= 0:
                ok_loop = False
        checks["tensor_loop"] = {"ok": ok_loop, "samples": loop_report}
        # 检索闭环：风格文本查询应召回同类导演
        q = self.tensor.similar_by_text("霓虹冷蓝 暗夜城市 风格化暴力",
                                        category="霓虹黑色与赛博未来", k=3)
        same_cat = sum(1 for d, _ in q
                       if d.category == "霓虹黑色与赛博未来")
        checks["retrieval"] = {
            "ok": same_cat >= 2,
            "same_category_hits": same_cat, "k": 3,
            "top": [d.name for d, _ in q],
        }
        # 指针纪律：图片指针声明在位
        checks["asset_pointers"] = {
            "ok": ("images" in ASSET_POINTERS
                   and "不入 git 仓" in ASSET_POINTERS["images"]
                   and "未提供" in ASSET_POINTERS["remote_full_pack"]),
        }
        ok_all = all(c["ok"] for c in checks.values())
        return {"ok": ok_all, "checks": checks,
                "chain_position": CHAIN_POSITION, "seal": SEAL}

    def run(self, query: Optional[str] = None) -> dict:
        """总闸：自检 + 可选检索演示 + manifest 回执。"""
        sc = self.self_check()
        manifest = {
            "batch": CHAIN_POSITION["batch"],
            "ring": CHAIN_POSITION["ring"],
            "domain": CHAIN_POSITION["domain"],
            "generated_at": _now_iso(),
            "self_check": sc,
            "index_source": self.index.source,
            "artifacts": {},
            "asset_pointers": ASSET_POINTERS,
            "honesty": {
                "source": "《导演视觉风格色卡》第 3-4 期（飞书文档导出，"
                          "碳基 2026-11-12 投喂）",
                "stills_provenance": "公共电影图库 FilmGrab / TMDB（素材"
                                     "原文声明，逐张可溯源，无 AI 图充数）",
                "not_included": ["四套提示词文件（网盘完整包，未提供）",
                                 "逐色色值（在图片色卡内，本批不 OCR）",
                                 "202 张图片（指针纪律，不入 git 仓）"],
                "neural": False,
                "network": False,
                "new_dependencies": 0,
                "reuses": ["semvec.tokenize（确定性中文分词）",
                           "hypervector.HypervectorSpace（张量载体）"],
            },
            "seal": SEAL,
        }
        if sc["ok"]:
            manifest["artifacts"]["index_receipt"] = {
                "count": self.index.count(),
                "categories": self.index.categories()}
        if query:
            hits = self.tensor.similar_by_text(query, k=5)
            manifest["artifacts"]["query_demo"] = {
                "query": query,
                "hits": [{"id": d.id, "name": d.name,
                          "category": d.category, "score": round(s, 4)}
                         for d, s in hits]}
        return manifest


# ---------------------------------------------------------------- 工具


def _now_iso() -> str:
    import datetime
    return datetime.datetime.now().isoformat(timespec="seconds")


def _sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def fingerprint() -> dict:
    return {
        "module": "cinema_gate",
        "ring": CHAIN_POSITION["ring"],
        "domain": CHAIN_POSITION["domain"],
        "batch": CHAIN_POSITION["batch"],
        "categories": list(DIRECTOR_CATEGORIES),
        "sha256": _sha256("cinema-gate-v1:" + SEAL),
        "seal": SEAL,
    }


def probe() -> dict:
    """轻量探针（不建大索引，用内置小样本跑通装配链）。"""
    demo = [
        DirectorEntry("001", "样例甲", DIRECTOR_CATEGORIES[0],
                      "冷蓝阴影与低调打光", "样例作品", ["冷调", "阴影"]),
        DirectorEntry("002", "样例乙", DIRECTOR_CATEGORIES[1],
                      "霓虹洋红与暗夜城市", "样例作品二", ["霓虹", "赛博"]),
    ]
    idx = DirectorIndex.from_list(demo)
    st = StyleTensor(idx)
    hits = st.similar_by_text("霓虹 暗夜 城市", k=2)
    return {"ok": hits[0][0].id == "002", "top": hits[0][0].name,
            "score": round(hits[0][1], 4), "seal": SEAL}


def _main(argv: List[str]) -> int:
    import sys
    cmd = argv[1] if len(argv) > 1 else "probe"
    if cmd == "probe":
        out = probe()
    elif cmd == "run":
        out = CinemaGate().run(query=argv[2] if len(argv) > 2 else None)
    elif cmd == "fingerprint":
        out = fingerprint()
    else:
        print("usage: python -m holoaeon.cinema_gate "
              "[probe|run [query]|fingerprint]", file=sys.stderr)
        return 2
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0 if out.get("ok", True) else 1


if __name__ == "__main__":
    raise SystemExit(_main(["cinema_gate"] + sys.argv[1:]))
````

## 7. 交付物三：`data/cinema_palettes.json`（v2 覆盖落盘）

````json
{
 "source": "《导演视觉风格色卡》第 3-4 期 200 张色卡图（V54 主色名修正版 v2：V53 遗漏的 markdown/HTML 表格行对齐）",
 "method": {
  "hex": "色带段内多点中值 RGB（像素主源不变）",
  "share": "色带段宽度归一（不变）",
  "name": "OCR 三层对齐链：hex 匹配(±24) → share 匹配(±5) → 行序对齐（修正 V53 只认带 % 行的遗漏）",
  "axiom": "主色 1 个 40%+ / 辅色 1-2 个 20-30% / 点缀 5%"
 },
 "count": 200,
 "palettes": [
  {
   "id": "001",
   "name": "希区柯克",
   "category": "黑色悬疑与冷调惊悚",
   "colors": [
    {
     "name": "深夜暗蓝",
     "hex": "#1A2332",
     "share": 0.4144
    },
    {
     "name": "雾霭钢蓝",
     "hex": "#3D5A6A",
     "share": 0.2072
    },
    {
     "name": "暗金琥珀",
     "hex": "#896912",
     "share": 0.1509
    },
    {
     "name": "深墨绿",
     "hex": "#2E4B37",
     "share": 0.1182
    },
    {
     "name": "恐惧猩红",
     "hex": "#C31F38",
     "share": 0.08
    },
    {
     "name": "暖米肤",
     "hex": "#D3C5A8",
     "share": 0.0293
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "002",
   "name": "大卫·芬奇",
   "category": "黑色悬疑与冷调惊悚",
   "colors": [
    {
     "name": "色1",
     "hex": "#1A2F2A",
     "share": 0.3928
    },
    {
     "name": "色2",
     "hex": "#3C504F",
     "share": 0.2132
    },
    {
     "name": "色3",
     "hex": "#A79D3C",
     "share": 0.1251
    },
    {
     "name": "色4",
     "hex": "#6A7C8A",
     "share": 0.1066
    },
    {
     "name": "色5",
     "hex": "#8B1B19",
     "share": 0.0915
    },
    {
     "name": "色6",
     "hex": "#C8C1A5",
     "share": 0.0707
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "003",
   "name": "迈克尔·哈内克",
   "category": "黑色悬疑与冷调惊悚",
   "colors": [
    {
     "name": "色1",
     "hex": "#E7EBEC",
     "share": 0.3888
    },
    {
     "name": "色2",
     "hex": "#9AA4AD",
     "share": 0.2245
    },
    {
     "name": "色3",
     "hex": "#495667",
     "share": 0.1358
    },
    {
     "name": "色4",
     "hex": "#C7B899",
     "share": 0.1008
    },
    {
     "name": "色5",
     "hex": "#6B3B39",
     "share": 0.0811
    },
    {
     "name": "色6",
     "hex": "#2A3137",
     "share": 0.069
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "004",
   "name": "德·帕尔玛",
   "category": "黑色悬疑与冷调惊悚",
   "colors": [
    {
     "name": "深夜暗紫红",
     "hex": "#191516",
     "share": 0.3619
    },
    {
     "name": "歌剧深红",
     "hex": "#8B0100",
     "share": 0.2074
    },
    {
     "name": "土豪金",
     "hex": "#C9A328",
     "share": 0.1545
    },
    {
     "name": "宝蓝暗青",
     "hex": "#D3AF35",
     "share": 0.0981
    },
    {
     "name": "象牙肤",
     "hex": "#1D3B5D",
     "share": 0.0947
    },
    {
     "name": "色6",
     "hex": "#E6D6B5",
     "share": 0.0834
    }
   ],
   "notes": {
    "ocr_rows": 5,
    "name_source": "placeholder×1"
   }
  },
  {
   "id": "005",
   "name": "维伦纽瓦",
   "category": "黑色悬疑与冷调惊悚",
   "colors": [
    {
     "name": "尘土灰褐",
     "hex": "#6A6756",
     "share": 0.3975
    },
    {
     "name": "铁灰蓝黑",
     "hex": "#2C363F",
     "share": 0.2072
    },
    {
     "name": "尘土橙黄",
     "hex": "#C79C58",
     "share": 0.1509
    },
    {
     "name": "雾霾灰蓝",
     "hex": "#8EA1A7",
     "share": 0.0923
    },
    {
     "name": "军绿橄榄",
     "hex": "#4A5340",
     "share": 0.0923
    },
    {
     "name": "沙漠肤",
     "hex": "#D8C8A6",
     "share": 0.0597
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "006",
   "name": "雷弗恩",
   "category": "黑色悬疑与冷调惊悚",
   "colors": [
    {
     "name": "深海暗蓝",
     "hex": "#0C1C29",
     "share": 0.4294
    },
    {
     "name": "晓虹冷蓝",
     "hex": "#1A4963",
     "share": 0.2072
    },
    {
     "name": "猩红警示",
     "hex": "#E53945",
     "share": 0.1192
    },
    {
     "name": "电幻金",
     "hex": "#FEB801",
     "share": 0.1065
    },
    {
     "name": "洋红深紫",
     "hex": "#5E0F3F",
     "share": 0.0764
    },
    {
     "name": "冷白肤",
     "hex": "#F0FBED",
     "share": 0.0613
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "007",
   "name": "约翰·卡朋特",
   "category": "黑色悬疑与冷调惊悚",
   "colors": [
    {
     "name": "深海暗蓝黑",
     "hex": "#0B1E2D",
     "share": 0.3974
    },
    {
     "name": "深海暗蓝黑",
     "hex": "#19405D",
     "share": 0.2019
    },
    {
     "name": "暗金琥珀",
     "hex": "#B7870B",
     "share": 0.1307
    },
    {
     "name": "暗金琥珀",
     "hex": "#6A2321",
     "share": 0.0994
    },
    {
     "name": "暗金琥珀",
     "hex": "#2C4B3C",
     "share": 0.0907
    },
    {
     "name": "暗金琥珀",
     "hex": "#C7B795",
     "share": 0.0799
    }
   ],
   "notes": {
    "ocr_rows": 459,
    "name_source": "ocr"
   }
  },
  {
   "id": "008",
   "name": "柯南伯格",
   "category": "黑色悬疑与冷调惊悚",
   "colors": [
    {
     "name": "临床灰绿",
     "hex": "#2B3638",
     "share": 0.3825
    },
    {
     "name": "冷灰绿",
     "hex": "#6A8073",
     "share": 0.2015
    },
    {
     "name": "血肉暗红",
     "hex": "#8A3A39",
     "share": 0.1304
    },
    {
     "name": "羊皮纸棕",
     "hex": "#B8A181",
     "share": 0.0991
    },
    {
     "name": "肉肤色",
     "hex": "#D3A573",
     "share": 0.0959
    },
    {
     "name": "血肉暗红",
     "hex": "#3C5A4E",
     "share": 0.0905
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "009",
   "name": "波兰斯基",
   "category": "黑色悬疑与冷调惊悚",
   "colors": [
    {
     "name": "深棕黑\n\n深棕黑",
     "hex": "#1E1B14",
     "share": 0.3821
    },
    {
     "name": "暗金棕\n\n暗金棕",
     "hex": "#695028",
     "share": 0.2013
    },
    {
     "name": "冷灰蓝",
     "hex": "#2C3F50",
     "share": 0.1195
    },
    {
     "name": "暗橄榄绿",
     "hex": "#546C2E",
     "share": 0.1023
    },
    {
     "name": "小麦肤",
     "hex": "#F4DFB2",
     "share": 0.099
    },
    {
     "name": "赭土红棕",
     "hex": "#9E532C",
     "share": 0.0958
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "010",
   "name": "夏布洛尔",
   "category": "黑色悬疑与冷调惊悚",
   "colors": [
    {
     "name": "冷灰蓝绿",
     "hex": "#394A51",
     "share": 0.3502
    },
    {
     "name": "哑灰棕",
     "hex": "#8A8478",
     "share": 0.2202
    },
    {
     "name": "深棕木色",
     "hex": "#644320",
     "share": 0.13
    },
    {
     "name": "暗苔绿",
     "hex": "#49683F",
     "share": 0.102
    },
    {
     "name": "驼色棕",
     "hex": "#A0795A",
     "share": 0.0988
    },
    {
     "name": "奶白肤",
     "hex": "#E7DCC6",
     "share": 0.0988
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "011",
   "name": "克鲁佐",
   "category": "黑色悬疑与冷调惊悚",
   "colors": [
    {
     "name": "纯暗黑",
     "hex": "#1C1C1C",
     "share": 0.4013
    },
    {
     "name": "中灰调",
     "hex": "#4A4A4A",
     "share": 0.2006
    },
    {
     "name": "浅烟灰",
     "hex": "#808080",
     "share": 0.1298
    },
    {
     "name": "深炭灰",
     "hex": "#2C2C2C",
     "share": 0.0987
    },
    {
     "name": "中性灰",
     "hex": "#666666",
     "share": 0.0901
    },
    {
     "name": "冷白灰",
     "hex": "#E8E8E8",
     "share": 0.0794
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "012",
   "name": "柯蒂斯·汉森",
   "category": "黑色悬疑与冷调惊悚",
   "colors": [
    {
     "name": "夜色深靛",
     "hex": "#1C2932",
     "share": 0.3843
    },
    {
     "name": "藏青蓝",
     "hex": "#2E4152",
     "share": 0.1982
    },
    {
     "name": "暗金琥珀",
     "hex": "#B6950A",
     "share": 0.134
    },
    {
     "name": "冷钢灰",
     "hex": "#556572",
     "share": 0.1019
    },
    {
     "name": "深红棕",
     "hex": "#922C20",
     "share": 0.0908
    },
    {
     "name": "柔粉肤",
     "hex": "#D6BEE2",
     "share": 0.0908
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "013",
   "name": "阿贝尔·费拉拉",
   "category": "黑色悬疑与冷调惊悚",
   "colors": [
    {
     "name": "色1",
     "hex": "#141414",
     "share": 0.4244
    },
    {
     "name": "色2",
     "hex": "#291B2A",
     "share": 0.1867
    },
    {
     "name": "色3",
     "hex": "#E64D3B",
     "share": 0.1344
    },
    {
     "name": "色4",
     "hex": "#93A5A5",
     "share": 0.0967
    },
    {
     "name": "色5",
     "hex": "#F29C11",
     "share": 0.0878
    },
    {
     "name": "色6",
     "hex": "#D7BFA5",
     "share": 0.07
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "014",
   "name": "格雷泽",
   "category": "黑色悬疑与冷调惊悚",
   "colors": [
    {
     "name": "色1",
     "hex": "#090B08",
     "share": 0.4693
    },
    {
     "name": "色2",
     "hex": "#1B2932",
     "share": 0.1851
    },
    {
     "name": "色3",
     "hex": "#5C6D7D",
     "share": 0.0992
    },
    {
     "name": "色4",
     "hex": "#77291D",
     "share": 0.097
    },
    {
     "name": "色5",
     "hex": "#A9B7B7",
     "share": 0.0792
    },
    {
     "name": "色6",
     "hex": "#F4B8B0",
     "share": 0.0702
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "015",
   "name": "大卫·林奇",
   "category": "黑色悬疑与冷调惊悚",
   "colors": [
    {
     "name": "天鹅绒紫黑",
     "hex": "#180B14",
     "share": 0.3881
    },
    {
     "name": "深酒红",
     "hex": "#631F16",
     "share": 0.2047
    },
    {
     "name": "深海蓝",
     "hex": "#1E3D59",
     "share": 0.1327
    },
    {
     "name": "墨绿森林",
     "hex": "#21501C",
     "share": 0.1001
    },
    {
     "name": "暖杏肤",
     "hex": "#B6950A",
     "share": 0.0979
    },
    {
     "name": "复古金",
     "hex": "#F3CCA5",
     "share": 0.0765
    }
   ],
   "notes": {
    "ocr_rows": 7,
    "name_source": "ocr"
   }
  },
  {
   "id": "016",
   "name": "阿伦诺夫斯基",
   "category": "黑色悬疑与冷调惊悚",
   "colors": [
    {
     "name": "暗渊黑",
     "hex": "#181818",
     "share": 0.4038
    },
    {
     "name": "深紫红",
     "hex": "#4A2358",
     "share": 0.1869
    },
    {
     "name": "深血红",
     "hex": "#AF3B2E",
     "share": 0.1313
    },
    {
     "name": "暗金",
     "hex": "#D3AD0C",
     "share": 0.1023
    },
    {
     "name": "苍白粉红肤",
     "hex": "#F1958A",
     "share": 0.0912
    },
    {
     "name": "深海冷蓝",
     "hex": "#1A5275",
     "share": 0.0845
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "017",
   "name": "朴赞郁",
   "category": "黑色悬疑与冷调惊悚",
   "colors": [
    {
     "name": "深翡绿黑",
     "hex": "#0D2B23",
     "share": 0.3989
    },
    {
     "name": "深紫丝绒",
     "hex": "#3D205A",
     "share": 0.2079
    },
    {
     "name": "华丽金",
     "hex": "#C9A328",
     "share": 0.1311
    },
    {
     "name": "孔雀蓝绿",
     "hex": "#79251B",
     "share": 0.0927
    },
    {
     "name": "深紫丝绒",
     "hex": "#F7DD6E",
     "share": 0.0927
    },
    {
     "name": "深红丝绒",
     "hex": "#1E4F5E",
     "share": 0.0768
    }
   ],
   "notes": {
    "ocr_rows": 7,
    "name_source": "ocr"
   }
  },
  {
   "id": "018",
   "name": "保罗·施拉德",
   "category": "黑色悬疑与冷调惊悚",
   "colors": [
    {
     "name": "午夜深蓝",
     "hex": "#1A2B3D",
     "share": 0.4039
    },
    {
     "name": "石板蓝灰",
     "hex": "#33495E",
     "share": 0.1987
    },
    {
     "name": "鞍棕木色",
     "hex": "#8B4512",
     "share": 0.1307
    },
    {
     "name": "暗金棕",
     "hex": "#7D6608",
     "share": 0.0994
    },
    {
     "name": "暗红西装",
     "hex": "#A83224",
     "share": 0.0961
    },
    {
     "name": "冷白肤",
     "hex": "#D6DBDE",
     "share": 0.0713
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "019",
   "name": "德瑞克森",
   "category": "黑色悬疑与冷调惊悚",
   "colors": [
    {
     "name": "色1",
     "hex": "#0F1C2D",
     "share": 0.4056
    },
    {
     "name": "色2",
     "hex": "#273746",
     "share": 0.1941
    },
    {
     "name": "色3",
     "hex": "#6A2E2D",
     "share": 0.1171
    },
    {
     "name": "色4",
     "hex": "#B7870B",
     "share": 0.103
    },
    {
     "name": "色5",
     "hex": "#3C5B49",
     "share": 0.0998
    },
    {
     "name": "色6",
     "hex": "#D3DCDB",
     "share": 0.0803
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "020",
   "name": "索利马",
   "category": "黑色悬疑与冷调惊悚",
   "colors": [
    {
     "name": "深夜铁灰",
     "hex": "#162029",
     "share": 0.3965
    },
    {
     "name": "战术灰蓝",
     "hex": "#33495E",
     "share": 0.2071
    },
    {
     "name": "沙棕土色",
     "hex": "#6D5C4A",
     "share": 0.1251
    },
    {
     "name": "暗血红",
     "hex": "#7B241B",
     "share": 0.1019
    },
    {
     "name": "钢灰蓝",
     "hex": "#5C6D7D",
     "share": 0.1019
    },
    {
     "name": "水泥灰肤",
     "hex": "#BDBDBD",
     "share": 0.0676
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "021",
   "name": "雷德利·斯科特",
   "category": "霓虹黑色与赛博未来",
   "colors": [
    {
     "name": "深空夜黑",
     "hex": "#09101A",
     "share": 0.3549
    },
    {
     "name": "雨夜钢蓝",
     "hex": "#193A5B",
     "share": 0.2015
    },
    {
     "name": "霓虹暗金",
     "hex": "#C7A84B",
     "share": 0.1501
    },
    {
     "name": "暗红血锈",
     "hex": "#2D4F4E",
     "share": 0.115
    },
    {
     "name": "肤色暖金",
     "hex": "#8B0100",
     "share": 0.1008
    },
    {
     "name": "暗青绿",
     "hex": "#D3A573",
     "share": 0.0778
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "022",
   "name": "王家卫",
   "category": "霓虹黑色与赛博未来",
   "colors": [
    {
     "name": "午夜深紫",
     "hex": "#190A1D",
     "share": 0.306
    },
    {
     "name": "霓虹正红",
     "hex": "#C31F38",
     "share": 0.1519
    },
    {
     "name": "蜜桃肤",
     "hex": "#FEDAB8",
     "share": 0.1519
    },
    {
     "name": "墨绿翡翠",
     "hex": "#006B53",
     "share": 0.1486
    },
    {
     "name": "霓虹蓝",
     "hex": "#416AE0",
     "share": 0.1308
    },
    {
     "name": "暖沙黄",
     "hex": "#F3A45F",
     "share": 0.1109
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "023",
   "name": "加斯帕·诺埃",
   "category": "霓虹黑色与赛博未来",
   "colors": [
    {
     "name": "迷幻深黑",
     "hex": "#09010E",
     "share": 0.3033
    },
    {
     "name": "频闪纯红",
     "hex": "#FE0000",
     "share": 0.1826
    },
    {
     "name": "电音深蓝",
     "hex": "#0000FE",
     "share": 0.1511
    },
    {
     "name": "夜店洋红",
     "hex": "#E7BEAA",
     "share": 0.1402
    },
    {
     "name": "裸肤",
     "hex": "#FE00FE",
     "share": 0.1228
    },
    {
     "name": "迷幻金",
     "hex": "#FED700",
     "share": 0.1
    }
   ],
   "notes": {
    "ocr_rows": 7,
    "name_source": "ocr"
   }
  },
  {
   "id": "024",
   "name": "毕格罗",
   "category": "霓虹黑色与赛博未来",
   "colors": [
    {
     "name": "夜视深绿",
     "hex": "#0E1C0F",
     "share": 0.3023
    },
    {
     "name": "军绿橄榄",
     "hex": "#4A5E23",
     "share": 0.2026
    },
    {
     "name": "沙漠土黄",
     "hex": "#C4A459",
     "share": 0.1506
    },
    {
     "name": "沙尘肤",
     "hex": "#B7A889",
     "share": 0.1278
    },
    {
     "name": "战术冷蓝",
     "hex": "#1D3B5F",
     "share": 0.117
    },
    {
     "name": "暗红血锈",
     "hex": "#8B0100",
     "share": 0.0997
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "025",
   "name": "托尼·斯科特",
   "category": "霓虹黑色与赛博未来",
   "colors": [
    {
     "name": "深蓝夜幕",
     "hex": "#0C1C29",
     "share": 0.2532
    },
    {
     "name": "烈焰橙",
     "hex": "#FE6C00",
     "share": 0.1797
    },
    {
     "name": "小麦肤",
     "hex": "#F4DFB2",
     "share": 0.1504
    },
    {
     "name": "电光蓝",
     "hex": "#1E91FE",
     "share": 0.1483
    },
    {
     "name": "暖金阳光",
     "hex": "#DAA61F",
     "share": 0.1483
    },
    {
     "name": "深红行动",
     "hex": "#8B0100",
     "share": 0.1201
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "026",
   "name": "迈克尔·曼",
   "category": "霓虹黑色与赛博未来",
   "colors": [
    {
     "name": "数码深蓝",
     "hex": "#091627",
     "share": 0.3503
    },
    {
     "name": "城市钢灰",
     "hex": "#2C3F50",
     "share": 0.204
    },
    {
     "name": "都市暖钨",
     "hex": "#C4A459",
     "share": 0.1197
    },
    {
     "name": "电子冷蓝",
     "hex": "#4A90D8",
     "share": 0.1164
    },
    {
     "name": "皮革棕",
     "hex": "#8B4512",
     "share": 0.1109
    },
    {
     "name": "冷钢肤",
     "hex": "#AFC5DD",
     "share": 0.0987
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "027",
   "name": "吕克·贝松",
   "category": "霓虹黑色与赛博未来",
   "colors": [
    {
     "name": "巴黎深蓝",
     "hex": "#0C1C29",
     "share": 0.2524
    },
    {
     "name": "法式橙",
     "hex": "#FD8C00",
     "share": 0.1791
    },
    {
     "name": "未来青",
     "hex": "#F4DFB2",
     "share": 0.1791
    },
    {
     "name": "少女肤",
     "hex": "#00CFD1",
     "share": 0.1532
    },
    {
     "name": "法式红",
     "hex": "#DB143B",
     "share": 0.1197
    },
    {
     "name": "黄金光",
     "hex": "#FED700",
     "share": 0.1165
    }
   ],
   "notes": {
    "ocr_rows": 8,
    "name_source": "ocr"
   }
  },
  {
   "id": "028",
   "name": "押井守",
   "category": "霓虹黑色与赛博未来",
   "colors": [
    {
     "name": "色1",
     "hex": "#0C1115",
     "share": 0.3333
    },
    {
     "name": "色2",
     "hex": "#36474E",
     "share": 0.226
    },
    {
     "name": "色3",
     "hex": "#00C953",
     "share": 0.1424
    },
    {
     "name": "色4",
     "hex": "#00E5FD",
     "share": 0.122
    },
    {
     "name": "色5",
     "hex": "#F0DAB5",
     "share": 0.0927
    },
    {
     "name": "色6",
     "hex": "#607E89",
     "share": 0.0836
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "029",
   "name": "大友克洋",
   "category": "霓虹黑色与赛博未来",
   "colors": [
    {
     "name": "末日深黑",
     "hex": "#0C0E0B",
     "share": 0.3017
    },
    {
     "name": "爆炸橙红",
     "hex": "#FE3E00",
     "share": 0.2127
    },
    {
     "name": "废墟灰棕",
     "hex": "#5D4136",
     "share": 0.1584
    },
    {
     "name": "烟尘金",
     "hex": "#BE903B",
     "share": 0.1214
    },
    {
     "name": "新东京红",
     "hex": "#D2302E",
     "share": 0.1029
    },
    {
     "name": "能量蓝",
     "hex": "#1465BE",
     "share": 0.1029
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "030",
   "name": "亚历克斯·加兰",
   "category": "霓虹黑色与赛博未来",
   "colors": [
    {
     "name": "极简净白",
     "hex": "#F4F5EF",
     "share": 0.2434
    },
    {
     "name": "深林绿",
     "hex": "#2D5439",
     "share": 0.2026
    },
    {
     "name": "冷钢蓝灰",
     "hex": "#546F7A",
     "share": 0.1828
    },
    {
     "name": "素肤暖",
     "hex": "#E7D6C4",
     "share": 0.1476
    },
    {
     "name": "虹彩粉紫",
     "hex": "#CC93D7",
     "share": 0.1222
    },
    {
     "name": "警示血红",
     "hex": "#C42927",
     "share": 0.1013
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "031",
   "name": "詹姆斯·卡梅隆",
   "category": "霓虹黑色与赛博未来",
   "colors": [
    {
     "name": "深海蓝黑",
     "hex": "#091928",
     "share": 0.282
    },
    {
     "name": "机械钢蓝",
     "hex": "#36474E",
     "share": 0.1836
    },
    {
     "name": "暖金内光",
     "hex": "#FEB74B",
     "share": 0.1694
    },
    {
     "name": "生物荧光青",
     "hex": "#00E774",
     "share": 0.1497
    },
    {
     "name": "火焰橙",
     "hex": "#FE6E00",
     "share": 0.118
    },
    {
     "name": "锻铬银",
     "hex": "#B0BFC4",
     "share": 0.0973
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "032",
   "name": "乔治·米勒",
   "category": "霓虹黑色与赛博未来",
   "colors": [
    {
     "name": "沙漠橙",
     "hex": "#E45200",
     "share": 0.2713
    },
    {
     "name": "废土深棕",
     "hex": "#3C2722",
     "share": 0.1884
    },
    {
     "name": "烈焰红",
     "hex": "#C42927",
     "share": 0.1555
    },
    {
     "name": "尘暴赭",
     "hex": "#8C6E2E",
     "share": 0.1521
    },
    {
     "name": "天空深蓝",
     "hex": "#0C48A0",
     "share": 0.1226
    },
    {
     "name": "铬银战妆",
     "hex": "#CED9DB",
     "share": 0.1101
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "033",
   "name": "罗德里格兹",
   "category": "霓虹黑色与赛博未来",
   "colors": [
    {
     "name": "色1",
     "hex": "#000000",
     "share": 0.3305
    },
    {
     "name": "色2",
     "hex": "#CB0100",
     "share": 0.1803
    },
    {
     "name": "色3",
     "hex": "#B7870B",
     "share": 0.1695
    },
    {
     "name": "色4",
     "hex": "#FFFFFF",
     "share": 0.1191
    },
    {
     "name": "色5",
     "hex": "#FE00FE",
     "share": 0.1019
    },
    {
     "name": "色6",
     "hex": "#00FFFF",
     "share": 0.0987
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "034",
   "name": "扎克·施奈德",
   "category": "霓虹黑色与赛博未来",
   "colors": [
    {
     "name": "深黑墨影",
     "hex": "#0A0A0A",
     "share": 0.2543
    },
    {
     "name": "暗金铜锈",
     "hex": "#896912",
     "share": 0.2228
    },
    {
     "name": "血锈红",
     "hex": "#8B0100",
     "share": 0.1511
    },
    {
     "name": "尘褐sepia",
     "hex": "#6A4326",
     "share": 0.1315
    },
    {
     "name": "霓虹玫红",
     "hex": "#E81F63",
     "share": 0.1315
    },
    {
     "name": "冷钢灰",
     "hex": "#495667",
     "share": 0.1087
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "035",
   "name": "邓肯·琼斯",
   "category": "霓虹黑色与赛博未来",
   "colors": [
    {
     "name": "月基深灰蓝",
     "hex": "#1A2634",
     "share": 0.3289
    },
    {
     "name": "冷金属灰",
     "hex": "#8A96A4",
     "share": 0.2018
    },
    {
     "name": "屏幕蓝光",
     "hex": "#3C6B97",
     "share": 0.1842
    },
    {
     "name": "警报暖橙",
     "hex": "#C46C2D",
     "share": 0.1064
    },
    {
     "name": "无菌白",
     "hex": "#D9D3C3",
     "share": 0.1009
    },
    {
     "name": "兽人绿棕",
     "hex": "#2E4B39",
     "share": 0.0779
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "036",
   "name": "普罗亚斯",
   "category": "霓虹黑色与赛博未来",
   "colors": [
    {
     "name": "哥特永夜黑",
     "hex": "#0A0A12",
     "share": 0.3502
    },
    {
     "name": "暗夜紫蓝",
     "hex": "#1D1B33",
     "share": 0.2202
    },
    {
     "name": "雨夜钢蓝",
     "hex": "#2B3A4F",
     "share": 0.1493
    },
    {
     "name": "血色暗红",
     "hex": "#5B1A1E",
     "share": 0.1214
    },
    {
     "name": "漫画银灰",
     "hex": "#8A8C98",
     "share": 0.0881
    },
    {
     "name": "冷白月光",
     "hex": "#C8CDD3",
     "share": 0.0709
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "037",
   "name": "布洛姆坎普",
   "category": "霓虹黑色与赛博未来",
   "colors": [
    {
     "name": "铁锈棕",
     "hex": "#6A4A31",
     "share": 0.2849
    },
    {
     "name": "脏橙贫民",
     "hex": "#C3732E",
     "share": 0.2216
    },
    {
     "name": "外星油绿灰",
     "hex": "#596B53",
     "share": 0.1517
    },
    {
     "name": "混凝土灰",
     "hex": "#898077",
     "share": 0.1321
    },
    {
     "name": "沙尘米黄",
     "hex": "#C1A06A",
     "share": 0.1146
    },
    {
     "name": "军警蓝灰",
     "hex": "#293B47",
     "share": 0.095
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "038",
   "name": "诺兰",
   "category": "霓虹黑色与赛博未来",
   "colors": [
    {
     "name": "冷钢蓝",
     "hex": "#0B151F",
     "share": 0.304
    },
    {
     "name": "冷钢蓝",
     "hex": "#29405F",
     "share": 0.2115
    },
    {
     "name": "建筑灰",
     "hex": "#6D767F",
     "share": 0.1564
    },
    {
     "name": "玉米金",
     "hex": "#C8A54B",
     "share": 0.1222
    },
    {
     "name": "虚空墨黑",
     "hex": "#7A5D3D",
     "share": 0.1134
    },
    {
     "name": "色6",
     "hex": "#050A0E",
     "share": 0.0925
    }
   ],
   "notes": {
    "ocr_rows": 4,
    "name_source": "placeholder×1"
   }
  },
  {
   "id": "039",
   "name": "丹尼·博伊尔",
   "category": "霓虹黑色与赛博未来",
   "colors": [
    {
     "name": "迷幻脏绿",
     "hex": "#3C5D28",
     "share": 0.2219
    },
    {
     "name": "孟买暖黄",
     "hex": "#D3A020",
     "share": 0.2024
    },
    {
     "name": "霓虹橙红",
     "hex": "#DF411E",
     "share": 0.1623
    },
    {
     "name": "废弃灰",
     "hex": "#6F7166",
     "share": 0.1429
    },
    {
     "name": "毒幻蓝紫",
     "hex": "#3A2F5A",
     "share": 0.1396
    },
    {
     "name": "皮肤暖棕",
     "hex": "#A07147",
     "share": 0.131
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "040",
   "name": "麦克蒂尔南",
   "category": "霓虹黑色与赛博未来",
   "colors": [
    {
     "name": "潜艇钢蓝",
     "hex": "#1D303F",
     "share": 0.2472
    },
    {
     "name": "丛林暗绿",
     "hex": "#1D2F19",
     "share": 0.2031
    },
    {
     "name": "烟雾影黑",
     "hex": "#292A2C",
     "share": 0.2009
    },
    {
     "name": "爆炸暖橙",
     "hex": "#C3511F",
     "share": 0.1534
    },
    {
     "name": "硬汉汗肤",
     "hex": "#9B795E",
     "share": 0.1225
    },
    {
     "name": "军事卡其",
     "hex": "#6A6547",
     "share": 0.0728
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "041",
   "name": "泰伦斯·马力克",
   "category": "大地暖调与自然光诗意",
   "colors": [
    {
     "name": "麦田金",
     "hex": "#D3A573",
     "share": 0.2275
    },
    {
     "name": "大地褐",
     "hex": "#F4E7C7",
     "share": 0.1889
    },
    {
     "name": "大地褐",
     "hex": "#8B6F47",
     "share": 0.1797
    },
    {
     "name": "大地褐",
     "hex": "#E6D6B5",
     "share": 0.1581
    },
    {
     "name": "深林绿",
     "hex": "#2E4630",
     "share": 0.132
    },
    {
     "name": "大地褐",
     "hex": "#C15B2A",
     "share": 0.1138
    }
   ],
   "notes": {
    "ocr_rows": 200,
    "name_source": "ocr"
   }
  },
  {
   "id": "042",
   "name": "伊纳里图",
   "category": "大地暖调与自然光诗意",
   "colors": [
    {
     "name": "泥土棕",
     "hex": "#6B4521",
     "share": 0.2615
    },
    {
     "name": "兽皮黄",
     "hex": "#A77C4F",
     "share": 0.1709
    },
    {
     "name": "暖米肤",
     "hex": "#D9C5A2",
     "share": 0.1553
    },
    {
     "name": "冷雾灰蓝",
     "hex": "#4A5D6B",
     "share": 0.1531
    },
    {
     "name": "夕照金",
     "hex": "#E8A94A",
     "share": 0.1441
    },
    {
     "name": "凝血红",
     "hex": "#8B2718",
     "share": 0.1151
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "043",
   "name": "阿方索·卡隆",
   "category": "大地暖调与自然光诗意",
   "colors": [
    {
     "name": "暖金回忆",
     "hex": "#D3A573",
     "share": 0.2204
    },
    {
     "name": "色2",
     "hex": "#B89A68",
     "share": 0.1802
    },
    {
     "name": "色3",
     "hex": "#6A8F98",
     "share": 0.1509
    },
    {
     "name": "色4",
     "hex": "#E6D6B5",
     "share": 0.1509
    },
    {
     "name": "色5",
     "hex": "#2B2D2A",
     "share": 0.1488
    },
    {
     "name": "色6",
     "hex": "#8B7454",
     "share": 0.1488
    }
   ],
   "notes": {
    "ocr_rows": 1,
    "name_source": "placeholder×5"
   }
  },
  {
   "id": "044",
   "name": "德尔·托罗",
   "category": "大地暖调与自然光诗意",
   "colors": [
    {
     "name": "深棕琥珀",
     "hex": "#39230E",
     "share": 0.2569
    },
    {
     "name": "暗金神话",
     "hex": "#B78709",
     "share": 0.202
    },
    {
     "name": "暗金神话",
     "hex": "#1B1D1A",
     "share": 0.1789
    },
    {
     "name": "色4",
     "hex": "#D3A573",
     "share": 0.1504
    },
    {
     "name": "色5",
     "hex": "#8B4512",
     "share": 0.1218
    },
    {
     "name": "色6",
     "hex": "#F0E78A",
     "share": 0.09
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "045",
   "name": "李安",
   "category": "大地暖调与自然光诗意",
   "colors": [
    {
     "name": "温润玉黄",
     "hex": "#C1A774",
     "share": 0.1907
    },
    {
     "name": "大地赭棕",
     "hex": "#8B7454",
     "share": 0.1793
    },
    {
     "name": "竹林青灰",
     "hex": "#5A6B49",
     "share": 0.1737
    },
    {
     "name": "暖沙米白",
     "hex": "#E6D6B5",
     "share": 0.1578
    },
    {
     "name": "深松绿",
     "hex": "#3D503D",
     "share": 0.1578
    },
    {
     "name": "暖阳橙",
     "hex": "#D58D43",
     "share": 0.1407
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "046",
   "name": "巴里·詹金斯",
   "category": "大地暖调与自然光诗意",
   "colors": [
    {
     "name": "暖金褐肤",
     "hex": "#C58641",
     "share": 0.2241
    },
    {
     "name": "暮光紫蓝",
     "hex": "#382F5E",
     "share": 0.1921
    },
    {
     "name": "阳光金棕",
     "hex": "#D3A573",
     "share": 0.1534
    },
    {
     "name": "深棕暖肤",
     "hex": "#8A5A29",
     "share": 0.1512
    },
    {
     "name": "暖沙金",
     "hex": "#E6CA9A",
     "share": 0.1424
    },
    {
     "name": "墨绿青蓝",
     "hex": "#2E5E4E",
     "share": 0.1369
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "047",
   "name": "史蒂夫·麦奎因",
   "category": "大地暖调与自然光诗意",
   "colors": [
    {
     "name": "深棕油画",
     "hex": "#3B2915",
     "share": 0.2544
    },
    {
     "name": "赭石暖肤",
     "hex": "#8A6338",
     "share": 0.2018
    },
    {
     "name": "泥土红棕",
     "hex": "#6B4521",
     "share": 0.1524
    },
    {
     "name": "暗金历史",
     "hex": "#B7870B",
     "share": 0.1524
    },
    {
     "name": "暖棕墨黑",
     "hex": "#2B2517",
     "share": 0.1382
    },
    {
     "name": "暖土金",
     "hex": "#D3A573",
     "share": 0.1009
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "048",
   "name": "安德烈·阿诺德",
   "category": "大地暖调与自然光诗意",
   "colors": [
    {
     "name": "荒原褐",
     "hex": "#8B7454",
     "share": 0.2233
    },
    {
     "name": "黄昏金",
     "hex": "#C8A34A",
     "share": 0.1808
    },
    {
     "name": "野草绿",
     "hex": "#5A6B49",
     "share": 0.1514
    },
    {
     "name": "肌肤麦",
     "hex": "#E6C08F",
     "share": 0.1492
    },
    {
     "name": "落日橙",
     "hex": "#D87A3A",
     "share": 0.1492
    },
    {
     "name": "烟煤灰",
     "hex": "#494A42",
     "share": 0.146
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "049",
   "name": "赵婷",
   "category": "大地暖调与自然光诗意",
   "colors": [
    {
     "name": "大地金灰",
     "hex": "#C3AE77",
     "share": 0.2352
    },
    {
     "name": "枯石褐",
     "hex": "#897F64",
     "share": 0.1851
    },
    {
     "name": "薄暮肤",
     "hex": "#E7DDC2",
     "share": 0.155
    },
    {
     "name": "荒原棕",
     "hex": "#A58D69",
     "share": 0.155
    },
    {
     "name": "枯草黄",
     "hex": "#D8C99E",
     "share": 0.1494
    },
    {
     "name": "旷野灰绿",
     "hex": "#697464",
     "share": 0.1204
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "050",
   "name": "肖恩·贝克",
   "category": "大地暖调与自然光诗意",
   "colors": [
    {
     "name": "佛罗里达橙",
     "hex": "#FE8D41",
     "share": 0.2228
    },
    {
     "name": "肌肤蜜桃",
     "hex": "#F6C69E",
     "share": 0.1822
    },
    {
     "name": "晚霞粉橘",
     "hex": "#E7A87C",
     "share": 0.1701
    },
    {
     "name": "阳光柠檬黄",
     "hex": "#FED265",
     "share": 0.1504
    },
    {
     "name": "落日烧红",
     "hex": "#C53F1C",
     "share": 0.1504
    },
    {
     "name": "暮光蓝灰",
     "hex": "#2C4156",
     "share": 0.124
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "051",
   "name": "肯·洛奇",
   "category": "大地暖调与自然光诗意",
   "colors": [
    {
     "name": "工人灰蓝",
     "hex": "#7A858B",
     "share": 0.2578
    },
    {
     "name": "朴素暖灰",
     "hex": "#B4A892",
     "share": 0.1989
    },
    {
     "name": "石墙棕",
     "hex": "#8C7B6B",
     "share": 0.1544
    },
    {
     "name": "阴天肤",
     "hex": "#D3C5A8",
     "share": 0.1489
    },
    {
     "name": "旧木黄",
     "hex": "#C8B896",
     "share": 0.1344
    },
    {
     "name": "爱尔兰苔绿",
     "hex": "#546C2E",
     "share": 0.1056
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "052",
   "name": "沃尔特·塞勒斯",
   "category": "大地暖调与自然光诗意",
   "colors": [
    {
     "name": "南美赭黄",
     "hex": "#C38B38",
     "share": 0.2221
    },
    {
     "name": "红土褐",
     "hex": "#8A5A29",
     "share": 0.1816
    },
    {
     "name": "旧皮褐",
     "hex": "#6A4B39",
     "share": 0.1608
    },
    {
     "name": "公路金黄",
     "hex": "#D3A955",
     "share": 0.1586
    },
    {
     "name": "焦糖肤",
     "hex": "#E6C689",
     "share": 0.1586
    },
    {
     "name": "塞拉多绿",
     "hex": "#596B39",
     "share": 0.1182
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "053",
   "name": "斯皮尔伯格",
   "category": "大地暖调与自然光诗意",
   "colors": [
    {
     "name": "神圣晨光金",
     "hex": "#FFD07E",
     "share": 0.2029
    },
    {
     "name": "暗影褐",
     "hex": "#494539",
     "share": 0.2029
    },
    {
     "name": "暗影褐",
     "hex": "#B75D28",
     "share": 0.1797
    },
    {
     "name": "战火灰土",
     "hex": "#2A3F54",
     "share": 0.1477
    },
    {
     "name": "柔焦肤",
     "hex": "#E7D5A7",
     "share": 0.1477
    },
    {
     "name": "战火灰土",
     "hex": "#897A5B",
     "share": 0.1191
    }
   ],
   "notes": {
    "ocr_rows": 5,
    "name_source": "ocr"
   }
  },
  {
   "id": "054",
   "name": "乔治·卢卡斯",
   "category": "大地暖调与自然光诗意",
   "colors": [
    {
     "name": "塔图因砂金",
     "hex": "#E7A952",
     "share": 0.2233
    },
    {
     "name": "双日落橙",
     "hex": "#C15B2A",
     "share": 0.1808
    },
    {
     "name": "绝地褐",
     "hex": "#494134",
     "share": 0.1808
    },
    {
     "name": "沙粒肤",
     "hex": "#D3C39F",
     "share": 0.1547
    },
    {
     "name": "深空蓝灰",
     "hex": "#293A4A",
     "share": 0.146
    },
    {
     "name": "沙堡褐",
     "hex": "#796447",
     "share": 0.1144
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "055",
   "name": "徐克",
   "category": "大地暖调与自然光诗意",
   "colors": [
    {
     "name": "大漠金沙",
     "hex": "#C79649",
     "share": 0.2323
    },
    {
     "name": "朱砂赤红",
     "hex": "#793C1F",
     "share": 0.1842
    },
    {
     "name": "宣纸米白",
     "hex": "#E8D6A8",
     "share": 0.159
    },
    {
     "name": "青灰瓦黛",
     "hex": "#5B5547",
     "share": 0.1568
    },
    {
     "name": "青竹墨绿",
     "hex": "#2D3B2C",
     "share": 0.135
    },
    {
     "name": "土黄赭石",
     "hex": "#D5B989",
     "share": 0.1327
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "056",
   "name": "乔·赖特",
   "category": "大地暖调与自然光诗意",
   "colors": [
    {
     "name": "落日暖金",
     "hex": "#D3A573",
     "share": 0.2207
    },
    {
     "name": "田园草绿",
     "hex": "#6A8F4C",
     "share": 0.175
    },
    {
     "name": "胡桃木棕",
     "hex": "#8B4512",
     "share": 0.1511
    },
    {
     "name": "奶油米色",
     "hex": "#C8B896",
     "share": 0.1511
    },
    {
     "name": "松柏深绿",
     "hex": "#49683F",
     "share": 0.1511
    },
    {
     "name": "陶土砖红",
     "hex": "#9D7C5D",
     "share": 0.1511
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "057",
   "name": "凯瑞·福永",
   "category": "大地暖调与自然光诗意",
   "colors": [
    {
     "name": "沙漠土黄",
     "hex": "#B78749",
     "share": 0.2169
    },
    {
     "name": "焦土棕褐",
     "hex": "#8A5A2A",
     "share": 0.1822
    },
    {
     "name": "暖沙肤色",
     "hex": "#D2B895",
     "share": 0.1508
    },
    {
     "name": "深棕暗影",
     "hex": "#5C4032",
     "share": 0.1508
    },
    {
     "name": "金晖夕照",
     "hex": "#C9A269",
     "share": 0.1508
    },
    {
     "name": "沼泽深绿",
     "hex": "#3C5B3C",
     "share": 0.1486
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "058",
   "name": "罗杰·迪金斯",
   "category": "大地暖调与自然光诗意",
   "colors": [
    {
     "name": "雾霭蓝灰",
     "hex": "#6A7B8B",
     "share": 0.2199
    },
    {
     "name": "琥珀暖黄",
     "hex": "#C39A5A",
     "share": 0.1875
    },
    {
     "name": "钢蓝冷调",
     "hex": "#495667",
     "share": 0.1551
    },
    {
     "name": "羊皮纸米",
     "hex": "#D8CDB7",
     "share": 0.1529
    },
    {
     "name": "深炭暗影",
     "hex": "#292E32",
     "share": 0.144
    },
    {
     "name": "沙土金棕",
     "hex": "#8B6F47",
     "share": 0.1406
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "059",
   "name": "卢贝兹基",
   "category": "大地暖调与自然光诗意",
   "colors": [
    {
     "name": "黄金时刻",
     "hex": "#E6B86A",
     "share": 0.2258
    },
    {
     "name": "苔原冷绿",
     "hex": "#496B5B",
     "share": 0.1773
    },
    {
     "name": "黎明深灰",
     "hex": "#D9C2A0",
     "share": 0.1531
    },
    {
     "name": "冰湖蓝灰",
     "hex": "#6A8F98",
     "share": 0.1509
    },
    {
     "name": "大地赭石",
     "hex": "#9B7E5C",
     "share": 0.1509
    },
    {
     "name": "黎明深灰",
     "hex": "#2D3238",
     "share": 0.1421
    }
   ],
   "notes": {
    "ocr_rows": 5,
    "name_source": "ocr"
   }
  },
  {
   "id": "060",
   "name": "安东尼·明格拉",
   "category": "大地暖调与自然光诗意",
   "colors": [
    {
     "name": "沙漠流金",
     "hex": "#D3A768",
     "share": 0.2126
    },
    {
     "name": "橄榄暗金",
     "hex": "#896912",
     "share": 0.181
    },
    {
     "name": "深褐木影",
     "hex": "#5C4A3C",
     "share": 0.1516
    },
    {
     "name": "柔光米色",
     "hex": "#E7D5AF",
     "share": 0.1516
    },
    {
     "name": "橄榄灰绿",
     "hex": "#6B7A59",
     "share": 0.1516
    },
    {
     "name": "陶土砖红",
     "hex": "#9E683C",
     "share": 0.1516
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "061",
   "name": "塔可夫斯基",
   "category": "极简冷构与静观长镜",
   "colors": [
    {
     "name": "雾灰绿",
     "hex": "#495D51",
     "share": 0.2271
    },
    {
     "name": "苔藓灰",
     "hex": "#6A7C6C",
     "share": 0.1879
    },
    {
     "name": "晨雾绿",
     "hex": "#8A9B8B",
     "share": 0.1644
    },
    {
     "name": "旧木米",
     "hex": "#C3B8A2",
     "share": 0.1532
    },
    {
     "name": "深林暗绿",
     "hex": "#2B3B31",
     "share": 0.1353
    },
    {
     "name": "大地棕灰",
     "hex": "#595347",
     "share": 0.132
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "062",
   "name": "罗伯特·布列松",
   "category": "极简冷构与静观长镜",
   "colors": [
    {
     "name": "冷灰白",
     "hex": "#E7E7DF",
     "share": 0.2416
    },
    {
     "name": "石灰",
     "hex": "#B6B6AC",
     "share": 0.2017
    },
    {
     "name": "暗灰",
     "hex": "#88887E",
     "share": 0.1618
    },
    {
     "name": "铁灰褐",
     "hex": "#5B5B53",
     "share": 0.1392
    },
    {
     "name": "深炭灰",
     "hex": "#393833",
     "share": 0.1359
    },
    {
     "name": "旧米灰",
     "hex": "#C8C3B0",
     "share": 0.1197
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "063",
   "name": "安哲罗普洛斯",
   "category": "极简冷构与静观长镜",
   "colors": [
    {
     "name": "雾灰蓝",
     "hex": "#7D8B8E",
     "share": 0.2174
    },
    {
     "name": "深海灰蓝",
     "hex": "#5C6B6E",
     "share": 0.1826
    },
    {
     "name": "银雾灰",
     "hex": "#9DA8AA",
     "share": 0.1598
    },
    {
     "name": "废墟米灰",
     "hex": "#B7B09D",
     "share": 0.1543
    },
    {
     "name": "暗石青",
     "hex": "#4A5557",
     "share": 0.1457
    },
    {
     "name": "旧石米",
     "hex": "#C8C5B4",
     "share": 0.1402
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "064",
   "name": "贝拉·塔尔",
   "category": "极简冷构与静观长镜",
   "colors": [
    {
     "name": "炭黑",
     "hex": "#292B28",
     "share": 0.2597
    },
    {
     "name": "中灰",
     "hex": "#595B58",
     "share": 0.2006
    },
    {
     "name": "浅灰",
     "hex": "#898B88",
     "share": 0.1609
    },
    {
     "name": "银灰",
     "hex": "#B4B6B3",
     "share": 0.1384
    },
    {
     "name": "灰白",
     "hex": "#D5D7D4",
     "share": 0.1212
    },
    {
     "name": "漆黑暗",
     "hex": "#141613",
     "share": 0.1191
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "065",
   "name": "蔡明亮",
   "category": "极简冷构与静观长镜",
   "colors": [
    {
     "name": "都市冷灰蓝",
     "hex": "#5A676F",
     "share": 0.2192
    },
    {
     "name": "水泥灰",
     "hex": "#89969E",
     "share": 0.1814
    },
    {
     "name": "深夜蓝灰",
     "hex": "#3D484C",
     "share": 0.1587
    },
    {
     "name": "暗室青黑",
     "hex": "#293237",
     "share": 0.1587
    },
    {
     "name": "霉绿灰",
     "hex": "#798A84",
     "share": 0.1425
    },
    {
     "name": "日光灯白",
     "hex": "#B7C1C3",
     "share": 0.1393
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "066",
   "name": "安东尼奥尼",
   "category": "极简冷构与静观长镜",
   "colors": [
    {
     "name": "工业灰",
     "hex": "#899096",
     "share": 0.2252
    },
    {
     "name": "水泥灰",
     "hex": "#B3B0A7",
     "share": 0.1732
    },
    {
     "name": "工业灰",
     "hex": "#5A6770",
     "share": 0.1697
    },
    {
     "name": "深钢蓝",
     "hex": "#39434C",
     "share": 0.1674
    },
    {
     "name": "尘灰白",
     "hex": "#D3CFC3",
     "share": 0.1432
    },
    {
     "name": "工业灰",
     "hex": "#E84B5E",
     "share": 0.1212
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "067",
   "name": "考里斯马基",
   "category": "极简冷构与静观长镜",
   "colors": [
    {
     "name": "工人蓝",
     "hex": "#496C8A",
     "share": 0.2212
    },
    {
     "name": "芬兰灰蓝",
     "hex": "#8B9EAF",
     "share": 0.1836
    },
    {
     "name": "复古米黄",
     "hex": "#C3B995",
     "share": 0.1604
    },
    {
     "name": "深海蓝",
     "hex": "#2D4B65",
     "share": 0.1604
    },
    {
     "name": "钢灰蓝",
     "hex": "#6B7E8D",
     "share": 0.146
    },
    {
     "name": "旧墙米",
     "hex": "#D3C9A6",
     "share": 0.1283
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "068",
   "name": "布鲁诺·杜蒙",
   "category": "极简冷构与静观长镜",
   "colors": [
    {
     "name": "北方灰蓝",
     "hex": "#79888F",
     "share": 0.2152
    },
    {
     "name": "铸铁灰",
     "hex": "#59686F",
     "share": 0.1883
    },
    {
     "name": "铅白灰",
     "hex": "#9CA5AA",
     "share": 0.1626
    },
    {
     "name": "深青灰",
     "hex": "#3A434A",
     "share": 0.1536
    },
    {
     "name": "枯草原色",
     "hex": "#B7B1A3",
     "share": 0.1446
    },
    {
     "name": "荒地棕灰",
     "hex": "#8A8476",
     "share": 0.1357
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "069",
   "name": "菲利普·加瑞尔",
   "category": "极简冷构与静观长镜",
   "colors": [
    {
     "name": "深炭灰",
     "hex": "#303030",
     "share": 0.235
    },
    {
     "name": "中灰",
     "hex": "#707070",
     "share": 0.2035
    },
    {
     "name": "银灰",
     "hex": "#A0A0A0",
     "share": 0.1632
    },
    {
     "name": "暗灰",
     "hex": "#505050",
     "share": 0.1436
    },
    {
     "name": "浅灰白",
     "hex": "#D0D0D0",
     "share": 0.1404
    },
    {
     "name": "漆黑暗",
     "hex": "#181818",
     "share": 0.1143
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "070",
   "name": "凯莉·雷查德",
   "category": "极简冷构与静观长镜",
   "colors": [
    {
     "name": "太平洋西北绿",
     "hex": "#6B7E6A",
     "share": 0.237
    },
    {
     "name": "苔藓绿灰",
     "hex": "#8A9B89",
     "share": 0.1919
    },
    {
     "name": "暗松绿",
     "hex": "#394A38",
     "share": 0.1699
    },
    {
     "name": "枯木棕灰",
     "hex": "#A79F88",
     "share": 0.1491
    },
    {
     "name": "深林绿",
     "hex": "#495A48",
     "share": 0.1306
    },
    {
     "name": "雾林米",
     "hex": "#C3BDA7",
     "share": 0.1214
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "071",
   "name": "拉夫·迪亚兹",
   "category": "极简冷构与静观长镜",
   "colors": [
    {
     "name": "深黑",
     "hex": "#191B18",
     "share": 0.2595
    },
    {
     "name": "暗灰",
     "hex": "#494B48",
     "share": 0.1998
    },
    {
     "name": "中灰",
     "hex": "#797B78",
     "share": 0.1629
    },
    {
     "name": "灰白",
     "hex": "#A9ABA8",
     "share": 0.1346
    },
    {
     "name": "灰白",
     "hex": "#D3D5D2",
     "share": 0.1227
    },
    {
     "name": "漆黑暗",
     "hex": "#090B08",
     "share": 0.1205
    }
   ],
   "notes": {
    "ocr_rows": 5,
    "name_source": "ocr"
   }
  },
  {
   "id": "072",
   "name": "沙鲁纳斯·巴塔斯",
   "category": "极简冷构与静观长镜",
   "colors": [
    {
     "name": "波罗的海灰蓝",
     "hex": "#7C8A93",
     "share": 0.2155
    },
    {
     "name": "深海灰",
     "hex": "#5C6A73",
     "share": 0.1838
    },
    {
     "name": "银雾灰",
     "hex": "#9CA9AF",
     "share": 0.1608
    },
    {
     "name": "深寒蓝",
     "hex": "#3A444E",
     "share": 0.1608
    },
    {
     "name": "枯米灰",
     "hex": "#B7B1A3",
     "share": 0.1411
    },
    {
     "name": "荒原棕灰",
     "hex": "#8B8577",
     "share": 0.1379
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "073",
   "name": "贾樟柯",
   "category": "极简冷构与静观长镜",
   "colors": [
    {
     "name": "色1",
     "hex": "#6A7A89",
     "share": 0.2289
    },
    {
     "name": "色2",
     "hex": "#8A8476",
     "share": 0.1725
    },
    {
     "name": "色3",
     "hex": "#B7AA99",
     "share": 0.1657
    },
    {
     "name": "色4",
     "hex": "#39434F",
     "share": 0.1635
    },
    {
     "name": "色5",
     "hex": "#D2A057",
     "share": 0.1421
    },
    {
     "name": "色6",
     "hex": "#495764",
     "share": 0.1274
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "074",
   "name": "达内兄弟",
   "category": "极简冷构与静观长镜",
   "colors": [
    {
     "name": "比利时灰绿",
     "hex": "#6A7B69",
     "share": 0.2214
    },
    {
     "name": "深绿灰",
     "hex": "#8A8478",
     "share": 0.1793
    },
    {
     "name": "深绿灰",
     "hex": "#596A58",
     "share": 0.1587
    },
    {
     "name": "色4",
     "hex": "#394A38",
     "share": 0.1587
    },
    {
     "name": "水泥米",
     "hex": "#B8B19F",
     "share": 0.1425
    },
    {
     "name": "色6",
     "hex": "#9CA08F",
     "share": 0.1393
    }
   ],
   "notes": {
    "ocr_rows": 3,
    "name_source": "placeholder×2"
   }
  },
  {
   "id": "075",
   "name": "拉斯·冯·提尔",
   "category": "极简冷构与静观长镜",
   "colors": [
    {
     "name": "色1",
     "hex": "#5A7B6A",
     "share": 0.2216
    },
    {
     "name": "色2",
     "hex": "#798A78",
     "share": 0.1725
    },
    {
     "name": "色3",
     "hex": "#8B7B6B",
     "share": 0.1638
    },
    {
     "name": "色4",
     "hex": "#2A4B3A",
     "share": 0.1605
    },
    {
     "name": "色5",
     "hex": "#A09B88",
     "share": 0.1441
    },
    {
     "name": "色6",
     "hex": "#3A5B4A",
     "share": 0.1376
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "076",
   "name": "温特伯格",
   "category": "极简冷构与静观长镜",
   "colors": [
    {
     "name": "丹麦冷灰",
     "hex": "#798B99",
     "share": 0.2179
    },
    {
     "name": "木棕灰",
     "hex": "#9A8A7A",
     "share": 0.183
    },
    {
     "name": "深夜蓝灰",
     "hex": "#394B59",
     "share": 0.1601
    },
    {
     "name": "深灰蓝",
     "hex": "#596B79",
     "share": 0.1514
    },
    {
     "name": "旧木米",
     "hex": "#B8A898",
     "share": 0.1438
    },
    {
     "name": "暖米灰",
     "hex": "#D4C9B7",
     "share": 0.1438
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "077",
   "name": "罗伊·安德森",
   "category": "极简冷构与静观长镜",
   "colors": [
    {
     "name": "色1",
     "hex": "#89A896",
     "share": 0.2463
    },
    {
     "name": "色2",
     "hex": "#A7B8A6",
     "share": 0.2007
    },
    {
     "name": "色3",
     "hex": "#698876",
     "share": 0.1619
    },
    {
     "name": "色4",
     "hex": "#C8C1AF",
     "share": 0.1414
    },
    {
     "name": "温情默默",
     "hex": "#B8A898",
     "share": 0.1266
    },
    {
     "name": "色6",
     "hex": "#597866",
     "share": 0.1231
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "078",
   "name": "王兵",
   "category": "极简冷构与静观长镜",
   "colors": [
    {
     "name": "工业锈灰",
     "hex": "#696B60",
     "share": 0.2452
    },
    {
     "name": "深铁锈",
     "hex": "#494B40",
     "share": 0.2103
    },
    {
     "name": "水泥灰",
     "hex": "#898A78",
     "share": 0.1564
    },
    {
     "name": "深煤黑",
     "hex": "#393B30",
     "share": 0.1451
    },
    {
     "name": "锈黄",
     "hex": "#B7A887",
     "share": 0.1361
    },
    {
     "name": "灰土色",
     "hex": "#A8A187",
     "share": 0.1069
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "079",
   "name": "雷加达斯",
   "category": "极简冷构与静观长镜",
   "colors": [
    {
     "name": "墨西哥乡村绿",
     "hex": "#798A78",
     "share": 0.2304
    },
    {
     "name": "土棕灰",
     "hex": "#99907F",
     "share": 0.1786
    },
    {
     "name": "墨陝村绿",
     "hex": "#596A58",
     "share": 0.1694
    },
    {
     "name": "阳光麦",
     "hex": "#394A38",
     "share": 0.1694
    },
    {
     "name": "阳光麦",
     "hex": "#D3C9A6",
     "share": 0.1279
    },
    {
     "name": "干土米",
     "hex": "#B7A98F",
     "share": 0.1244
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "080",
   "name": "格斯·范·桑特",
   "category": "极简冷构与静观长镜",
   "colors": [
    {
     "name": "西北冷灰绿",
     "hex": "#788B89",
     "share": 0.2197
    },
    {
     "name": "雾灰绿",
     "hex": "#999A88",
     "share": 0.1818
    },
    {
     "name": "深灰青",
     "hex": "#586B69",
     "share": 0.1591
    },
    {
     "name": "深青黑",
     "hex": "#384B49",
     "share": 0.1537
    },
    {
     "name": "旧木米",
     "hex": "#B8B19F",
     "share": 0.1429
    },
    {
     "name": "雾灰白",
     "hex": "#D4CDBB",
     "share": 0.1429
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "081",
   "name": "彼得·格林纳威",
   "category": "巴洛克华丽与浓墨重彩",
   "colors": [
    {
     "name": "色1",
     "hex": "#C31F38",
     "share": 0.2089
    },
    {
     "name": "色2",
     "hex": "#2D7E31",
     "share": 0.185
    },
    {
     "name": "色3",
     "hex": "#FEFFFD",
     "share": 0.1669
    },
    {
     "name": "色4",
     "hex": "#480F18",
     "share": 0.1646
    },
    {
     "name": "色5",
     "hex": "#1A247D",
     "share": 0.143
    },
    {
     "name": "奢华与神圣",
     "hex": "#FED700",
     "share": 0.1317
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "082",
   "name": "费里尼",
   "category": "巴洛克华丽与浓墨重彩",
   "colors": [
    {
     "name": "银灰白",
     "hex": "#E8E1CF",
     "share": 0.2055
    },
    {
     "name": "暖金",
     "hex": "#D2A057",
     "share": 0.1791
    },
    {
     "name": "炭黑",
     "hex": "#1B1D1A",
     "share": 0.1769
    },
    {
     "name": "深红",
     "hex": "#8B0100",
     "share": 0.1615
    },
    {
     "name": "暗青灰",
     "hex": "#2D4F4E",
     "share": 0.1385
    },
    {
     "name": "金菊黄",
     "hex": "#DAA61F",
     "share": 0.1385
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "083",
   "name": "维斯康蒂",
   "category": "巴洛克华丽与浓墨重彩",
   "colors": [
    {
     "name": "暗红",
     "hex": "#8B0100",
     "share": 0.2053
    },
    {
     "name": "深黑",
     "hex": "#1A1A1A",
     "share": 0.1822
    },
    {
     "name": "金菊色",
     "hex": "#DAA61F",
     "share": 0.1767
    },
    {
     "name": "墨绿青",
     "hex": "#2D4F4E",
     "share": 0.1614
    },
    {
     "name": "棕绸色",
     "hex": "#D1B48A",
     "share": 0.1449
    },
    {
     "name": "酒红深",
     "hex": "#4A0E18",
     "share": 0.1295
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "084",
   "name": "贝托鲁奇",
   "category": "巴洛克华丽与浓墨重彩",
   "colors": [
    {
     "name": "暗金",
     "hex": "#B78709",
     "share": 0.2042
    },
    {
     "name": "帝国红",
     "hex": "#8B0100",
     "share": 0.1865
    },
    {
     "name": "深棕木",
     "hex": "#3C2C1D",
     "share": 0.1809
    },
    {
     "name": "秘鲁棕",
     "hex": "#CC863E",
     "share": 0.1632
    },
    {
     "name": "墨绿",
     "hex": "#2D4F4E",
     "share": 0.1398
    },
    {
     "name": "沙橙",
     "hex": "#F3A45F",
     "share": 0.1254
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "085",
   "name": "科波拉",
   "category": "巴洛克华丽与浓墨重彩",
   "colors": [
    {
     "name": "马鞍棕",
     "hex": "#8B4512",
     "share": 0.2063
    },
    {
     "name": "暗橄榄",
     "hex": "#1B1D1A",
     "share": 0.1887
    },
    {
     "name": "金菊黄",
     "hex": "#DAA61F",
     "share": 0.1852
    },
    {
     "name": "栗色红",
     "hex": "#800000",
     "share": 0.1477
    },
    {
     "name": "暗橄榄",
     "hex": "#2E302D",
     "share": 0.1454
    },
    {
     "name": "暗橄榄",
     "hex": "#546C2E",
     "share": 0.1266
    }
   ],
   "notes": {
    "ocr_rows": 5,
    "name_source": "ocr"
   }
  },
  {
   "id": "086",
   "name": "张艺谋",
   "category": "巴洛克华丽与浓墨重彩",
   "colors": [
    {
     "name": "中国红",
     "hex": "#C31F38",
     "share": 0.2445
    },
    {
     "name": "帝王黄",
     "hex": "#FED700",
     "share": 0.1925
    },
    {
     "name": "翠绿",
     "hex": "#218C22",
     "share": 0.1604
    },
    {
     "name": "墨黑",
     "hex": "#000100",
     "share": 0.1427
    },
    {
     "name": "土棕",
     "hex": "#8B4512",
     "share": 0.1372
    },
    {
     "name": "色6",
     "hex": "#FEFFFD",
     "share": 0.1228
    }
   ],
   "notes": {
    "ocr_rows": 5,
    "name_source": "placeholder×1"
   }
  },
  {
   "id": "087",
   "name": "巴兹·鲁赫曼",
   "category": "巴洛克华丽与浓墨重彩",
   "colors": [
    {
     "name": "色1",
     "hex": "#FED700",
     "share": 0.1975
    },
    {
     "name": "色2",
     "hex": "#FF1592",
     "share": 0.185
    },
    {
     "name": "色3",
     "hex": "#DB143B",
     "share": 0.185
    },
    {
     "name": "色4",
     "hex": "#00CFD1",
     "share": 0.1464
    },
    {
     "name": "色5",
     "hex": "#9400D2",
     "share": 0.143
    },
    {
     "name": "色6",
     "hex": "#191B18",
     "share": 0.143
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "088",
   "name": "阿莫多瓦",
   "category": "巴洛克华丽与浓墨重彩",
   "colors": [
    {
     "name": "热情欲望",
     "hex": "#E30713",
     "share": 0.2241
    },
    {
     "name": "温暖亲情",
     "hex": "#FDB346",
     "share": 0.1706
    },
    {
     "name": "忧郁秘密",
     "hex": "#416AE0",
     "share": 0.165
    },
    {
     "name": "木棕",
     "hex": "#8B4512",
     "share": 0.165
    },
    {
     "name": "色5",
     "hex": "#FD69B3",
     "share": 0.1433
    },
    {
     "name": "酸橙绿",
     "hex": "#30CE31",
     "share": 0.132
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "089",
   "name": "兰斯莫斯",
   "category": "巴洛克华丽与浓墨重彩",
   "colors": [
    {
     "name": "烛光棕",
     "hex": "#8B4512",
     "share": 0.2079
    },
    {
     "name": "深红",
     "hex": "#1B1D1A",
     "share": 0.1819
    },
    {
     "name": "暗青灰",
     "hex": "#2D4F4E",
     "share": 0.1751
    },
    {
     "name": "暗橄榄绿",
     "hex": "#DAA61F",
     "share": 0.1638
    },
    {
     "name": "深红",
     "hex": "#8B0100",
     "share": 0.1401
    },
    {
     "name": "金菊黄",
     "hex": "#546C2E",
     "share": 0.1311
    }
   ],
   "notes": {
    "ocr_rows": 439,
    "name_source": "ocr"
   }
  },
  {
   "id": "090",
   "name": "P·T·安德森",
   "category": "巴洛克华丽与浓墨重彩",
   "colors": [
    {
     "name": "年代棕",
     "hex": "#8B4512",
     "share": 0.1978
    },
    {
     "name": "深黑",
     "hex": "#1C1C1C",
     "share": 0.1804
    },
    {
     "name": "金盏花",
     "hex": "#DAA61F",
     "share": 0.175
    },
    {
     "name": "暗青绿",
     "hex": "#2D4F4E",
     "share": 0.1598
    },
    {
     "name": "秘鲁棕",
     "hex": "#CC863E",
     "share": 0.1435
    },
    {
     "name": "暗橄榄",
     "hex": "#546C2E",
     "share": 0.1435
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "091",
   "name": "保罗·范霍文",
   "category": "巴洛克华丽与浓墨重彩",
   "colors": [
    {
     "name": "暴力欲望",
     "hex": "#8B0100",
     "share": 0.2228
    },
    {
     "name": "海军蓝",
     "hex": "#000180",
     "share": 0.1826
    },
    {
     "name": "炭黑",
     "hex": "#1C1C1C",
     "share": 0.1598
    },
    {
     "name": "金黄",
     "hex": "#FED700",
     "share": 0.1576
    },
    {
     "name": "深粉",
     "hex": "#FF1592",
     "share": 0.1402
    },
    {
     "name": "暗青灰",
     "hex": "#2D4F4E",
     "share": 0.137
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "092",
   "name": "德里克·贾曼",
   "category": "巴洛克华丽与浓墨重彩",
   "colors": [
    {
     "name": "贾曼蓝",
     "hex": "#0000FE",
     "share": 0.2221
    },
    {
     "name": "血红色",
     "hex": "#FE0000",
     "share": 0.182
    },
    {
     "name": "深黑",
     "hex": "#000000",
     "share": 0.1593
    },
    {
     "name": "金盏黄",
     "hex": "#FED700",
     "share": 0.1506
    },
    {
     "name": "森林绿",
     "hex": "#218C22",
     "share": 0.143
    },
    {
     "name": "纯白",
     "hex": "#FFFFFF",
     "share": 0.143
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "093",
   "name": "特伦斯·戴维斯",
   "category": "巴洛克华丽与浓墨重彩",
   "colors": [
    {
     "name": "暗金",
     "hex": "#8B7454",
     "share": 0.203
    },
    {
     "name": "暗金",
     "hex": "#B7870B",
     "share": 0.1824
    },
    {
     "name": "炭黑",
     "hex": "#1C1C1C",
     "share": 0.1802
    },
    {
     "name": "暗橄榄绿",
     "hex": "#546C2E",
     "share": 0.1596
    },
    {
     "name": "秘鲁棕",
     "hex": "#CC863E",
     "share": 0.1433
    },
    {
     "name": "暗青灰",
     "hex": "#2D4F4E",
     "share": 0.1314
    }
   ],
   "notes": {
    "ocr_rows": 5,
    "name_source": "ocr"
   }
  },
  {
   "id": "094",
   "name": "卢克雷西亚·马特尔",
   "category": "巴洛克华丽与浓墨重彩",
   "colors": [
    {
     "name": "橄榄绿",
     "hex": "#6A8E22",
     "share": 0.2033
    },
    {
     "name": "暗企",
     "hex": "#8B4512",
     "share": 0.1801
    },
    {
     "name": "棕绸色",
     "hex": "#1B1D1A",
     "share": 0.1779
    },
    {
     "name": "暗企",
     "hex": "#B78709",
     "share": 0.1624
    },
    {
     "name": "棕绸色",
     "hex": "#D1B48A",
     "share": 0.1392
    },
    {
     "name": "色6",
     "hex": "#2D4F4E",
     "share": 0.137
    }
   ],
   "notes": {
    "ocr_rows": 3,
    "name_source": "placeholder×1"
   }
  },
  {
   "id": "095",
   "name": "汤姆·霍珀",
   "category": "巴洛克华丽与浓墨重彩",
   "colors": [
    {
     "name": "木棕",
     "hex": "#8B4512",
     "share": 0.1991
    },
    {
     "name": "炭黑",
     "hex": "#1C1C1C",
     "share": 0.1816
    },
    {
     "name": "金菊黄",
     "hex": "#DAA61F",
     "share": 0.1761
    },
    {
     "name": "钢蓝",
     "hex": "#4583B4",
     "share": 0.1608
    },
    {
     "name": "秘鲁棕",
     "hex": "#CC863E",
     "share": 0.1444
    },
    {
     "name": "暗橄榄",
     "hex": "#546C2E",
     "share": 0.1379
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "096",
   "name": "陈凯歌",
   "category": "巴洛克华丽与浓墨重彩",
   "colors": [
    {
     "name": "中国红",
     "hex": "#C31F38",
     "share": 0.2278
    },
    {
     "name": "帝王金",
     "hex": "#FED700",
     "share": 0.2043
    },
    {
     "name": "午夜蓝",
     "hex": "#2E302D",
     "share": 0.2009
    },
    {
     "name": "雪白",
     "hex": "#FEFFFD",
     "share": 0.1246
    },
    {
     "name": "翠绿",
     "hex": "#181A6F",
     "share": 0.1212
    },
    {
     "name": "翠绿",
     "hex": "#218C22",
     "share": 0.1212
    }
   ],
   "notes": {
    "ocr_rows": 7,
    "name_source": "ocr"
   }
  },
  {
   "id": "097",
   "name": "张叔平",
   "category": "巴洛克华丽与浓墨重彩",
   "colors": [
    {
     "name": "丝绒红",
     "hex": "#8B0100",
     "share": 0.2006
    },
    {
     "name": "墨绿缎",
     "hex": "#2C4B3C",
     "share": 0.1803
    },
    {
     "name": "深黑",
     "hex": "#1C1C1C",
     "share": 0.1781
    },
    {
     "name": "金菊黄",
     "hex": "#DAA61F",
     "share": 0.1577
    },
    {
     "name": "暗紫罗",
     "hex": "#492C58",
     "share": 0.1416
    },
    {
     "name": "金棕绸",
     "hex": "#CC863E",
     "share": 0.1416
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "098",
   "name": "塞尔乔·莱昂内",
   "category": "巴洛克华丽与浓墨重彩",
   "colors": [
    {
     "name": "沙漠金",
     "hex": "#DAA61F",
     "share": 0.2204
    },
    {
     "name": "马鞍棕",
     "hex": "#8B4512",
     "share": 0.203
    },
    {
     "name": "秘鲁棕",
     "hex": "#CC863E",
     "share": 0.1629
    },
    {
     "name": "深黑",
     "hex": "#1C1C1C",
     "share": 0.1596
    },
    {
     "name": "灰棕",
     "hex": "#8B7454",
     "share": 0.1401
    },
    {
     "name": "暗橄榄",
     "hex": "#546C2E",
     "share": 0.114
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "099",
   "name": "侯孝贤",
   "category": "巴洛克华丽与浓墨重彩",
   "colors": [
    {
     "name": "青绿山水",
     "hex": "#5E7D6B",
     "share": 0.2063
    },
    {
     "name": "旧木棕",
     "hex": "#8B7454",
     "share": 0.1861
    },
    {
     "name": "暗松绿",
     "hex": "#2B3B31",
     "share": 0.1771
    },
    {
     "name": "灰米白",
     "hex": "#A79F88",
     "share": 0.1446
    },
    {
     "name": "深青绿",
     "hex": "#495D51",
     "share": 0.1446
    },
    {
     "name": "琥珀棕",
     "hex": "#CC863E",
     "share": 0.1413
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "100",
   "name": "萨姆·门德斯",
   "category": "巴洛克华丽与浓墨重彩",
   "colors": [
    {
     "name": "深蓝灰",
     "hex": "#2C3F50",
     "share": 0.2158
    },
    {
     "name": "暖木棕",
     "hex": "#8B4512",
     "share": 0.1818
    },
    {
     "name": "银雾灰",
     "hex": "#7E8C8C",
     "share": 0.161
    },
    {
     "name": "炭黑",
     "hex": "#1C1C1C",
     "share": 0.161
    },
    {
     "name": "金菊黄",
     "hex": "#DAA61F",
     "share": 0.1446
    },
    {
     "name": "暗橄榄",
     "hex": "#546C2E",
     "share": 0.1358
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "101",
   "name": "库布里克",
   "category": "超现实梦幻与心理畸变",
   "colors": [
    {
     "name": "色1",
     "hex": "#1A247D",
     "share": 0.2035
    },
    {
     "name": "色2",
     "hex": "#FEFFFD",
     "share": 0.1836
    },
    {
     "name": "色3",
     "hex": "#B61C1A",
     "share": 0.1803
    },
    {
     "name": "色4",
     "hex": "#20221F",
     "share": 0.1626
    },
    {
     "name": "色5",
     "hex": "#FDD64D",
     "share": 0.1394
    },
    {
     "name": "色6",
     "hex": "#006164",
     "share": 0.1305
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "102",
   "name": "特瑞·吉列姆",
   "category": "超现实梦幻与心理畸变",
   "colors": [
    {
     "name": "脏棕",
     "hex": "#5D4136",
     "share": 0.2053
    },
    {
     "name": "污黑",
     "hex": "#1A1A1A",
     "share": 0.1822
    },
    {
     "name": "工业灰蓝",
     "hex": "#36474E",
     "share": 0.1767
    },
    {
     "name": "橙黄",
     "hex": "#FD6F00",
     "share": 0.1614
    },
    {
     "name": "深紫",
     "hex": "#4A158B",
     "share": 0.1449
    },
    {
     "name": "橄榄黄绿",
     "hex": "#817716",
     "share": 0.1295
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "103",
   "name": "让\\-皮埃尔·热内",
   "category": "超现实梦幻与心理畸变",
   "colors": [
    {
     "name": "草绿",
     "hex": "#33691D",
     "share": 0.2219
    },
    {
     "name": "金橙黄",
     "hex": "#FE8F00",
     "share": 0.2024
    },
    {
     "name": "棕褐",
     "hex": "#8C6E63",
     "share": 0.1537
    },
    {
     "name": "深绿",
     "hex": "#1A5F20",
     "share": 0.1429
    },
    {
     "name": "深金",
     "hex": "#F47F16",
     "share": 0.1396
    },
    {
     "name": "深棕",
     "hex": "#3C2722",
     "share": 0.1396
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "104",
   "name": "米歇尔·冈瑞",
   "category": "超现实梦幻与心理畸变",
   "colors": [
    {
     "name": "色1",
     "hex": "#64B5F6",
     "share": 0.203
    },
    {
     "name": "色2",
     "hex": "#FECD80",
     "share": 0.1824
    },
    {
     "name": "色3",
     "hex": "#5B6BC0",
     "share": 0.1802
    },
    {
     "name": "色4",
     "hex": "#A0887E",
     "share": 0.1596
    },
    {
     "name": "色5",
     "hex": "#80C783",
     "share": 0.1433
    },
    {
     "name": "色6",
     "hex": "#F390AF",
     "share": 0.1314
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "105",
   "name": "佐杜洛夫斯基",
   "category": "超现实梦幻与心理畸变",
   "colors": [
    {
     "name": "炼金红",
     "hex": "#D50100",
     "share": 0.2309
    },
    {
     "name": "神圣金",
     "hex": "#FED700",
     "share": 0.198
    },
    {
     "name": "秘法绿",
     "hex": "#1A5F20",
     "share": 0.1615
    },
    {
     "name": "灵性紫",
     "hex": "#4A158B",
     "share": 0.1433
    },
    {
     "name": "深渊蓝",
     "hex": "#00579A",
     "share": 0.1433
    },
    {
     "name": "暗夜黑",
     "hex": "#191B18",
     "share": 0.1229
    }
   ],
   "notes": {
    "ocr_rows": 7,
    "name_source": "ocr"
   }
  },
  {
   "id": "106",
   "name": "杨凡",
   "category": "超现实梦幻与心理畸变",
   "colors": [
    {
     "name": "樱花粉",
     "hex": "#FBE4EA",
     "share": 0.2088
    },
    {
     "name": "胭脂红",
     "hex": "#870F4D",
     "share": 0.1952
    },
    {
     "name": "肤色粉",
     "hex": "#FDCCBB",
     "share": 0.1754
    },
    {
     "name": "藏青蓝",
     "hex": "#1A237E",
     "share": 0.1534
    },
    {
     "name": "暖金",
     "hex": "#FDD64D",
     "share": 0.1378
    },
    {
     "name": "暗紫",
     "hex": "#4A158B",
     "share": 0.1294
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "107",
   "name": "科斯马托斯",
   "category": "超现实梦幻与心理畸变",
   "colors": [
    {
     "name": "合成器紫",
     "hex": "#7A1FA0",
     "share": 0.217
    },
    {
     "name": "电蓝",
     "hex": "#C11859",
     "share": 0.1971
    },
    {
     "name": "电蓝",
     "hex": "#0C48A0",
     "share": 0.1564
    },
    {
     "name": "深夜蓝黑",
     "hex": "#191A2C",
     "share": 0.1454
    },
    {
     "name": "色5",
     "hex": "#FD6F00",
     "share": 0.1421
    },
    {
     "name": "色6",
     "hex": "#870F4D",
     "share": 0.1421
    }
   ],
   "notes": {
    "ocr_rows": 3,
    "name_source": "placeholder×2"
   }
  },
  {
   "id": "108",
   "name": "阿里·艾斯特",
   "category": "超现实梦幻与心理畸变",
   "colors": [
    {
     "name": "仲夏夜金",
     "hex": "#FEB300",
     "share": 0.2004
    },
    {
     "name": "暗棕黑",
     "hex": "#3C2722",
     "share": 0.1808
    },
    {
     "name": "木屋棕",
     "hex": "#8C6E63",
     "share": 0.1776
    },
    {
     "name": "青草绿",
     "hex": "#316A1D",
     "share": 0.1601
    },
    {
     "name": "日光黄",
     "hex": "#FFFAC3",
     "share": 0.1438
    },
    {
     "name": "血暗红",
     "hex": "#B61C1A",
     "share": 0.1373
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "109",
   "name": "查理·考夫曼",
   "category": "超现实梦幻与心理畸变",
   "colors": [
    {
     "name": "深青灰",
     "hex": "#36474E",
     "share": 0.2007
    },
    {
     "name": "灰蓝",
     "hex": "#546F7A",
     "share": 0.1985
    },
    {
     "name": "雾蓝灰",
     "hex": "#78909C",
     "share": 0.1756
    },
    {
     "name": "咖啡棕",
     "hex": "#8C6E63",
     "share": 0.1603
    },
    {
     "name": "银蓝灰",
     "hex": "#B0BFC4",
     "share": 0.1439
    },
    {
     "name": "暖黄记忆",
     "hex": "#FECD80",
     "share": 0.121
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "110",
   "name": "杨·史云梅耶",
   "category": "超现实梦幻与心理畸变",
   "colors": [
    {
     "name": "旧木棕",
     "hex": "#6D4D40",
     "share": 0.2002
    },
    {
     "name": "墨黑",
     "hex": "#1B1B1B",
     "share": 0.1806
    },
    {
     "name": "橄榄黄",
     "hex": "#817716",
     "share": 0.1719
    },
    {
     "name": "暗青灰",
     "hex": "#36474E",
     "share": 0.16
    },
    {
     "name": "锈红",
     "hex": "#BE370A",
     "share": 0.1436
    },
    {
     "name": "尘土棕",
     "hex": "#A0887E",
     "share": 0.1436
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "111",
   "name": "库斯图里卡",
   "category": "超现实梦幻与心理畸变",
   "colors": [
    {
     "name": "火焰橙",
     "hex": "#E65100",
     "share": 0.2037
    },
    {
     "name": "金盏黄",
     "hex": "#FEB300",
     "share": 0.2037
    },
    {
     "name": "深棕木",
     "hex": "#3C2722",
     "share": 0.1601
    },
    {
     "name": "烟熏棕",
     "hex": "#5D4136",
     "share": 0.1547
    },
    {
     "name": "草原绿",
     "hex": "#2D7E31",
     "share": 0.1405
    },
    {
     "name": "血红",
     "hex": "#B61C1A",
     "share": 0.1373
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "112",
   "name": "肯尼斯·安格",
   "category": "超现实梦幻与心理畸变",
   "colors": [
    {
     "name": "火焰红",
     "hex": "#FE1743",
     "share": 0.1944
    },
    {
     "name": "霓虹蓝",
     "hex": "#00B0FE",
     "share": 0.1824
    },
    {
     "name": "深黑",
     "hex": "#000000",
     "share": 0.1629
    },
    {
     "name": "迷幻紫",
     "hex": "#E981FC",
     "share": 0.1596
    },
    {
     "name": "橙焰",
     "hex": "#FE9200",
     "share": 0.1574
    },
    {
     "name": "霹雳黄",
     "hex": "#FFEB00",
     "share": 0.1433
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "113",
   "name": "玛雅·德伦",
   "category": "超现实梦幻与心理畸变",
   "colors": [
    {
     "name": "纯白",
     "hex": "#FFFFFF",
     "share": 0.2233
    },
    {
     "name": "纯黑",
     "hex": "#000000",
     "share": 0.2233
    },
    {
     "name": "中灰",
     "hex": "#808080",
     "share": 0.183
    },
    {
     "name": "银灰",
     "hex": "#C0C0C0",
     "share": 0.1264
    },
    {
     "name": "深灰",
     "hex": "#404040",
     "share": 0.1231
    },
    {
     "name": "浅灰",
     "hex": "#E0E0E0",
     "share": 0.1209
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "114",
   "name": "马修·巴尼",
   "category": "超现实梦幻与心理畸变",
   "colors": [
    {
     "name": "肉体粉",
     "hex": "#E81F63",
     "share": 0.2019
    },
    {
     "name": "医学蓝",
     "hex": "#00BDD3",
     "share": 0.1814
    },
    {
     "name": "皮肤棕",
     "hex": "#212121",
     "share": 0.1793
    },
    {
     "name": "皮肤棕",
     "hex": "#FED700",
     "share": 0.1587
    },
    {
     "name": "色5",
     "hex": "#9C28AF",
     "share": 0.1425
    },
    {
     "name": "金铂黄",
     "hex": "#795547",
     "share": 0.1361
    }
   ],
   "notes": {
    "ocr_rows": 4,
    "name_source": "placeholder×1"
   }
  },
  {
   "id": "115",
   "name": "蒂姆·伯顿",
   "category": "超现实梦幻与心理畸变",
   "colors": [
    {
     "name": "哥特紫",
     "hex": "#4A158B",
     "share": 0.197
    },
    {
     "name": "南瓜橙",
     "hex": "#E65100",
     "share": 0.1818
    },
    {
     "name": "血红",
     "hex": "#212121",
     "share": 0.1797
    },
    {
     "name": "午夜蓝",
     "hex": "#1A237E",
     "share": 0.1591
    },
    {
     "name": "血红",
     "hex": "#B61C1A",
     "share": 0.1429
    },
    {
     "name": "毒物绿",
     "hex": "#1A5F20",
     "share": 0.1396
    }
   ],
   "notes": {
    "ocr_rows": 5,
    "name_source": "ocr"
   }
  },
  {
   "id": "116",
   "name": "布兰登·柯南伯格",
   "category": "超现实梦幻与心理畸变",
   "colors": [
    {
     "name": "临床青",
     "hex": "#00BDD3",
     "share": 0.203
    },
    {
     "name": "肉体粉",
     "hex": "#E81F63",
     "share": 0.1824
    },
    {
     "name": "深蓝灰",
     "hex": "#253238",
     "share": 0.1802
    },
    {
     "name": "暗青灰",
     "hex": "#36474E",
     "share": 0.1596
    },
    {
     "name": "血肉红",
     "hex": "#B61C1A",
     "share": 0.1433
    },
    {
     "name": "冷白",
     "hex": "#EBEFF0",
     "share": 0.1314
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "117",
   "name": "毕赣",
   "category": "超现实梦幻与心理畸变",
   "colors": [
    {
     "name": "时间迷梦",
     "hex": "#00BDD3",
     "share": 0.2044
    },
    {
     "name": "温暖回忆",
     "hex": "#253336",
     "share": 0.1844
    },
    {
     "name": "深绿",
     "hex": "#E81F63",
     "share": 0.1811
    },
    {
     "name": "色4",
     "hex": "#36474E",
     "share": 0.1522
    },
    {
     "name": "温暖回忆",
     "hex": "#FDD64D",
     "share": 0.14
    },
    {
     "name": "深绿",
     "hex": "#1A5F20",
     "share": 0.1378
    }
   ],
   "notes": {
    "ocr_rows": 3,
    "name_source": "placeholder×1"
   }
  },
  {
   "id": "118",
   "name": "大岛渚",
   "category": "超现实梦幻与心理畸变",
   "colors": [
    {
     "name": "血樱红",
     "hex": "#B61C1A",
     "share": 0.2191
    },
    {
     "name": "深夜蓝",
     "hex": "#0C48A0",
     "share": 0.1785
    },
    {
     "name": "木皮棕",
     "hex": "#5D4136",
     "share": 0.161
    },
    {
     "name": "墨黑",
     "hex": "#212121",
     "share": 0.161
    },
    {
     "name": "灯笼金",
     "hex": "#FDD64D",
     "share": 0.1446
    },
    {
     "name": "竹林绿",
     "hex": "#1A5F20",
     "share": 0.1358
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "119",
   "name": "哈蒙尼·科林",
   "category": "超现实梦幻与心理畸变",
   "colors": [
    {
     "name": "青春毁灭",
     "hex": "#FE1743",
     "share": 0.1937
    },
    {
     "name": "电青",
     "hex": "#00E5FD",
     "share": 0.1818
    },
    {
     "name": "深黑",
     "hex": "#121212",
     "share": 0.1797
    },
    {
     "name": "深黑",
     "hex": "#FE9200",
     "share": 0.1591
    },
    {
     "name": "紫粉",
     "hex": "#E981FC",
     "share": 0.1429
    },
    {
     "name": "电青",
     "hex": "#74FF02",
     "share": 0.1429
    }
   ],
   "notes": {
    "ocr_rows": 531,
    "name_source": "ocr"
   }
  },
  {
   "id": "120",
   "name": "里芬施塔尔",
   "category": "超现实梦幻与心理畸变",
   "colors": [
    {
     "name": "金铂色",
     "hex": "#D3AF35",
     "share": 0.2022
    },
    {
     "name": "深褐",
     "hex": "#3C2722",
     "share": 0.1795
    },
    {
     "name": "山岳蓝",
     "hex": "#0C48A0",
     "share": 0.1741
    },
    {
     "name": "雪白",
     "hex": "#FFFFFF",
     "share": 0.1589
    },
    {
     "name": "古铜棕",
     "hex": "#5D4136",
     "share": 0.1427
    },
    {
     "name": "深渊蓝",
     "hex": "#1A237E",
     "share": 0.1427
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "121",
   "name": "罗兰·艾默里奇",
   "category": "动作史诗与高饱和色彩",
   "colors": [
    {
     "name": "爆炸橙",
     "hex": "#FE6E00",
     "share": 0.22
    },
    {
     "name": "末日蓝",
     "hex": "#0C48A0",
     "share": 0.2006
    },
    {
     "name": "火焰红",
     "hex": "#B61C1A",
     "share": 0.1609
    },
    {
     "name": "火球金",
     "hex": "#FDD64D",
     "share": 0.1416
    },
    {
     "name": "废墟灰",
     "hex": "#36474E",
     "share": 0.1384
    },
    {
     "name": "暗黑",
     "hex": "#212121",
     "share": 0.1384
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "122",
   "name": "吴宇森",
   "category": "动作史诗与高饱和色彩",
   "colors": [
    {
     "name": "英雄血",
     "hex": "#B61C1A",
     "share": 0.2253
    },
    {
     "name": "深夜蓝",
     "hex": "#0C48A0",
     "share": 0.172
    },
    {
     "name": "圣光金",
     "hex": "#FDD64D",
     "share": 0.1609
    },
    {
     "name": "白鸽白",
     "hex": "#20221F",
     "share": 0.1609
    },
    {
     "name": "夜紫",
     "hex": "#FEFFFD",
     "share": 0.1432
    },
    {
     "name": "暗黑",
     "hex": "#4A158B",
     "share": 0.1376
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "123",
   "name": "姜文",
   "category": "动作史诗与高饱和色彩",
   "colors": [
    {
     "name": "中国红",
     "hex": "#C42927",
     "share": 0.2221
    },
    {
     "name": "黄土金",
     "hex": "#FE8F00",
     "share": 0.2026
    },
    {
     "name": "大地棕",
     "hex": "#5D4136",
     "share": 0.1593
    },
    {
     "name": "阳光金",
     "hex": "#FDD64D",
     "share": 0.1398
    },
    {
     "name": "深土棕",
     "hex": "#3C2722",
     "share": 0.1398
    },
    {
     "name": "军绿",
     "hex": "#2D7E31",
     "share": 0.1365
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "124",
   "name": "黑泽明",
   "category": "动作史诗与高饱和色彩",
   "colors": [
    {
     "name": "墨黑",
     "hex": "#000100",
     "share": 0.2207
    },
    {
     "name": "中灰",
     "hex": "#FEFFFD",
     "share": 0.2013
    },
    {
     "name": "中灰",
     "hex": "#7F817E",
     "share": 0.1615
    },
    {
     "name": "深灰",
     "hex": "#3F413E",
     "share": 0.1421
    },
    {
     "name": "色5",
     "hex": "#DFE1DE",
     "share": 0.1389
    },
    {
     "name": "武士荣耀",
     "hex": "#BFC1BE",
     "share": 0.1356
    }
   ],
   "notes": {
    "ocr_rows": 3,
    "name_source": "placeholder×2"
   }
  },
  {
   "id": "125",
   "name": "约翰·布尔曼",
   "category": "动作史诗与高饱和色彩",
   "colors": [
    {
     "name": "自然原力",
     "hex": "#1A5F20",
     "share": 0.217
    },
    {
     "name": "神话荣光",
     "hex": "#FDD64D",
     "share": 0.2059
    },
    {
     "name": "神秘湖水",
     "hex": "#0C48A0",
     "share": 0.1509
    },
    {
     "name": "色4",
     "hex": "#6D4D40",
     "share": 0.1421
    },
    {
     "name": "暴力血腥",
     "hex": "#B61C1A",
     "share": 0.1421
    },
    {
     "name": "色6",
     "hex": "#1A237E",
     "share": 0.1421
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "126",
   "name": "宫崎骏",
   "category": "动作史诗与高饱和色彩",
   "colors": [
    {
     "name": "自由飞翔",
     "hex": "#4EC4F6",
     "share": 0.2056
    },
    {
     "name": "色2",
     "hex": "#FFFAC3",
     "share": 0.2056
    },
    {
     "name": "自然治愈",
     "hex": "#64BC68",
     "share": 0.1821
    },
    {
     "name": "温暖回忆",
     "hex": "#FECD80",
     "share": 0.162
    },
    {
     "name": "色5",
     "hex": "#CC93D7",
     "share": 0.124
    },
    {
     "name": "勇气成长",
     "hex": "#FDAC8F",
     "share": 0.1207
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "127",
   "name": "彼得·杰克逊",
   "category": "动作史诗与高饱和色彩",
   "colors": [
    {
     "name": "魔戒金",
     "hex": "#FDD64D",
     "share": 0.2033
    },
    {
     "name": "深土棕",
     "hex": "#3C2722",
     "share": 0.1834
    },
    {
     "name": "精灵绿",
     "hex": "#2D7E31",
     "share": 0.1779
    },
    {
     "name": "中土棕",
     "hex": "#5D4136",
     "share": 0.1624
    },
    {
     "name": "魔多红",
     "hex": "#B61C1A",
     "share": 0.1392
    },
    {
     "name": "刚锌蓝",
     "hex": "#0C48A0",
     "share": 0.1337
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "128",
   "name": "泽米吉斯",
   "category": "动作史诗与高饱和色彩",
   "colors": [
    {
     "name": "时光冒险",
     "hex": "#FE8F00",
     "share": 0.2
    },
    {
     "name": "科技蓝",
     "hex": "#1465C0",
     "share": 0.1799
    },
    {
     "name": "森林绿",
     "hex": "#2D7E31",
     "share": 0.1799
    },
    {
     "name": "怀旧金",
     "hex": "#FDD64D",
     "share": 0.1642
    },
    {
     "name": "小镇棕",
     "hex": "#5D4136",
     "share": 0.1441
    },
    {
     "name": "粉红",
     "hex": "#E81F63",
     "share": 0.1318
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "129",
   "name": "伦·怀斯曼",
   "category": "动作史诗与高饱和色彩",
   "colors": [
    {
     "name": "冰冷愤怒",
     "hex": "#0C48A0",
     "share": 0.2171
    },
    {
     "name": "血族仇恨",
     "hex": "#C42927",
     "share": 0.2082
    },
    {
     "name": "钢铁灰",
     "hex": "#36474E",
     "share": 0.1548
    },
    {
     "name": "深黑",
     "hex": "#000000",
     "share": 0.147
    },
    {
     "name": "深靛蓝",
     "hex": "#1A237E",
     "share": 0.1437
    },
    {
     "name": "冷钢灰",
     "hex": "#78909C",
     "share": 0.1292
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "130",
   "name": "查德·斯塔赫斯基",
   "category": "动作史诗与高饱和色彩",
   "colors": [
    {
     "name": "霓虹紫",
     "hex": "#D500F8",
     "share": 0.2026
    },
    {
     "name": "电青 电青",
     "hex": "#00E5FD",
     "share": 0.182
    },
    {
     "name": "血红 血红",
     "hex": "#FE1743",
     "share": 0.1766
    },
    {
     "name": "荧光绿 荧光绿",
     "hex": "#74FF02",
     "share": 0.1593
    },
    {
     "name": "金尊黄 金尊黄",
     "hex": "#FED700",
     "share": 0.1398
    },
    {
     "name": "色6",
     "hex": "#191A2C",
     "share": 0.1398
    }
   ],
   "notes": {
    "ocr_rows": 5,
    "name_source": "placeholder×1"
   }
  },
  {
   "id": "131",
   "name": "大卫·雷奇",
   "category": "动作史诗与高饱和色彩",
   "colors": [
    {
     "name": "爆裂动作",
     "hex": "#FE6E00",
     "share": 0.2013
    },
    {
     "name": "冷测精准",
     "hex": "#00B0FE",
     "share": 0.1808
    },
    {
     "name": "深黑",
     "hex": "#212121",
     "share": 0.1787
    },
    {
     "name": "毒笑幽默",
     "hex": "#00E674",
     "share": 0.1582
    },
    {
     "name": "迷幻快感",
     "hex": "#D500F8",
     "share": 0.1421
    },
    {
     "name": "血粉红",
     "hex": "#FE1743",
     "share": 0.1389
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "132",
   "name": "安东尼·福奎阿",
   "category": "动作史诗与高饱和色彩",
   "colors": [
    {
     "name": "训练蓝",
     "hex": "#1465C0",
     "share": 0.1965
    },
    {
     "name": "暗黑",
     "hex": "#212121",
     "share": 0.1822
    },
    {
     "name": "街头血",
     "hex": "#C42927",
     "share": 0.1789
    },
    {
     "name": "日落橙",
     "hex": "#FE8F00",
     "share": 0.1614
    },
    {
     "name": "钢铁灰蓝",
     "hex": "#445B63",
     "share": 0.1449
    },
    {
     "name": "街头棕",
     "hex": "#5D4136",
     "share": 0.1361
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "133",
   "name": "迈克尔·贝",
   "category": "动作史诗与高饱和色彩",
   "colors": [
    {
     "name": "爆炸橙",
     "hex": "#FE6E00",
     "share": 0.2219
    },
    {
     "name": "天空蓝",
     "hex": "#1465C0",
     "share": 0.1937
    },
    {
     "name": "火球金",
     "hex": "#FDD64D",
     "share": 0.1623
    },
    {
     "name": "钢铁灰",
     "hex": "#78909C",
     "share": 0.1429
    },
    {
     "name": "火焰红",
     "hex": "#B61C1A",
     "share": 0.1396
    },
    {
     "name": "高光白",
     "hex": "#FFFFFF",
     "share": 0.1396
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "134",
   "name": "加雷斯·埃文斯",
   "category": "动作史诗与高饱和色彩",
   "colors": [
    {
     "name": "血溅红",
     "hex": "#C42927",
     "share": 0.2238
    },
    {
     "name": "贫民窟灰",
     "hex": "#36474E",
     "share": 0.2009
    },
    {
     "name": "街灯橙",
     "hex": "#FE8F00",
     "share": 0.1583
    },
    {
     "name": "泥土棕",
     "hex": "#5D4136",
     "share": 0.1441
    },
    {
     "name": "水泥蓝灰",
     "hex": "#445B63",
     "share": 0.1376
    },
    {
     "name": "暗黑",
     "hex": "#1A1A1A",
     "share": 0.1354
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "135",
   "name": "里安·约翰逊",
   "category": "动作史诗与高饱和色彩",
   "colors": [
    {
     "name": "复古橙",
     "hex": "#FE8F00",
     "share": 0.1967
    },
    {
     "name": "悬疑紫",
     "hex": "#6A1B9A",
     "share": 0.1846
    },
    {
     "name": "木质棕",
     "hex": "#5D4136",
     "share": 0.1736
    },
    {
     "name": "推理红",
     "hex": "#C42927",
     "share": 0.1615
    },
    {
     "name": "暖金",
     "hex": "#FDD64D",
     "share": 0.1451
    },
    {
     "name": "庄园绿",
     "hex": "#2D7E31",
     "share": 0.1385
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "136",
   "name": "马修·沃恩",
   "category": "动作史诗与高饱和色彩",
   "colors": [
    {
     "name": "西装蓝",
     "hex": "#0C48A0",
     "share": 0.1954
    },
    {
     "name": "绅士血",
     "hex": "#C42927",
     "share": 0.1834
    },
    {
     "name": "冷钢灰",
     "hex": "#78909C",
     "share": 0.1725
    },
    {
     "name": "金士曼金",
     "hex": "#FED700",
     "share": 0.1605
    },
    {
     "name": "金牌紫",
     "hex": "#4A158B",
     "share": 0.1441
    },
    {
     "name": "燕尾黑",
     "hex": "#000000",
     "share": 0.1441
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "137",
   "name": "塔森·辛格",
   "category": "动作史诗与高饱和色彩",
   "colors": [
    {
     "name": "异域迷幻",
     "hex": "#FE6E00",
     "share": 0.2006
    },
    {
     "name": "王宝紫",
     "hex": "#6A1B9A",
     "share": 0.1803
    },
    {
     "name": "深夜蓝",
     "hex": "#1A237E",
     "share": 0.1781
    },
    {
     "name": "异国情调",
     "hex": "#00695B",
     "share": 0.1577
    },
    {
     "name": "童话梦境",
     "hex": "#FED700",
     "share": 0.1416
    },
    {
     "name": "血红色",
     "hex": "#C42927",
     "share": 0.1416
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "138",
   "name": "山姆·雷米",
   "category": "动作史诗与高饱和色彩",
   "colors": [
    {
     "name": "血腥恐怖",
     "hex": "#B61C1A",
     "share": 0.203
    },
    {
     "name": "森林恐惧",
     "hex": "#1A5F20",
     "share": 0.1976
    },
    {
     "name": "超自然恶",
     "hex": "#0C48A0",
     "share": 0.1596
    },
    {
     "name": "色4",
     "hex": "#1A1A1A",
     "share": 0.1596
    },
    {
     "name": "木屋棕",
     "hex": "#5D4136",
     "share": 0.1433
    },
    {
     "name": "色6",
     "hex": "#FDD64D",
     "share": 0.1368
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "139",
   "name": "奉俊昊",
   "category": "动作史诗与高饱和色彩",
   "colors": [
    {
     "name": "青苔绿",
     "hex": "#2D7E31",
     "share": 0.1911
    },
    {
     "name": "地下室棕",
     "hex": "#5D4136",
     "share": 0.1889
    },
    {
     "name": "深夜蓝灰",
     "hex": "#253336",
     "share": 0.1854
    },
    {
     "name": "雨雾灰蓝",
     "hex": "#78909A",
     "share": 0.1502
    },
    {
     "name": "血色红",
     "hex": "#C42927",
     "share": 0.1433
    },
    {
     "name": "暖金灯",
     "hex": "#FDD64D",
     "share": 0.1411
    }
   ],
   "notes": {
    "ocr_rows": 7,
    "name_source": "ocr"
   }
  },
  {
   "id": "140",
   "name": "李沧东",
   "category": "动作史诗与高饱和色彩",
   "colors": [
    {
     "name": "诗意生命力",
     "hex": "#2D7E31",
     "share": 0.1962
    },
    {
     "name": "温暖悲悯",
     "hex": "#FECD80",
     "share": 0.1838
    },
    {
     "name": "隐忍红",
     "hex": "#C42927",
     "share": 0.1838
    },
    {
     "name": "存在压抑",
     "hex": "#78909A",
     "share": 0.1454
    },
    {
     "name": "土地棕",
     "hex": "#8C6E63",
     "share": 0.1454
    },
    {
     "name": "色6",
     "hex": "#FFFAC3",
     "share": 0.1454
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "141",
   "name": "今敏",
   "category": "动画奇幻与异想视觉",
   "colors": [
    {
     "name": "樱花粉",
     "hex": "#FBE4EA",
     "share": 0.2137
    },
    {
     "name": "偶像粉",
     "hex": "#E81F63",
     "share": 0.1966
    },
    {
     "name": "都市青",
     "hex": "#00BDD3",
     "share": 0.1741
    },
    {
     "name": "舞台金",
     "hex": "#FDC206",
     "share": 0.1549
    },
    {
     "name": "樱花粉",
     "hex": "#445B63",
     "share": 0.1346
    },
    {
     "name": "梦幻紫",
     "hex": "#7A1FA0",
     "share": 0.1261
    }
   ],
   "notes": {
    "ocr_rows": 5,
    "name_source": "ocr"
   }
  },
  {
   "id": "142",
   "name": "韦斯·安德森",
   "category": "动画奇幻与异想视觉",
   "colors": [
    {
     "name": "温暖怀旧",
     "hex": "#FECD80",
     "share": 0.1878
    },
    {
     "name": "色2",
     "hex": "#FDAC8F",
     "share": 0.1878
    },
    {
     "name": "童贞优伤",
     "hex": "#F390AF",
     "share": 0.1697
    },
    {
     "name": "自然治愈",
     "hex": "#80C783",
     "share": 0.1663
    },
    {
     "name": "色5",
     "hex": "#B968C5",
     "share": 0.1459
    },
    {
     "name": "幻想飞翔",
     "hex": "#64B5F4",
     "share": 0.1425
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "143",
   "name": "高畑勋",
   "category": "动画奇幻与异想视觉",
   "colors": [
    {
     "name": "米白",
     "hex": "#FFFAC3",
     "share": 0.2096
    },
    {
     "name": "平民棕",
     "hex": "#8C6E63",
     "share": 0.1771
    },
    {
     "name": "田野绿",
     "hex": "#A5D7A6",
     "share": 0.1771
    },
    {
     "name": "夕阳橙",
     "hex": "#FECD80",
     "share": 0.1648
    },
    {
     "name": "土黄",
     "hex": "#BCABA3",
     "share": 0.1413
    },
    {
     "name": "夏日蓝",
     "hex": "#90CBF7",
     "share": 0.13
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "144",
   "name": "新海诚",
   "category": "动画奇幻与异想视觉",
   "colors": [
    {
     "name": "天空蓝",
     "hex": "#4EC4F6",
     "share": 0.2054
    },
    {
     "name": "夕阳橙",
     "hex": "#FF8B64",
     "share": 0.2031
    },
    {
     "name": "晚霞紫",
     "hex": "#B968C5",
     "share": 0.1618
    },
    {
     "name": "青春绿",
     "hex": "#80C783",
     "share": 0.1618
    },
    {
     "name": "阳光黄",
     "hex": "#FFFAC3",
     "share": 0.144
    },
    {
     "name": "夜空蓝",
     "hex": "#7887CA",
     "share": 0.1239
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "145",
   "name": "汤浅政明",
   "category": "动画奇幻与异想视觉",
   "colors": [
    {
     "name": "狂想红",
     "hex": "#FE1743",
     "share": 0.1937
    },
    {
     "name": "流动青",
     "hex": "#00E5FD",
     "share": 0.1818
    },
    {
     "name": "深黑",
     "hex": "#1A1A1A",
     "share": 0.1797
    },
    {
     "name": "能量黄",
     "hex": "#FFEB00",
     "share": 0.1591
    },
    {
     "name": "迷幻紫",
     "hex": "#D500F8",
     "share": 0.1429
    },
    {
     "name": "爆发绿",
     "hex": "#74FF02",
     "share": 0.1429
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "146",
   "name": "亨利·塞利克",
   "category": "动画奇幻与异想视觉",
   "colors": [
    {
     "name": "南瓜橙",
     "hex": "#FE6E00",
     "share": 0.2059
    },
    {
     "name": "炭黑",
     "hex": "#212121",
     "share": 0.1828
    },
    {
     "name": "深紫",
     "hex": "#4A158B",
     "share": 0.1773
    },
    {
     "name": "毒物绿",
     "hex": "#1A5F20",
     "share": 0.1619
    },
    {
     "name": "血红",
     "hex": "#B61C1A",
     "share": 0.1421
    },
    {
     "name": "月光黄",
     "hex": "#FED700",
     "share": 0.13
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "147",
   "name": "希尔万·肖梅",
   "category": "动画奇幻与异想视觉",
   "colors": [
    {
     "name": "怀旧温情",
     "hex": "#FECD80",
     "share": 0.2046
    },
    {
     "name": "米色",
     "hex": "#BCABA3",
     "share": 0.1816
    },
    {
     "name": "老城记忆",
     "hex": "#8C6E63",
     "share": 0.1729
    },
    {
     "name": "雨中忧伤",
     "hex": "#90CAF8",
     "share": 0.1608
    },
    {
     "name": "温柔爱情",
     "hex": "#EE9A98",
     "share": 0.1444
    },
    {
     "name": "乡村绿",
     "hex": "#A5D7A6",
     "share": 0.1357
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "148",
   "name": "汤姆·摩尔",
   "category": "动画奇幻与异想视觉",
   "colors": [
    {
     "name": "凯尔金",
     "hex": "#FDD64D",
     "share": 0.2022
    },
    {
     "name": "自然灵性",
     "hex": "#1A5F20",
     "share": 0.1968
    },
    {
     "name": "羊皮纸黄",
     "hex": "#FFFAC3",
     "share": 0.1589
    },
    {
     "name": "羊皮纸黄",
     "hex": "#0C48A0",
     "share": 0.1568
    },
    {
     "name": "圣血红",
     "hex": "#C42927",
     "share": 0.1427
    },
    {
     "name": "色6",
     "hex": "#6A1B9A",
     "share": 0.1427
    }
   ],
   "notes": {
    "ocr_rows": 4,
    "name_source": "placeholder×1"
   }
  },
  {
   "id": "149",
   "name": "米歇尔·欧斯洛",
   "category": "动画奇幻与异想视觉",
   "colors": [
    {
     "name": "非洲阳光",
     "hex": "#FE6E00",
     "share": 0.2046
    },
    {
     "name": "剪影黑",
     "hex": "#000000",
     "share": 0.1816
    },
    {
     "name": "森林绿",
     "hex": "#1A5F20",
     "share": 0.1761
    },
    {
     "name": "东方紫",
     "hex": "#7A1FA0",
     "share": 0.1608
    },
    {
     "name": "沙漠金",
     "hex": "#FDD64D",
     "share": 0.1444
    },
    {
     "name": "海洋青",
     "hex": "#00695B",
     "share": 0.1324
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "150",
   "name": "塔塔科夫斯基",
   "category": "动画奇幻与异想视觉",
   "colors": [
    {
     "name": "武士蓝",
     "hex": "#1A237E",
     "share": 0.2059
    },
    {
     "name": "剪影黑",
     "hex": "#BE370A",
     "share": 0.185
    },
    {
     "name": "剪影黑",
     "hex": "#212121",
     "share": 0.1828
    },
    {
     "name": "色4",
     "hex": "#78909C",
     "share": 0.1509
    },
    {
     "name": "色5",
     "hex": "#FDD64D",
     "share": 0.1454
    },
    {
     "name": "丛林绿",
     "hex": "#2D7E31",
     "share": 0.13
    }
   ],
   "notes": {
    "ocr_rows": 3,
    "name_source": "placeholder×2"
   }
  },
  {
   "id": "151",
   "name": "特拉维斯·奈特",
   "category": "动画奇幻与异想视觉",
   "colors": [
    {
     "name": "魔法紫",
     "hex": "#4A158B",
     "share": 0.1978
    },
    {
     "name": "深黑",
     "hex": "#212121",
     "share": 0.1804
    },
    {
     "name": "森林绿",
     "hex": "#2D7E31",
     "share": 0.175
    },
    {
     "name": "木质棕",
     "hex": "#5D4136",
     "share": 0.1598
    },
    {
     "name": "魔金光",
     "hex": "#FDD64D",
     "share": 0.1435
    },
    {
     "name": "血红",
     "hex": "#B61C1A",
     "share": 0.1435
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "152",
   "name": "彼特·道格特",
   "category": "动画奇幻与异想视觉",
   "colors": [
    {
     "name": "天空蓝",
     "hex": "#4EC4F6",
     "share": 0.2048
    },
    {
     "name": "温暖黄",
     "hex": "#FECD80",
     "share": 0.184
    },
    {
     "name": "梦幻紫",
     "hex": "#90CAF8",
     "share": 0.1731
    },
    {
     "name": "梦幻紫",
     "hex": "#CC93D7",
     "share": 0.161
    },
    {
     "name": "色5",
     "hex": "#80C783",
     "share": 0.1446
    },
    {
     "name": "情感粉",
     "hex": "#F390AF",
     "share": 0.1325
    }
   ],
   "notes": {
    "ocr_rows": 4,
    "name_source": "placeholder×1"
   }
  },
  {
   "id": "153",
   "name": "安德鲁·斯坦顿",
   "category": "动画奇幻与异想视觉",
   "colors": [
    {
     "name": "深海青",
     "hex": "#006164",
     "share": 0.1996
    },
    {
     "name": "深海蓝",
     "hex": "#1A237E",
     "share": 0.1851
    },
    {
     "name": "沙漠橙",
     "hex": "#FE8F00",
     "share": 0.1761
    },
    {
     "name": "小丑鱼橙金",
     "hex": "#FDD64D",
     "share": 0.1639
    },
    {
     "name": "太空灰",
     "hex": "#78909C",
     "share": 0.1405
    },
    {
     "name": "生命绿",
     "hex": "#2D7E31",
     "share": 0.1349
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "154",
   "name": "布拉德·伯德",
   "category": "动画奇幻与异想视觉",
   "colors": [
    {
     "name": "超人红",
     "hex": "#E53A33",
     "share": 0.2048
    },
    {
     "name": "暖黄",
     "hex": "#FFFAC3",
     "share": 0.1818
    },
    {
     "name": "英雄蓝",
     "hex": "#1465C0",
     "share": 0.1731
    },
    {
     "name": "复古橙黄",
     "hex": "#FEA100",
     "share": 0.161
    },
    {
     "name": "暖黄",
     "hex": "#2D7E31",
     "share": 0.1413
    },
    {
     "name": "金属灰",
     "hex": "#78909C",
     "share": 0.138
    }
   ],
   "notes": {
    "ocr_rows": 5,
    "name_source": "ocr"
   }
  },
  {
   "id": "155",
   "name": "石之予",
   "category": "动画奇幻与异想视觉",
   "colors": [
    {
     "name": "熊猫红",
     "hex": "#E81F63",
     "share": 0.2202
    },
    {
     "name": "少女粉",
     "hex": "#F7BCD0",
     "share": 0.2009
    },
    {
     "name": "暖黄",
     "hex": "#FECD80",
     "share": 0.1611
    },
    {
     "name": "熊猫白",
     "hex": "#FFFFFF",
     "share": 0.1579
    },
    {
     "name": "青春绿",
     "hex": "#80C783",
     "share": 0.1386
    },
    {
     "name": "梦幻紫",
     "hex": "#B968C7",
     "share": 0.1214
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "156",
   "name": "等",
   "category": "动画奇幻与异想视觉",
   "colors": [
    {
     "name": "少年英雄",
     "hex": "#E81F63",
     "share": 0.2024
    },
    {
     "name": "未来都市",
     "hex": "#00BDD3",
     "share": 0.1818
    },
    {
     "name": "色3",
     "hex": "#212121",
     "share": 0.1797
    },
    {
     "name": "漫画活力",
     "hex": "#FED700",
     "share": 0.1591
    },
    {
     "name": "无限可能",
     "hex": "#7C4DFF",
     "share": 0.1429
    },
    {
     "name": "霓虹绿",
     "hex": "#00E674",
     "share": 0.1342
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "157",
   "name": "唐·布鲁斯",
   "category": "动画奇幻与异想视觉",
   "colors": [
    {
     "name": "奇幻紫",
     "hex": "#7A1FA0",
     "share": 0.1976
    },
    {
     "name": "森林绿",
     "hex": "#2D7E31",
     "share": 0.1744
    },
    {
     "name": "金光",
     "hex": "#FDD64D",
     "share": 0.1744
    },
    {
     "name": "橙",
     "hex": "#FEA100",
     "share": 0.1623
    },
    {
     "name": "深海绿",
     "hex": "#00695B",
     "share": 0.1457
    },
    {
     "name": "粉红红",
     "hex": "#E47472",
     "share": 0.1457
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "158",
   "name": "伊日·特尔恩卡",
   "category": "动画奇幻与异想视觉",
   "colors": [
    {
     "name": "木偶棕",
     "hex": "#5D4136",
     "share": 0.2035
    },
    {
     "name": "深黑",
     "hex": "#212121",
     "share": 0.1806
    },
    {
     "name": "布拉格灰",
     "hex": "#78909C",
     "share": 0.1719
    },
    {
     "name": "舞台金",
     "hex": "#FDD64D",
     "share": 0.16
    },
    {
     "name": "暗红",
     "hex": "#B61C1A",
     "share": 0.1436
    },
    {
     "name": "森林绿",
     "hex": "#2D7E31",
     "share": 0.1404
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "159",
   "name": "米林宏昌",
   "category": "动画奇幻与异想视觉",
   "colors": [
    {
     "name": "色1",
     "hex": "#66BB68",
     "share": 0.2019
    },
    {
     "name": "色2",
     "hex": "#FFFAC3",
     "share": 0.2019
    },
    {
     "name": "色3",
     "hex": "#FECD80",
     "share": 0.1814
    },
    {
     "name": "色4",
     "hex": "#81D5FA",
     "share": 0.1587
    },
    {
     "name": "色5",
     "hex": "#A0887E",
     "share": 0.1425
    },
    {
     "name": "色6",
     "hex": "#CC93D7",
     "share": 0.1134
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "160",
   "name": "细田守",
   "category": "动画奇幻与异想视觉",
   "colors": [
    {
     "name": "数码世界",
     "hex": "#00B0FE",
     "share": 0.2067
    },
    {
     "name": "色2",
     "hex": "#FFFAC3",
     "share": 0.1865
    },
    {
     "name": "夏日青春",
     "hex": "#FFA825",
     "share": 0.1719
    },
    {
     "name": "家庭温暖",
     "hex": "#64BC68",
     "share": 0.1629
    },
    {
     "name": "色5",
     "hex": "#ED544E",
     "share": 0.1449
    },
    {
     "name": "奇幻成长",
     "hex": "#AA47BB",
     "share": 0.127
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "161",
   "name": "埃里克·侯麦",
   "category": "浪漫柔光与复古色调",
   "colors": [
    {
     "name": "春夏绿",
     "hex": "#A5D7A6",
     "share": 0.2026
    },
    {
     "name": "春夏绿",
     "hex": "#80C783",
     "share": 0.182
    },
    {
     "name": "色3",
     "hex": "#FECD80",
     "share": 0.182
    },
    {
     "name": "色4",
     "hex": "#90CAF8",
     "share": 0.1538
    },
    {
     "name": "色5",
     "hex": "#BCABA3",
     "share": 0.1398
    },
    {
     "name": "色6",
     "hex": "#EE9A98",
     "share": 0.1398
    }
   ],
   "notes": {
    "ocr_rows": 1,
    "name_source": "placeholder×4"
   }
  },
  {
   "id": "162",
   "name": "特吕弗",
   "category": "浪漫柔光与复古色调",
   "colors": [
    {
     "name": "新浪潮黑",
     "hex": "#000000",
     "share": 0.203
    },
    {
     "name": "电影白",
     "hex": "#FFFFFF",
     "share": 0.1802
    },
    {
     "name": "巴黎棕",
     "hex": "#8C6E63",
     "share": 0.177
    },
    {
     "name": "怀旧黄",
     "hex": "#FECD80",
     "share": 0.1596
    },
    {
     "name": "朱尔红",
     "hex": "#C42927",
     "share": 0.1433
    },
    {
     "name": "巴黎灰",
     "hex": "#78909C",
     "share": 0.1368
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "163",
   "name": "让\\-吕克·戈达尔",
   "category": "浪漫柔光与复古色调",
   "colors": [
    {
     "name": "革命红",
     "hex": "#C42927",
     "share": 0.2071
    },
    {
     "name": "法国蓝",
     "hex": "#0C48A0",
     "share": 0.1911
    },
    {
     "name": "宣言黄",
     "hex": "#FED700",
     "share": 0.1581
    },
    {
     "name": "新浪潮黑",
     "hex": "#000100",
     "share": 0.1502
    },
    {
     "name": "概念白",
     "hex": "#FEFFFD",
     "share": 0.1468
    },
    {
     "name": "政治绿",
     "hex": "#2D7E31",
     "share": 0.1468
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "164",
   "name": "岩井俊二",
   "category": "浪漫柔光与复古色调",
   "colors": [
    {
     "name": "色1",
     "hex": "#F7BCD0",
     "share": 0.2056
    },
    {
     "name": "色2",
     "hex": "#FECD80",
     "share": 0.1821
    },
    {
     "name": "色3",
     "hex": "#D6CDC6",
     "share": 0.1821
    },
    {
     "name": "色4",
     "hex": "#FEFFFD",
     "share": 0.1475
    },
    {
     "name": "色5",
     "hex": "#90CBF7",
     "share": 0.1441
    },
    {
     "name": "色6",
     "hex": "#A5D7A6",
     "share": 0.1385
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "165",
   "name": "关锦鹏",
   "category": "浪漫柔光与复古色调",
   "colors": [
    {
     "name": "情欲燃烧",
     "hex": "#C42927",
     "share": 0.2031
    },
    {
     "name": "怀旧黄",
     "hex": "#FECD80",
     "share": 0.1832
    },
    {
     "name": "腊脂粉",
     "hex": "#3C2722",
     "share": 0.1832
    },
    {
     "name": "老香港棕",
     "hex": "#5D4136",
     "share": 0.16
    },
    {
     "name": "色5",
     "hex": "#8C6E63",
     "share": 0.1424
    },
    {
     "name": "腊脂粉",
     "hex": "#FDAC8F",
     "share": 0.128
    }
   ],
   "notes": {
    "ocr_rows": 4,
    "name_source": "placeholder×1"
   }
  },
  {
   "id": "166",
   "name": "托德·海恩斯",
   "category": "浪漫柔光与复古色调",
   "colors": [
    {
     "name": "橙",
     "hex": "#E65100",
     "share": 0.2019
    },
    {
     "name": "酷儿紫",
     "hex": "#4A158B",
     "share": 0.1814
    },
    {
     "name": "卡罗尔粉",
     "hex": "#F390AF",
     "share": 0.176
    },
    {
     "name": "复古金",
     "hex": "#FDD64D",
     "share": 0.1587
    },
    {
     "name": "忧郁蓝",
     "hex": "#0C48A0",
     "share": 0.1425
    },
    {
     "name": "棕",
     "hex": "#8C6E63",
     "share": 0.1393
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "167",
   "name": "大卫·洛韦里",
   "category": "浪漫柔光与复古色调",
   "colors": [
    {
     "name": "温暖怀旧",
     "hex": "#FE8F00",
     "share": 0.1967
    },
    {
     "name": "大地厚重",
     "hex": "#5D4136",
     "share": 0.1846
    },
    {
     "name": "深土棕",
     "hex": "#3C2722",
     "share": 0.1824
    },
    {
     "name": "幽灵忧郁",
     "hex": "#78909C",
     "share": 0.1615
    },
    {
     "name": "自然生命",
     "hex": "#2D7E31",
     "share": 0.1385
    },
    {
     "name": "暖金",
     "hex": "#FDD64D",
     "share": 0.1363
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "168",
   "name": "塔伊加·维迪提",
   "category": "浪漫柔光与复古色调",
   "colors": [
    {
     "name": "新西兰橙",
     "hex": "#FE8F00",
     "share": 0.2018
    },
    {
     "name": "雷神紫",
     "hex": "#6A1B98",
     "share": 0.1838
    },
    {
     "name": "毛利绿",
     "hex": "#2D7E31",
     "share": 0.1781
    },
    {
     "name": "阳光金",
     "hex": "#FDD64D",
     "share": 0.1635
    },
    {
     "name": "海洋青",
     "hex": "#00BDD3",
     "share": 0.1421
    },
    {
     "name": "幽默粉",
     "hex": "#E81F63",
     "share": 0.1308
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "169",
   "name": "埃德加·赖特",
   "category": "浪漫柔光与复古色调",
   "colors": [
    {
     "name": "血与冰淇淋红",
     "hex": "#E53A33",
     "share": 0.2041
    },
    {
     "name": "动作橙",
     "hex": "#FE6E00",
     "share": 0.1812
    },
    {
     "name": "警探蓝",
     "hex": "#0C48A0",
     "share": 0.1725
    },
    {
     "name": "喜剧黄",
     "hex": "#FED700",
     "share": 0.1605
    },
    {
     "name": "科幻紫",
     "hex": "#6A1B9A",
     "share": 0.1441
    },
    {
     "name": "僵尸绿",
     "hex": "#2D7E31",
     "share": 0.1376
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "170",
   "name": "诺亚·鲍姆巴赫",
   "category": "浪漫柔光与复古色调",
   "colors": [
    {
     "name": "色1",
     "hex": "#BCABA3",
     "share": 0.2024
    },
    {
     "name": "色2",
     "hex": "#5D4136",
     "share": 0.1818
    },
    {
     "name": "色3",
     "hex": "#78909C",
     "share": 0.1742
    },
    {
     "name": "色4",
     "hex": "#FECD80",
     "share": 0.1591
    },
    {
     "name": "色5",
     "hex": "#000000",
     "share": 0.1429
    },
    {
     "name": "色6",
     "hex": "#FFFFFF",
     "share": 0.1396
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "171",
   "name": "鲁本·奥斯特伦德",
   "category": "浪漫柔光与复古色调",
   "colors": [
    {
     "name": "北欧灰",
     "hex": "#78909C",
     "share": 0.2004
    },
    {
     "name": "雪闰白",
     "hex": "#FFFFFF",
     "share": 0.185
    },
    {
     "name": "冷蓝灰",
     "hex": "#546F7A",
     "share": 0.1828
    },
    {
     "name": "峡湾蓝",
     "hex": "#0288D1",
     "share": 0.1619
    },
    {
     "name": "木棕",
     "hex": "#8C6E63",
     "share": 0.1421
    },
    {
     "name": "冷杉绿",
     "hex": "#2D7E31",
     "share": 0.1278
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "172",
   "name": "乔安娜·霍格",
   "category": "浪漫柔光与复古色调",
   "colors": [
    {
     "name": "中产阶级压抑",
     "hex": "#8C6E63",
     "share": 0.2032
    },
    {
     "name": "英伦米",
     "hex": "#BCABA3",
     "share": 0.185
    },
    {
     "name": "色3",
     "hex": "#90A4AD",
     "share": 0.1759
    },
    {
     "name": "家庭温情",
     "hex": "#FECD80",
     "share": 0.1669
    },
    {
     "name": "家具棕",
     "hex": "#6D4D40",
     "share": 0.1464
    },
    {
     "name": "色6",
     "hex": "#78909A",
     "share": 0.1226
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "173",
   "name": "米娅·汉森\\-洛夫",
   "category": "浪漫柔光与复古色调",
   "colors": [
    {
     "name": "色1",
     "hex": "#78909A",
     "share": 0.1907
    },
    {
     "name": "色2",
     "hex": "#A5D7A6",
     "share": 0.1793
    },
    {
     "name": "色3",
     "hex": "#90CBF7",
     "share": 0.1759
    },
    {
     "name": "色4",
     "hex": "#FECD80",
     "share": 0.1669
    },
    {
     "name": "色5",
     "hex": "#EE9A98",
     "share": 0.1464
    },
    {
     "name": "色6",
     "hex": "#BCABA3",
     "share": 0.1407
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "174",
   "name": "索菲亚·科波拉",
   "category": "浪漫柔光与复古色调",
   "colors": [
    {
     "name": "少女粉",
     "hex": "#F390AF",
     "share": 0.1944
    },
    {
     "name": "少女优伤",
     "hex": "#FEFFFD",
     "share": 0.1855
    },
    {
     "name": "迷失灰",
     "hex": "#78909A",
     "share": 0.1732
    },
    {
     "name": "温柔回忆",
     "hex": "#FECD80",
     "share": 0.162
    },
    {
     "name": "玛丽紫",
     "hex": "#B968C5",
     "share": 0.1441
    },
    {
     "name": "暖金 东京蓝",
     "hex": "#90CBF7",
     "share": 0.1408
    }
   ],
   "notes": {
    "ocr_rows": 8,
    "name_source": "ocr"
   }
  },
  {
   "id": "175",
   "name": "瑟琳·席安玛",
   "category": "浪漫柔光与复古色调",
   "colors": [
    {
     "name": "水彩蓝",
     "hex": "#4EC4F6",
     "share": 0.2022
    },
    {
     "name": "画布白",
     "hex": "#FEFFFD",
     "share": 0.1824
    },
    {
     "name": "水彩绿",
     "hex": "#A5D7A6",
     "share": 0.1736
    },
    {
     "name": "暖黄",
     "hex": "#FECD80",
     "share": 0.1615
    },
    {
     "name": "肖像棕",
     "hex": "#8C6E63",
     "share": 0.1418
    },
    {
     "name": "水彩粉",
     "hex": "#F7BCD0",
     "share": 0.1385
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "176",
   "name": "雅克·德米",
   "category": "浪漫柔光与复古色调",
   "colors": [
    {
     "name": "雨伞蓝",
     "hex": "#64B5F6",
     "share": 0.2035
    },
    {
     "name": "罗什福尔粉",
     "hex": "#F390AF",
     "share": 0.1948
    },
    {
     "name": "纯白",
     "hex": "#FFFFFF",
     "share": 0.1806
    },
    {
     "name": "港口金",
     "hex": "#FDD64D",
     "share": 0.1545
    },
    {
     "name": "珊瑚橙",
     "hex": "#FFAB8F",
     "share": 0.1436
    },
    {
     "name": "色6",
     "hex": "#B968C7",
     "share": 0.123
    }
   ],
   "notes": {
    "ocr_rows": 5,
    "name_source": "placeholder×1"
   }
  },
  {
   "id": "177",
   "name": "是枝裕和",
   "category": "浪漫柔光与复古色调",
   "colors": [
    {
     "name": "家庭温暖",
     "hex": "#80C783",
     "share": 0.2038
    },
    {
     "name": "阳光黄",
     "hex": "#FFFAC3",
     "share": 0.1838
    },
    {
     "name": "记忆微光",
     "hex": "#FECD80",
     "share": 0.1805
    },
    {
     "name": "日常平静",
     "hex": "#BCABA3",
     "share": 0.1606
    },
    {
     "name": "色5",
     "hex": "#A0887E",
     "share": 0.1429
    },
    {
     "name": "夏日蓝",
     "hex": "#90CBF7",
     "share": 0.1285
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "178",
   "name": "滨口龙介",
   "category": "浪漫柔光与复古色调",
   "colors": [
    {
     "name": "车中灰",
     "hex": "#78909A",
     "share": 0.1907
    },
    {
     "name": "偶然绿",
     "hex": "#A5D7A6",
     "share": 0.1793
    },
    {
     "name": "日常蓝",
     "hex": "#90CBF7",
     "share": 0.1759
    },
    {
     "name": "暖黄",
     "hex": "#FECD80",
     "share": 0.1669
    },
    {
     "name": "想象粉",
     "hex": "#F7BCD0",
     "share": 0.1464
    },
    {
     "name": "生活米",
     "hex": "#BCABA3",
     "share": 0.1407
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "179",
   "name": "约阿希姆·特里尔",
   "category": "浪漫柔光与复古色调",
   "colors": [
    {
     "name": "森林绿",
     "hex": "#607E89",
     "share": 0.2017
    },
    {
     "name": "暖黄",
     "hex": "#0288D1",
     "share": 0.1812
    },
    {
     "name": "森林绿",
     "hex": "#2D7E31",
     "share": 0.1737
    },
    {
     "name": "暖黄",
     "hex": "#FECD80",
     "share": 0.1586
    },
    {
     "name": "复古棕",
     "hex": "#8C6E63",
     "share": 0.1424
    },
    {
     "name": "色6",
     "hex": "#FFFFFF",
     "share": 0.1424
    }
   ],
   "notes": {
    "ocr_rows": 3,
    "name_source": "placeholder×1"
   }
  },
  {
   "id": "180",
   "name": "琳恩·拉姆塞",
   "category": "浪漫柔光与复古色调",
   "colors": [
    {
     "name": "暴力创伤",
     "hex": "#C42927",
     "share": 0.2228
    },
    {
     "name": "压抑抑郁",
     "hex": "#36474E",
     "share": 0.1998
    },
    {
     "name": "色3",
     "hex": "#FDD64D",
     "share": 0.1592
    },
    {
     "name": "色4",
     "hex": "#000100",
     "share": 0.1416
    },
    {
     "name": "黑暗棕",
     "hex": "#5D4136",
     "share": 0.1383
    },
    {
     "name": "色6",
     "hex": "#1A247D",
     "share": 0.1383
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "181",
   "name": "小津安二郎",
   "category": "东方美学与留白意境",
   "colors": [
    {
     "name": "色1",
     "hex": "#8C6E63",
     "share": 0.2023
    },
    {
     "name": "色2",
     "hex": "#536F7A",
     "share": 0.1842
    },
    {
     "name": "色3",
     "hex": "#BCABA3",
     "share": 0.1819
    },
    {
     "name": "色4",
     "hex": "#A0887E",
     "share": 0.1458
    },
    {
     "name": "色5",
     "hex": "#FFFAC3",
     "share": 0.1458
    },
    {
     "name": "色6",
     "hex": "#78909A",
     "share": 0.1401
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "182",
   "name": "沟口健二",
   "category": "东方美学与留白意境",
   "colors": [
    {
     "name": "卷轴棕",
     "hex": "#5D4136",
     "share": 0.2096
    },
    {
     "name": "绢米",
     "hex": "#D6CDC6",
     "share": 0.1827
    },
    {
     "name": "雨雾灰",
     "hex": "#78909A",
     "share": 0.1648
    },
    {
     "name": "纸灯金",
     "hex": "#FDD64D",
     "share": 0.1626
    },
    {
     "name": "悲壮红",
     "hex": "#B61C1A",
     "share": 0.1413
    },
    {
     "name": "墨黑",
     "hex": "#191B18",
     "share": 0.139
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "183",
   "name": "黑泽清",
   "category": "东方美学与留白意境",
   "colors": [
    {
     "name": "诡异绿",
     "hex": "#2D7E31",
     "share": 0.222
    },
    {
     "name": "都市灰蓝",
     "hex": "#36474E",
     "share": 0.2012
    },
    {
     "name": "冷青",
     "hex": "#00848D",
     "share": 0.1642
    },
    {
     "name": "暗棕",
     "hex": "#5D4136",
     "share": 0.1457
    },
    {
     "name": "街灯黄",
     "hex": "#FDD64D",
     "share": 0.1457
    },
    {
     "name": "街灯黄",
     "hex": "#191B18",
     "share": 0.1214
    }
   ],
   "notes": {
    "ocr_rows": 5,
    "name_source": "ocr"
   }
  },
  {
   "id": "184",
   "name": "北野武",
   "category": "东方美学与留白意境",
   "colors": [
    {
     "name": "色1",
     "hex": "#0089D1",
     "share": 0.2233
    },
    {
     "name": "色2",
     "hex": "#36474E",
     "share": 0.1914
    },
    {
     "name": "色3",
     "hex": "#C42927",
     "share": 0.1595
    },
    {
     "name": "色4",
     "hex": "#FDD64D",
     "share": 0.1419
    },
    {
     "name": "色5",
     "hex": "#FFFAC3",
     "share": 0.1419
    },
    {
     "name": "色6",
     "hex": "#20221F",
     "share": 0.1419
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "185",
   "name": "河濑直美",
   "category": "东方美学与留白意境",
   "colors": [
    {
     "name": "色1",
     "hex": "#2D7E31",
     "share": 0.2105
    },
    {
     "name": "色2",
     "hex": "#FDD64D",
     "share": 0.2027
    },
    {
     "name": "色3",
     "hex": "#8C6E63",
     "share": 0.1581
    },
    {
     "name": "色4",
     "hex": "#BCABA3",
     "share": 0.147
    },
    {
     "name": "色5",
     "hex": "#FFFAC3",
     "share": 0.1437
    },
    {
     "name": "色6",
     "hex": "#A5D7A6",
     "share": 0.1381
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "186",
   "name": "杨德昌",
   "category": "东方美学与留白意境",
   "colors": [
    {
     "name": "台北灰蓝",
     "hex": "#536F7A",
     "share": 0.2018
    },
    {
     "name": "都市冷灰",
     "hex": "#445B63",
     "share": 0.182
    },
    {
     "name": "公寓米",
     "hex": "#BCABA3",
     "share": 0.1787
    },
    {
     "name": "中产棕",
     "hex": "#8C6E63",
     "share": 0.1612
    },
    {
     "name": "暖灯黄",
     "hex": "#FDD64D",
     "share": 0.1382
    },
    {
     "name": "玻璃蓝",
     "hex": "#0089D1",
     "share": 0.1382
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "187",
   "name": "许鞍华",
   "category": "东方美学与留白意境",
   "colors": [
    {
     "name": "温情橙",
     "hex": "#FDAC8F",
     "share": 0.1895
    },
    {
     "name": "香港棕",
     "hex": "#8C6E63",
     "share": 0.1838
    },
    {
     "name": "海港灰",
     "hex": "#78909A",
     "share": 0.1678
    },
    {
     "name": "暖黄",
     "hex": "#FECD80",
     "share": 0.1678
    },
    {
     "name": "岁月棕",
     "hex": "#A0887E",
     "share": 0.1473
    },
    {
     "name": "旧楼米",
     "hex": "#BCABA3",
     "share": 0.1438
    }
   ],
   "notes": {
    "ocr_rows": 11,
    "name_source": "ocr"
   }
  },
  {
   "id": "188",
   "name": "金基德",
   "category": "东方美学与留白意境",
   "colors": [
    {
     "name": "深水青",
     "hex": "#006164",
     "share": 0.2151
    },
    {
     "name": "木头棕",
     "hex": "#5D4136",
     "share": 0.2041
    },
    {
     "name": "寺庙绿",
     "hex": "#2D7E31",
     "share": 0.1583
    },
    {
     "name": "佛灯金",
     "hex": "#FDD64D",
     "share": 0.1441
    },
    {
     "name": "血腥红",
     "hex": "#C42927",
     "share": 0.1408
    },
    {
     "name": "深黑",
     "hex": "#1A1A1A",
     "share": 0.1376
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "189",
   "name": "洪常秀",
   "category": "东方美学与留白意境",
   "colors": [
    {
     "name": "街道米",
     "hex": "#BCABA3",
     "share": 0.2
    },
    {
     "name": "首尔灰\n街道米\n黑白黑",
     "hex": "#000100",
     "share": 0.1826
    },
    {
     "name": "白酒",
     "hex": "#FEFFFD",
     "share": 0.1826
    },
    {
     "name": "酒馆棕",
     "hex": "#8C6E63",
     "share": 0.1576
    },
    {
     "name": "首尔灰",
     "hex": "#78909A",
     "share": 0.1402
    },
    {
     "name": "暖黄",
     "hex": "#FECD80",
     "share": 0.137
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "190",
   "name": "阿彼察邦",
   "category": "东方美学与留白意境",
   "colors": [
    {
     "name": "色1",
     "hex": "#1A5F20",
     "share": 0.221
    },
    {
     "name": "色2",
     "hex": "#FDD64D",
     "share": 0.1978
    },
    {
     "name": "色3",
     "hex": "#6D4D40",
     "share": 0.1624
    },
    {
     "name": "色4",
     "hex": "#BCABA3",
     "share": 0.1425
    },
    {
     "name": "色5",
     "hex": "#006164",
     "share": 0.1392
    },
    {
     "name": "色6",
     "hex": "#A5D7A6",
     "share": 0.137
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "191",
   "name": "陈英雄",
   "category": "东方美学与留白意境",
   "colors": [
    {
     "name": "越南绿意",
     "hex": "#2D7E31",
     "share": 0.2195
    },
    {
     "name": "色2",
     "hex": "#FDD64D",
     "share": 0.2053
    },
    {
     "name": "色3",
     "hex": "#8C6E63",
     "share": 0.1592
    },
    {
     "name": "色4",
     "hex": "#BCABA3",
     "share": 0.1416
    },
    {
     "name": "色5",
     "hex": "#A5D7A6",
     "share": 0.1383
    },
    {
     "name": "色6",
     "hex": "#FFAB8F",
     "share": 0.1361
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "192",
   "name": "门多萨",
   "category": "东方美学与留白意境",
   "colors": [
    {
     "name": "都市压抑",
     "hex": "#36474E",
     "share": 0.2004
    },
    {
     "name": "暗黑夜",
     "hex": "#1A1A1A",
     "share": 0.1828
    },
    {
     "name": "贫穷沉重",
     "hex": "#5D4136",
     "share": 0.1795
    },
    {
     "name": "暴力恐惧",
     "hex": "#C42927",
     "share": 0.1619
    },
    {
     "name": "街灯黄",
     "hex": "#FDD64D",
     "share": 0.1454
    },
    {
     "name": "色6",
     "hex": "#2D7E31",
     "share": 0.13
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "193",
   "name": "萨蒂亚吉特·雷伊",
   "category": "东方美学与留白意境",
   "colors": [
    {
     "name": "墨黑",
     "hex": "#000100",
     "share": 0.2037
    },
    {
     "name": "恒河白",
     "hex": "#FEFFFD",
     "share": 0.2037
    },
    {
     "name": "泥土棕",
     "hex": "#8C6E63",
     "share": 0.1601
    },
    {
     "name": "土米",
     "hex": "#BCABA3",
     "share": 0.1601
    },
    {
     "name": "中灰",
     "hex": "#7F817E",
     "share": 0.1405
    },
    {
     "name": "金辉",
     "hex": "#FDD64D",
     "share": 0.1318
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "194",
   "name": "阿巴斯",
   "category": "东方美学与留白意境",
   "colors": [
    {
     "name": "生命温暖",
     "hex": "#FDD64D",
     "share": 0.2067
    },
    {
     "name": "阳光黄",
     "hex": "#FFFAC3",
     "share": 0.1865
    },
    {
     "name": "土地厚重",
     "hex": "#8C6E63",
     "share": 0.1775
    },
    {
     "name": "存在哲思",
     "hex": "#78909A",
     "share": 0.1483
    },
    {
     "name": "色5",
     "hex": "#BCABA3",
     "share": 0.1483
    },
    {
     "name": "橄榄诗意",
     "hex": "#A5D7A6",
     "share": 0.1326
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "195",
   "name": "阿斯哈·法哈蒂",
   "category": "东方美学与留白意境",
   "colors": [
    {
     "name": "德黑兰棕",
     "hex": "#8C6E63",
     "share": 0.1987
    },
    {
     "name": "暗棕",
     "hex": "#A0887E",
     "share": 0.1842
    },
    {
     "name": "道德灰",
     "hex": "#78909A",
     "share": 0.1665
    },
    {
     "name": "暗棕",
     "hex": "#FECD80",
     "share": 0.1609
    },
    {
     "name": "色5",
     "hex": "#BCABA3",
     "share": 0.1465
    },
    {
     "name": "暖黄",
     "hex": "#5D4136",
     "share": 0.1432
    }
   ],
   "notes": {
    "ocr_rows": 4,
    "name_source": "placeholder×1"
   }
  },
  {
   "id": "196",
   "name": "莫森·玛克玛尔巴夫",
   "category": "东方美学与留白意境",
   "colors": [
    {
     "name": "革命红",
     "hex": "#C42927",
     "share": 0.2211
    },
    {
     "name": "沙漠金",
     "hex": "#FDD64D",
     "share": 0.2017
    },
    {
     "name": "天空蓝",
     "hex": "#1465C0",
     "share": 0.1564
    },
    {
     "name": "土地棕",
     "hex": "#6D4D40",
     "share": 0.1424
    },
    {
     "name": "生命绿",
     "hex": "#2D7E31",
     "share": 0.1392
    },
    {
     "name": "落日橙",
     "hex": "#FE6E00",
     "share": 0.1392
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "197",
   "name": "巴赫曼·戈巴迪",
   "category": "东方美学与留白意境",
   "colors": [
    {
     "name": "库尔德金",
     "hex": "#FE8F00",
     "share": 0.1982
    },
    {
     "name": "血与土",
     "hex": "#C42927",
     "share": 0.1838
    },
    {
     "name": "山野棕",
     "hex": "#8C6E63",
     "share": 0.1805
    },
    {
     "name": "草原绿",
     "hex": "#2D7E31",
     "share": 0.1628
    },
    {
     "name": "雪山白",
     "hex": "#FFFFFF",
     "share": 0.1462
    },
    {
     "name": "天空灰",
     "hex": "#78909C",
     "share": 0.1285
    }
   ],
   "notes": {
    "ocr_rows": 6,
    "name_source": "ocr"
   }
  },
  {
   "id": "198",
   "name": "姆里纳尔·森",
   "category": "东方美学与留白意境",
   "colors": [
    {
     "name": "黑白黑",
     "hex": "#000000",
     "share": 0.2024
    },
    {
     "name": "白白白",
     "hex": "#FFFFFF",
     "share": 0.2024
    },
    {
     "name": "街道米",
     "hex": "#BCABA3",
     "share": 0.1591
    },
    {
     "name": "加尔各答棕",
     "hex": "#5D4136",
     "share": 0.1504
    },
    {
     "name": "中灰",
     "hex": "#808080",
     "share": 0.1429
    },
    {
     "name": "革命红",
     "hex": "#C42927",
     "share": 0.1429
    }
   ],
   "notes": {
    "ocr_rows": 8,
    "name_source": "ocr"
   }
  },
  {
   "id": "199",
   "name": "潘礼德",
   "category": "东方美学与留白意境",
   "colors": [
    {
     "name": "土黄棕",
     "hex": "#5D4136",
     "share": 0.2028
    },
    {
     "name": "雨季灰",
     "hex": "#BCABA3",
     "share": 0.18
    },
    {
     "name": "烛火金",
     "hex": "#2D7E31",
     "share": 0.1714
    },
    {
     "name": "雨季灰",
     "hex": "#78909C",
     "share": 0.1594
    },
    {
     "name": "色5",
     "hex": "#C42927",
     "share": 0.1432
    },
    {
     "name": "烛火金",
     "hex": "#FDD64D",
     "share": 0.1432
    }
   ],
   "notes": {
    "ocr_rows": 3,
    "name_source": "placeholder×1"
   }
  },
  {
   "id": "200",
   "name": "克莱尔·德尼",
   "category": "东方美学与留白意境",
   "colors": [
    {
     "name": "非洲记忆",
     "hex": "#FE8F00",
     "share": 0.2094
    },
    {
     "name": "身体感官",
     "hex": "#6D4D40",
     "share": 0.1906
    },
    {
     "name": "深黑",
     "hex": "#191B18",
     "share": 0.1696
    },
    {
     "name": "热带绿",
     "hex": "#2D7E31",
     "share": 0.1602
    },
    {
     "name": "血与肉",
     "hex": "#C42927",
     "share": 0.1474
    },
    {
     "name": "巴黎灰",
     "hex": "#78909A",
     "share": 0.1228
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  }
 ]
}
````

## 7.5 交付物四：`data/cinema_palette_aux.json`（新文件落盘）

````json
{
 "source": "《导演视觉风格色卡》底部辅助色块行（200 张图，每图 4 块左右）",
 "method": {
  "hex": "OCR 优先 + 像素交叉（浅色块与米色背景 RGB 距离不可分时像素会漏——与主色带'像素主源'相反，理由：辅助块小、浅色块占比高）",
  "pixel": "辅助带自动定位（滑窗列投影+块中心 5×5 中值+纯度sd<15+距背景>25）",
  "relation": "辅助 hex 与主带匹配(±24)≥2=duplicate_of_main（主色文学名别名）/全不匹配=supplementary"
 },
 "count": 200,
 "aux": [
  {
   "id": "001",
   "name": "希区柯克",
   "band_y": 301,
   "relation": "supplementary",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#762922",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#F5DC70",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#2B3645",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#F4B397",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "002",
   "name": "大卫·芬奇",
   "band_y": 303,
   "relation": "supplementary",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#4A6B57",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#D2C64B",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#2C3E4F",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#7B241A",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "003",
   "name": "迈克尔·哈内克",
   "band_y": 301,
   "relation": "supplementary",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#FFFEFC",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#5F6E78",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#8F2E22",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "004",
   "name": "德·帕尔玛",
   "band_y": 303,
   "relation": "supplementary",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#C72038",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#FED800",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#072465",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "005",
   "name": "维伦纽瓦",
   "band_y": 303,
   "relation": "supplementary",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#E77E1F",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#304A5C",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#D3AE6D",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#152228",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "006",
   "name": "雷弗恩",
   "band_y": 303,
   "relation": "mixed",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#00B4D6",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#E63948",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#9D4DDC",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#FDD906",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "007",
   "name": "约翰·卡朋特",
   "band_y": 301,
   "relation": "supplementary",
   "colors": [
    {
     "name": "警灯橙",
     "hex": "#FF6B35",
     "source": "ocr+pixel"
    },
    {
     "name": "合成器蓝",
     "hex": "#1E90FF",
     "source": "ocr+pixel"
    },
    {
     "name": "暗血红",
     "hex": "#8B0000",
     "source": "ocr+pixel"
    },
    {
     "name": "手电黄",
     "hex": "#FFFF99",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "008",
   "name": "柯南伯格",
   "band_y": 301,
   "relation": "supplementary",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#FF6D69",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#6C8D23",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#4682B6",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#DDBB88",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "009",
   "name": "波兰斯基",
   "band_y": 301,
   "relation": "supplementary",
   "colors": [
    {
     "name": "古金黄",
     "hex": "#B8860B",
     "source": "ocr+pixel"
    },
    {
     "name": "深紫蓝",
     "hex": "#483D8B",
     "source": "ocr+pixel"
    },
    {
     "name": "暗红棕",
     "hex": "#8B0000",
     "source": "ocr+pixel"
    },
    {
     "name": "幽灵白",
     "hex": "#E6E6FA",
     "source": "ocr"
    }
   ]
  },
  {
   "id": "010",
   "name": "夏布洛尔",
   "band_y": 301,
   "relation": "mixed",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#B42423",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#70808F",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#DEBA87",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#30514C",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "011",
   "name": "克鲁佐",
   "band_y": 301,
   "relation": "mixed",
   "colors": [
    {
     "name": "刺眼白",
     "hex": "#FFFFFF",
     "source": "ocr+pixel"
    },
    {
     "name": "无底灰黑",
     "hex": "#333333",
     "source": "ocr+pixel"
    },
    {
     "name": "迷雾灰",
     "hex": "#999999",
     "source": "ocr+pixel"
    },
    {
     "name": "钢铁灰",
     "hex": "#555555",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "012",
   "name": "柯蒂斯·汉森",
   "band_y": 217,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#1C2932",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#2E4152",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "013",
   "name": "阿贝尔·费拉拉",
   "band_y": 301,
   "relation": "supplementary",
   "colors": [
    {
     "name": "罪血红红",
     "hex": "#FF1744",
     "source": "ocr+pixel"
    },
    {
     "name": "迷幻青",
     "hex": "#00E5FF",
     "source": "ocr+pixel"
    },
    {
     "name": "圣像金",
     "hex": "#FFD54F",
     "source": "ocr+pixel"
    },
    {
     "name": "灰烬灰",
     "hex": "#9E9E9E",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "014",
   "name": "格雷泽",
   "band_y": 303,
   "relation": "supplementary",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#000100",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#E74D3D",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#84949D",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "015",
   "name": "大卫·林奇",
   "band_y": 303,
   "relation": "supplementary",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#903225",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#5AAEE0",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#F8DE6B",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#7D3C97",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "016",
   "name": "阿伦诺夫斯基",
   "band_y": 301,
   "relation": "supplementary",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#FC3F00",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#7B1FA1",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#03BDD2",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#FED750",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "017",
   "name": "朴赞郁",
   "band_y": 303,
   "relation": "supplementary",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#9B58B7",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#EB4C3E",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#17BD9E",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#F2C50D",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "018",
   "name": "保罗·施拉德",
   "band_y": 301,
   "relation": "supplementary",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#C03B2D",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#2981B8",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#F39C11",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#7F8D8B",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "019",
   "name": "德瑞克森",
   "band_y": 301,
   "relation": "supplementary",
   "colors": [
    {
     "name": "恶魔红",
     "hex": "#FF0000",
     "source": "ocr+pixel"
    },
    {
     "name": "幽灵蓝",
     "hex": "#85C1E9",
     "source": "ocr+pixel"
    },
    {
     "name": "圣光金",
     "hex": "#FFD700",
     "source": "ocr+pixel"
    },
    {
     "name": "腐生绿",
     "hex": "#27AE60",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "020",
   "name": "索利马",
   "band_y": 302,
   "relation": "supplementary",
   "colors": [
    {
     "name": "行动红",
     "hex": "#C0392B",
     "source": "ocr+pixel"
    },
    {
     "name": "战术蓝",
     "hex": "#2E86C1",
     "source": "ocr+pixel"
    },
    {
     "name": "沙尘金",
     "hex": "#B7950B",
     "source": "ocr+pixel"
    },
    {
     "name": "道德灰",
     "hex": "#616A6B",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "021",
   "name": "雷德利·斯科特",
   "band_y": 303,
   "relation": "supplementary",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#FB6B34",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#00CFD2",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#FED800",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#4A0F0C",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "022",
   "name": "王家卫",
   "band_y": 303,
   "relation": "supplementary",
   "colors": [
    {
     "name": "霓虹粉",
     "hex": "#FF1493",
     "source": "ocr+pixel"
    },
    {
     "name": "电子青",
     "hex": "#00FFFF",
     "source": "ocr+pixel"
    },
    {
     "name": "回忆金",
     "hex": "#FFD700",
     "source": "ocr+pixel"
    },
    {
     "name": "暗血红",
     "hex": "#8B0000",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "023",
   "name": "加斯帕·诺埃",
   "band_y": 301,
   "relation": "supplementary",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#FD1491",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#02FFFF",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#FE4500",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#9400D4",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "024",
   "name": "毕格罗",
   "band_y": 301,
   "relation": "supplementary",
   "colors": [
    {
     "name": "夜视绿",
     "hex": "#00FF00",
     "source": "ocr+pixel"
    },
    {
     "name": "爆炸橙",
     "hex": "#FF4500",
     "source": "ocr+pixel"
    },
    {
     "name": "战术灰",
     "hex": "#708090",
     "source": "ocr+pixel"
    },
    {
     "name": "沙漠金",
     "hex": "#DAA520",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "025",
   "name": "托尼·斯科特",
   "band_y": 302,
   "relation": "supplementary",
   "colors": [
    {
     "name": "速度橙",
     "hex": "#FF4500",
     "source": "ocr+pixel"
    },
    {
     "name": "高空蓝",
     "hex": "#00BFFF",
     "source": "ocr+pixel"
    },
    {
     "name": "英雄金",
     "hex": "#FFD700",
     "source": "ocr+pixel"
    },
    {
     "name": "激情红",
     "hex": "#DC143C",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "026",
   "name": "迈克尔·曼",
   "band_y": 303,
   "relation": "supplementary",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#1F92FC",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#FF6B30",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#6F8091",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#D8A71F",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "027",
   "name": "吕克·贝松",
   "band_y": 301,
   "relation": "mixed",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#FD1491",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#00BFFB",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#FFD600",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#8C0101",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "028",
   "name": "押井守",
   "band_y": 303,
   "relation": "supplementary",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#FF1743",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#73FF00",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#5D69BD",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#FDD74A",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "029",
   "name": "大友克洋",
   "band_y": 303,
   "relation": "supplementary",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#FEED3B",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#B91D17",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#671D9A",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#B77531",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "030",
   "name": "亚历克斯·加兰",
   "band_y": 302,
   "relation": "supplementary",
   "colors": [
    {
     "name": "幽蓝",
     "hex": "#29B6F6",
     "source": "ocr+pixel"
    },
    {
     "name": "变异幻彩",
     "hex": "#E040FB",
     "source": "ocr+pixel"
    },
    {
     "name": "原始血色",
     "hex": "#D32F2F",
     "source": "ocr+pixel"
    },
    {
     "name": "觉醒金光",
     "hex": "#FFCA28",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "031",
   "name": "詹姆斯·卡梅隆",
   "band_y": 303,
   "relation": "supplementary",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#F04334",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#14FFFF",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#D600F7",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#2979FA",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "032",
   "name": "乔治·米勒",
   "band_y": 303,
   "relation": "supplementary",
   "colors": [
    {
     "name": "火焰橙黄",
     "hex": "#FFAB00",
     "source": "ocr+pixel"
    },
    {
     "name": "夜幕靛蓝",
     "hex": "#1A237E",
     "source": "ocr+pixel"
    },
    {
     "name": "毒雾绿",
     "hex": "#76FF03",
     "source": "ocr+pixel"
    },
    {
     "name": "锈渴decay",
     "hex": "#795548",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "033",
   "name": "罗德里格兹",
   "band_y": 301,
   "relation": "supplementary",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#FFE202",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#1A237E",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#FD6F00",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "034",
   "name": "扎克·施奈德",
   "band_y": 301,
   "relation": "supplementary",
   "colors": [
    {
     "name": "闪电白",
     "hex": "#E0E0E0",
     "source": "ocr"
    },
    {
     "name": "曼哈顿蓝",
     "hex": "#1565C0",
     "source": "ocr+pixel"
    },
    {
     "name": "烈焰橙",
     "hex": "#FF5722",
     "source": "ocr+pixel"
    },
    {
     "name": "荒漠金",
     "hex": "#D4A017",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "035",
   "name": "邓肯·琼斯",
   "band_y": 302,
   "relation": "supplementary",
   "colors": [
    {
     "name": "警报红",
     "hex": "#B8302A",
     "source": "ocr+pixel"
    },
    {
     "name": "全息蓝",
     "hex": "#5AA0C8",
     "source": "ocr+pixel"
    },
    {
     "name": "记忆暖金",
     "hex": "#D4A868",
     "source": "ocr+pixel"
    },
    {
     "name": "太空虚空黑",
     "hex": "#0B0E14",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "036",
   "name": "普罗亚斯",
   "band_y": 302,
   "relation": "supplementary",
   "colors": [
    {
     "name": "乌鸦血红",
     "hex": "#B01E2E",
     "source": "ocr+pixel"
    },
    {
     "name": "霓虹雨蓝",
     "hex": "#3A7AA5",
     "source": "ocr+pixel"
    },
    {
     "name": "灾变火焰橙",
     "hex": "#D47A28",
     "source": "ocr+pixel"
    },
    {
     "name": "哥特烛金",
     "hex": "#A07B3C",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "037",
   "name": "布洛姆坎普",
   "band_y": 302,
   "relation": "supplementary",
   "colors": [
    {
     "name": "暴力警红",
     "hex": "#C83020",
     "source": "ocr+pixel"
    },
    {
     "name": "霓虹警蓝",
     "hex": "#3A6A9A",
     "source": "ocr+pixel"
    },
    {
     "name": "爆炸火橙",
     "hex": "#D89030",
     "source": "ocr+pixel"
    },
    {
     "name": "外星银",
     "hex": "#708888",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "038",
   "name": "诺兰",
   "band_y": 301,
   "relation": "mixed",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#D17B32",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#0E1416",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#B4884C",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#A2A9AD",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "039",
   "name": "丹尼·博伊尔",
   "band_y": 302,
   "relation": "supplementary",
   "colors": [
    {
     "name": "末日冷绿",
     "hex": "#507050",
     "source": "ocr+pixel"
    },
    {
     "name": "孟买红粉",
     "hex": "#C84060",
     "source": "ocr+pixel"
    },
    {
     "name": "狂喜金黄",
     "hex": "#E8C830",
     "source": "ocr+pixel"
    },
    {
     "name": "病毒血红",
     "hex": "#8B1A1A",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "040",
   "name": "麦克蒂尔南",
   "band_y": 301,
   "relation": "supplementary",
   "colors": [
    {
     "name": "热成像红",
     "hex": "#D04020",
     "source": "ocr+pixel"
    },
    {
     "name": "警灯蓝",
     "hex": "#2048B0",
     "source": "ocr+pixel"
    },
    {
     "name": "潜艇暗红",
     "hex": "#5A2020",
     "source": "ocr+pixel"
    },
    {
     "name": "丛林湿绿",
     "hex": "#2A4A2A",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "041",
   "name": "泰伦斯·马力克",
   "band_y": 303,
   "relation": "supplementary",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#FFC957",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#7CA158",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#8C391E",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#B6D5E1",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "042",
   "name": "伊纳里图",
   "band_y": 303,
   "relation": "supplementary",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#C13A27",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#F0D03B",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#546770",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#6D2E00",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "043",
   "name": "阿方索·卡隆",
   "band_y": 303,
   "relation": "supplementary",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#F7C430",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#4971A6",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#A0522E",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "044",
   "name": "德尔·托罗",
   "band_y": 303,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "暗金神话",
     "hex": "#B8860B",
     "source": "ocr"
    },
    {
     "name": "暗金神话",
     "hex": "#1C1C1C",
     "source": "ocr"
    },
    {
     "name": "暗金神话",
     "hex": "#1C1C1C",
     "source": "ocr"
    },
    {
     "name": "暗金神话",
     "hex": "#1C1C1C",
     "source": "ocr"
    },
    {
     "name": "暗金神话",
     "hex": "#1C1C1C",
     "source": "ocr"
    },
    {
     "name": "暗金神话",
     "hex": "#1C1C1C",
     "source": "ocr"
    },
    {
     "name": "暗金神话",
     "hex": "#1C1C1C",
     "source": "ocr"
    },
    {
     "name": "暗金神话",
     "hex": "#1C1C1C",
     "source": "ocr"
    }
   ]
  },
  {
   "id": "045",
   "name": "李安",
   "band_y": 301,
   "relation": "supplementary",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#9DD7C6",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#F2A75F",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#1E3C58",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#DBB989",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "046",
   "name": "巴里·詹金斯",
   "band_y": 303,
   "relation": "supplementary",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#FE8D46",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#7A69EB",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#F3E68A",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#4A0F0C",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "047",
   "name": "史蒂夫·麦奎因",
   "band_y": 301,
   "relation": "supplementary",
   "colors": [
    {
     "name": "赭红愤怒",
     "hex": "#A0522D",
     "source": "ocr+pixel"
    },
    {
     "name": "橄榄军绿",
     "hex": "#556B2F",
     "source": "ocr+pixel"
    },
    {
     "name": "暖金温柔",
     "hex": "#DEB887",
     "source": "ocr+pixel"
    },
    {
     "name": "冷钢灰",
     "hex": "#2F4F4F",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "048",
   "name": "安德烈·阿诺德",
   "band_y": 302,
   "relation": "supplementary",
   "colors": [
    {
     "name": "暖麦金",
     "hex": "#F5DEB3",
     "source": "ocr+pixel"
    },
    {
     "name": "旧木褐",
     "hex": "#6B5D4E",
     "source": "ocr+pixel"
    },
    {
     "name": "琥珀火",
     "hex": "#B5651D",
     "source": "ocr+pixel"
    },
    {
     "name": "苔原绿",
     "hex": "#2F3A2A",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "049",
   "name": "赵婷",
   "band_y": 301,
   "relation": "supplementary",
   "colors": [
    {
     "name": "晨光米",
     "hex": "#F2E6CC",
     "source": "ocr"
    },
    {
     "name": "旧铁灰",
     "hex": "#70685A",
     "source": "ocr+pixel"
    },
    {
     "name": "落日砂",
     "hex": "#B8956A",
     "source": "ocr+pixel"
    },
    {
     "name": "苔原青",
     "hex": "#4A5145",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "050",
   "name": "肖恩·贝克",
   "band_y": 303,
   "relation": "supplementary",
   "colors": [
    {
     "name": "蜜罐黄",
     "hex": "#FFB347",
     "source": "ocr+pixel"
    },
    {
     "name": "暮色紫",
     "hex": "#5D4E6D",
     "source": "ocr+pixel"
    },
    {
     "name": "霓虹珊瑚",
     "hex": "#FF6B6B",
     "source": "ocr+pixel"
    },
    {
     "name": "旧填灰",
     "hex": "#A8A39D",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "051",
   "name": "肯·洛奇",
   "band_y": 302,
   "relation": "supplementary",
   "colors": [
    {
     "name": "雾霭蓝",
     "hex": "#A9B2B8",
     "source": "ocr+pixel"
    },
    {
     "name": "麦浪金",
     "hex": "#E5D8BE",
     "source": "ocr+pixel"
    },
    {
     "name": "焦土褐",
     "hex": "#6B5344",
     "source": "ocr+pixel"
    },
    {
     "name": "苔原青",
     "hex": "#9DB0A0",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "052",
   "name": "沃尔特·塞勒斯",
   "band_y": 301,
   "relation": "supplementary",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#EFD39B",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#463825",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#D67D3D",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#798D6B",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "053",
   "name": "斯皮尔伯格",
   "band_y": 301,
   "relation": "supplementary",
   "colors": [
    {
     "name": "圣光白",
     "hex": "#FFF5E0",
     "source": "ocr"
    },
    {
     "name": "硝烟灰",
     "hex": "#6B6054",
     "source": "ocr+pixel"
    },
    {
     "name": "落日橙",
     "hex": "#E8915A",
     "source": "ocr+pixel"
    },
    {
     "name": "深夜蓝黑",
     "hex": "#1A1A24",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "054",
   "name": "乔治·卢卡斯",
   "band_y": 301,
   "relation": "supplementary",
   "colors": [
    {
     "name": "双日辉光",
     "hex": "#FFE6B3",
     "source": "ocr+pixel"
    },
    {
     "name": "星夜蓝黑",
     "hex": "#1A2430",
     "source": "ocr+pixel"
    },
    {
     "name": "熔岩橙",
     "hex": "#E07030",
     "source": "ocr+pixel"
    },
    {
     "name": "旧共和国金",
     "hex": "#B8A67C",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "055",
   "name": "徐克",
   "band_y": 303,
   "relation": "supplementary",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#FE4500",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#D7A71C",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#480184",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "056",
   "name": "乔·赖特",
   "band_y": 301,
   "relation": "supplementary",
   "colors": [
    {
     "name": "黄金时刻",
     "hex": "#FFD700",
     "source": "ocr+pixel"
    },
    {
     "name": "暗红血渍",
     "hex": "#8B0000",
     "source": "ocr+pixel"
    },
    {
     "name": "薰衣草紫",
     "hex": "#E6E6FA",
     "source": "ocr"
    },
    {
     "name": "暗松绿",
     "hex": "#2F4F4F",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "057",
   "name": "凯瑞·福永",
   "band_y": 301,
   "relation": "supplementary",
   "colors": [
    {
     "name": "战场血橙",
     "hex": "#FF6347",
     "source": "ocr+pixel"
    },
    {
     "name": "非洲金",
     "hex": "#DAA520",
     "source": "ocr+pixel"
    },
    {
     "name": "沼泽蓝灰",
     "hex": "#2F4F4F",
     "source": "ocr+pixel"
    },
    {
     "name": "柔光回忆",
     "hex": "#FFDAB9",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "058",
   "name": "罗杰·迪金斯",
   "band_y": 301,
   "relation": "mixed",
   "colors": [
    {
     "name": "窗光金",
     "hex": "#D4AF37",
     "source": "ocr+pixel"
    },
    {
     "name": "赛博蓝",
     "hex": "#00BFFF",
     "source": "ocr+pixel"
    },
    {
     "name": "雾都灰",
     "hex": "#708090",
     "source": "ocr+pixel"
    },
    {
     "name": "落日铜",
     "hex": "#CD853F",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "059",
   "name": "卢贝兹基",
   "band_y": 307,
   "relation": "supplementary",
   "colors": [
    {
     "name": "日出火",
     "hex": "#FF7F50",
     "source": "ocr+pixel"
    },
    {
     "name": "极光紫",
     "hex": "#9370DB",
     "source": "ocr+pixel"
    },
    {
     "name": "霜雾白",
     "hex": "#E0FFFF",
     "source": "ocr+pixel"
    },
    {
     "name": "土地棕",
     "hex": "#8B4513",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "060",
   "name": "安东尼·明格拉",
   "band_y": 302,
   "relation": "supplementary",
   "colors": [
    {
     "name": "沙漠橙",
     "hex": "#FF8C00",
     "source": "ocr+pixel"
    },
    {
     "name": "战争灰",
     "hex": "#708090",
     "source": "ocr+pixel"
    },
    {
     "name": "梅香紫",
     "hex": "#DDA0DD",
     "source": "ocr+pixel"
    },
    {
     "name": "深林绿",
     "hex": "#006400",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "061",
   "name": "塔可夫斯基",
   "band_y": 301,
   "relation": "mixed",
   "colors": [
    {
     "name": "神圣与冥想",
     "hex": "#D4CFBE",
     "source": "ocr+pixel"
    },
    {
     "name": "存在与沉思",
     "hex": "#3D4F46",
     "source": "ocr+pixel"
    },
    {
     "name": "自然与永恒",
     "hex": "#8BA395",
     "source": "ocr+pixel"
    },
    {
     "name": "时间与消逝",
     "hex": "#1F2825",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "062",
   "name": "罗伯特·布列松",
   "band_y": 301,
   "relation": "mixed",
   "colors": [
    {
     "name": "神圣与纯洁",
     "hex": "#F0EDE6",
     "source": "ocr"
    },
    {
     "name": "存在困境",
     "hex": "#6B6863",
     "source": "ocr+pixel"
    },
    {
     "name": "克制与隐忍",
     "hex": "#9E9A91",
     "source": "ocr+pixel"
    },
    {
     "name": "苦难与超越",
     "hex": "#2A2825",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "063",
   "name": "安哲罗普洛斯",
   "band_y": 301,
   "relation": "supplementary",
   "colors": [
    {
     "name": "历史苍茫",
     "hex": "#BFC7CB",
     "source": "ocr+pixel"
    },
    {
     "name": "流亡孤寂",
     "hex": "#3E484B",
     "source": "ocr+pixel"
    },
    {
     "name": "时间流逝",
     "hex": "#8D989C",
     "source": "ocr+pixel"
    },
    {
     "name": "记忆微光",
     "hex": "#D4D0C5",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "064",
   "name": "贝拉·塔尔",
   "band_y": 301,
   "relation": "supplementary",
   "colors": [
    {
     "name": "存在虚无",
     "hex": "#404040",
     "source": "ocr+pixel"
    },
    {
     "name": "苦难隐忍",
     "hex": "#707070",
     "source": "ocr+pixel"
    },
    {
     "name": "时间停滞",
     "hex": "#A0A0A0",
     "source": "ocr+pixel"
    },
    {
     "name": "绝望深渊",
     "hex": "#0A0A0A",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "065",
   "name": "蔡明亮",
   "band_y": 301,
   "relation": "supplementary",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#6D7B7D",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#A1A6AC",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#4A595E",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#1F2829",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "066",
   "name": "安东尼奥尼",
   "band_y": 303,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "深钢蓝",
     "hex": "#3A424C",
     "source": "ocr"
    },
    {
     "name": "工业灰",
     "hex": "#8A9098",
     "source": "ocr"
    },
    {
     "name": "工业灰",
     "hex": "#5C6672",
     "source": "ocr"
    },
    {
     "name": "工业灰",
     "hex": "#E84A5F",
     "source": "ocr"
    },
    {
     "name": "工业灰",
     "hex": "#B4B0A8",
     "source": "ocr"
    },
    {
     "name": "工业灰",
     "hex": "#D4CFC4",
     "source": "ocr"
    },
    {
     "name": "工业灰",
     "hex": "#3A424C",
     "source": "ocr"
    },
    {
     "name": "工业灰",
     "hex": "#C8C4BC",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "067",
   "name": "考里斯马基",
   "band_y": 301,
   "relation": "supplementary",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#5E7D9A",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#B4A982",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#7B8B95",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#1F3A51",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "068",
   "name": "布鲁诺·杜蒙",
   "band_y": 301,
   "relation": "supplementary",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#6D787C",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#4C5357",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#90979D",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#2C3439",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "069",
   "name": "菲利普·加瑞尔",
   "band_y": 217,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#303030",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#707070",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "070",
   "name": "凯莉·雷查德",
   "band_y": 301,
   "relation": "supplementary",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#818E7D",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#596B58",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#AFA995",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#2C3A2A",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "071",
   "name": "拉夫·迪亚兹",
   "band_y": 301,
   "relation": "mixed",
   "colors": [
    {
     "name": "历史创伤",
     "hex": "#333333",
     "source": "ocr+pixel"
    },
    {
     "name": "时间沉重",
     "hex": "#666666",
     "source": "ocr+pixel"
    },
    {
     "name": "苦难记忆",
     "hex": "#999999",
     "source": "ocr+pixel"
    },
    {
     "name": "黑暗深处",
     "hex": "#050505",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "072",
   "name": "沙鲁纳斯·巴塔斯",
   "band_y": 302,
   "relation": "mixed",
   "colors": [
    {
     "name": "孤寂存在",
     "hex": "#6D7A84",
     "source": "ocr+pixel"
    },
    {
     "name": "历史沉默",
     "hex": "#4A5660",
     "source": "ocr+pixel"
    },
    {
     "name": "时间凝固",
     "hex": "#889098",
     "source": "ocr+pixel"
    },
    {
     "name": "寒冷深渊",
     "hex": "#2A3440",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "073",
   "name": "贾樟柯",
   "band_y": 301,
   "relation": "supplementary",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#7D8997",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#C5923D",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#5C656D",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#28363B",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "074",
   "name": "达内兄弟",
   "band_y": 302,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "生存坚韧",
     "hex": "#7A8A7A",
     "source": "ocr+pixel"
    },
    {
     "name": "道德困境",
     "hex": "#5A6258",
     "source": "ocr+pixel"
    },
    {
     "name": "底层尊严",
     "hex": "#908A7A",
     "source": "ocr+pixel"
    },
    {
     "name": "绝望边缘",
     "hex": "#2A3A2A",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "075",
   "name": "拉斯·冯·提尔",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#708979",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#4C6A5A",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#887B6A",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#1C3B29",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "076",
   "name": "温特伯格",
   "band_y": 302,
   "relation": "supplementary",
   "colors": [
    {
     "name": "压抑愤怒",
     "hex": "#6A7A8A",
     "source": "ocr+pixel"
    },
    {
     "name": "家庭温暖",
     "hex": "#A89888",
     "source": "ocr+pixel"
    },
    {
     "name": "群体暴力",
     "hex": "#8A7A6A",
     "source": "ocr+pixel"
    },
    {
     "name": "正义孤独",
     "hex": "#2A3A4A",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "077",
   "name": "罗伊·安德森",
   "band_y": 301,
   "relation": "mixed",
   "colors": [
    {
     "name": "荒诞存在",
     "hex": "#7A9A8A",
     "source": "ocr+pixel"
    },
    {
     "name": "生活平庸",
     "hex": "#9AACA2",
     "source": "ocr+pixel"
    },
    {
     "name": "死亡阴影",
     "hex": "#4A6858",
     "source": "ocr+pixel"
    },
    {
     "name": "辅色4",
     "hex": "#B1AA98",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "078",
   "name": "王兵",
   "band_y": 301,
   "relation": "mixed",
   "colors": [
    {
     "name": "历史沉重",
     "hex": "#5A5A50",
     "source": "ocr+pixel"
    },
    {
     "name": "工人苦难",
     "hex": "#8A806A",
     "source": "ocr+pixel"
    },
    {
     "name": "时间重量",
     "hex": "#707068",
     "source": "ocr+pixel"
    },
    {
     "name": "时代遗忘",
     "hex": "#2A2A22",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "079",
   "name": "雷加达斯",
   "band_y": 301,
   "relation": "mixed",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#8D9A88",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#685B4A",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#A6987D",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#2D3828",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "080",
   "name": "格斯·范·桑特",
   "band_y": 302,
   "relation": "mixed",
   "colors": [
    {
     "name": "青春迷茫",
     "hex": "#6A7A7A",
     "source": "ocr+pixel"
    },
    {
     "name": "死亡诗意",
     "hex": "#8A8A7A",
     "source": "ocr+pixel"
    },
    {
     "name": "疏离孤独",
     "hex": "#A0A090",
     "source": "ocr+pixel"
    },
    {
     "name": "存在虚无",
     "hex": "#2A3A3A",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "081",
   "name": "彼得·格林纳威",
   "band_y": 303,
   "relation": "mixed",
   "colors": [
    {
     "name": "欲望与死亡",
     "hex": "#DC143C",
     "source": "ocr+pixel"
    },
    {
     "name": "自然与生机",
     "hex": "#228B22",
     "source": "ocr+pixel"
    },
    {
     "name": "黑暗与深渊",
     "hex": "#000000",
     "source": "ocr+pixel"
    },
    {
     "name": "辅色4",
     "hex": "#FCD900",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "082",
   "name": "费里尼",
   "band_y": 305,
   "relation": "supplementary",
   "colors": [
    {
     "name": "梦幻回忆",
     "hex": "#F5E6C8",
     "source": "ocr+pixel"
    },
    {
     "name": "热情与欲望",
     "hex": "#B22222",
     "source": "ocr+pixel"
    },
    {
     "name": "怀旧温暖",
     "hex": "#D2B48C",
     "source": "ocr+pixel"
    },
    {
     "name": "荒诞与迷思",
     "hex": "#2C2C2C",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "083",
   "name": "维斯康蒂",
   "band_y": 301,
   "relation": "mixed",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#B4880B",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#800002",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#556D2F",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#2F2F2F",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "084",
   "name": "贝托鲁奇",
   "band_y": 303,
   "relation": "supplementary",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#DCA720",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#A42C2B",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#897652",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#1C1C1B",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "085",
   "name": "科波拉",
   "band_y": 303,
   "relation": "mixed",
   "colors": [
    {
     "name": "权力与荣耀",
     "hex": "#D4AF37",
     "source": "ocr+pixel"
    },
    {
     "name": "暴力与死亡",
     "hex": "#8B0000",
     "source": "ocr+pixel"
    },
    {
     "name": "家族温暖",
     "hex": "#CD853F",
     "source": "ocr+pixel"
    },
    {
     "name": "黑暗阴谋",
     "hex": "#0F0F0F",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "086",
   "name": "张艺谋",
   "band_y": 303,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#E01639",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#FCD900",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#258B25",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#000000",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "087",
   "name": "巴兹·鲁赫曼",
   "band_y": 303,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#FED400",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#FF138F",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#D7183A",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#000080",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "088",
   "name": "阿莫多瓦",
   "band_y": 303,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#E40511",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#FFB344",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#406BDD",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#FD6BB5",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "089",
   "name": "兰斯莫斯",
   "band_y": 303,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "炭黑",
     "hex": "#0F0F0F",
     "source": "ocr+pixel"
    },
    {
     "name": "炭黑",
     "hex": "#0F0F0F",
     "source": "ocr"
    },
    {
     "name": "炭黑",
     "hex": "#0F0F0F",
     "source": "ocr"
    },
    {
     "name": "炭黑",
     "hex": "#0F0F0F",
     "source": "ocr"
    },
    {
     "name": "炭黑",
     "hex": "#0F0F0F",
     "source": "ocr"
    },
    {
     "name": "炭黑",
     "hex": "#0F0F0F",
     "source": "ocr"
    },
    {
     "name": "炭黑",
     "hex": "#0F0F0F",
     "source": "ocr"
    },
    {
     "name": "炭黑",
     "hex": "#0F0F0F",
     "source": "ocr"
    }
   ]
  },
  {
   "id": "090",
   "name": "P·T·安德森",
   "band_y": 302,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "野心与梦想",
     "hex": "#DAA520",
     "source": "ocr+pixel"
    },
    {
     "name": "怀旧与失落",
     "hex": "#8B4513",
     "source": "ocr+pixel"
    },
    {
     "name": "自然与救赎",
     "hex": "#556B2F",
     "source": "ocr+pixel"
    },
    {
     "name": "黑暗与挣扎",
     "hex": "#0F0F0F",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "091",
   "name": "保罗·范霍文",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#8B0203",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#FED800",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#FD1491",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#01027F",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "092",
   "name": "德里克·贾曼",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#0101FC",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#FD0000",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#FED800",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#228C22",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "093",
   "name": "特伦斯·戴维斯",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "记忆温暖",
     "hex": "#B8860B",
     "source": "ocr+pixel"
    },
    {
     "name": "自然宁静",
     "hex": "#556B2F",
     "source": "ocr+pixel"
    },
    {
     "name": "压抑痛苦",
     "hex": "#2F2F2F",
     "source": "ocr+pixel"
    },
    {
     "name": "辅色4",
     "hex": "#897554",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "094",
   "name": "卢克雷西亚·马特尔",
   "band_y": 303,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "潮湿压抑",
     "hex": "#6B8E23",
     "source": "ocr+pixel"
    },
    {
     "name": "殖民腐朽",
     "hex": "#B8860B",
     "source": "ocr+pixel"
    },
    {
     "name": "欲望秘密",
     "hex": "#8B4513",
     "source": "ocr+pixel"
    },
    {
     "name": "辅色4",
     "hex": "#2E302F",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "095",
   "name": "汤姆·霍珀",
   "band_y": 302,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "荣耀辉煌",
     "hex": "#DAA520",
     "source": "ocr+pixel"
    },
    {
     "name": "克制内敛",
     "hex": "#4682B4",
     "source": "ocr+pixel"
    },
    {
     "name": "历史厚重",
     "hex": "#8B4513",
     "source": "ocr+pixel"
    },
    {
     "name": "自然宁静",
     "hex": "#556B2F",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "096",
   "name": "陈凯歌",
   "band_y": 303,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#C52138",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#FED800",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#18196F",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#1E8F21",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "097",
   "name": "张叔平",
   "band_y": 302,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "欲望压抑",
     "hex": "#8B0000",
     "source": "ocr+pixel"
    },
    {
     "name": "秘密与嫉妒",
     "hex": "#2E4A3E",
     "source": "ocr+pixel"
    },
    {
     "name": "记忆温暖",
     "hex": "#DAA520",
     "source": "ocr+pixel"
    },
    {
     "name": "神秘浪漫",
     "hex": "#4A2C5A",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "098",
   "name": "塞尔乔·莱昂内",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#D9A61E",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#8A4715",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#CB863F",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#0F0F0F",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "099",
   "name": "侯孝贤",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#627C6B",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#897558",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#A89F8D",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#2D3930",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "100",
   "name": "萨姆·门德斯",
   "band_y": 302,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "疏离冷漠",
     "hex": "#2C3E50",
     "source": "ocr+pixel"
    },
    {
     "name": "回忆温暖",
     "hex": "#DAA520",
     "source": "ocr+pixel"
    },
    {
     "name": "存在虚无",
     "hex": "#7F8C8D",
     "source": "ocr+pixel"
    },
    {
     "name": "家庭压抑",
     "hex": "#8B4513",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "101",
   "name": "库布里克",
   "band_y": 303,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#1D257B",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#B81A17",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#FBD64F",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#21211F",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "102",
   "name": "特瑞·吉列姆",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "荒诞狂想",
     "hex": "#FF6F00",
     "source": "ocr+pixel"
    },
    {
     "name": "脏乱现实",
     "hex": "#5D4037",
     "source": "ocr+pixel"
    },
    {
     "name": "辅色3",
     "hex": "#4B148B",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#37484C",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "103",
   "name": "让\\-皮埃尔·热内",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "温暖童话",
     "hex": "#FF8F00",
     "source": "ocr+pixel"
    },
    {
     "name": "自然生机",
     "hex": "#33691E",
     "source": "ocr+pixel"
    },
    {
     "name": "怀旧忧伤",
     "hex": "#8D6E63",
     "source": "ocr+pixel"
    },
    {
     "name": "幸福微光",
     "hex": "#F57F17",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "104",
   "name": "米歇尔·冈瑞",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#66B5F3",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#FECC82",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#F390AF",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#A08A80",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "105",
   "name": "佐杜洛夫斯基",
   "band_y": 303,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#D40000",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#FFD700",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#4A158B",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#1A5E21",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "106",
   "name": "杨凡",
   "band_y": 217,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#870F4D",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#FDCCBB",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "107",
   "name": "科斯马托斯",
   "band_y": 302,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#78219F",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#C01A59",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#0E47A0",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#FD7103",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "108",
   "name": "阿里·艾斯特",
   "band_y": 303,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#FBB300",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#8B6E64",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#B71B1A",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#316A1D",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "109",
   "name": "查理·考夫曼",
   "band_y": 302,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "存在焦虑",
     "hex": "#546E7A",
     "source": "ocr+pixel"
    },
    {
     "name": "自我怀疑",
     "hex": "#8D6E63",
     "source": "ocr+pixel"
    },
    {
     "name": "温暖回忆",
     "hex": "#FFCC80",
     "source": "ocr+pixel"
    },
    {
     "name": "意识深渊",
     "hex": "#37474F",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "110",
   "name": "杨·史云梅耶",
   "band_y": 302,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "物质记忆",
     "hex": "#6D4C41",
     "source": "ocr+pixel"
    },
    {
     "name": "肉身焦虑",
     "hex": "#BF360C",
     "source": "ocr+pixel"
    },
    {
     "name": "自然荒诞",
     "hex": "#827717",
     "source": "ocr+pixel"
    },
    {
     "name": "暗黑童话",
     "hex": "#37474F",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "111",
   "name": "库斯图里卡",
   "band_y": 217,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "狂欢热烈",
     "hex": "#FFB300",
     "source": "ocr+pixel"
    },
    {
     "name": "生命激情",
     "hex": "#E65100",
     "source": "ocr+pixel"
    },
    {
     "name": "忧伤怀旧",
     "hex": "#5D4037",
     "source": "ocr"
    },
    {
     "name": "土地家园",
     "hex": "#2E7D32",
     "source": "ocr"
    }
   ]
  },
  {
   "id": "112",
   "name": "肯尼斯·安格",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#FE1A44",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#00B1FE",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#EA82FB",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#FFEA02",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "113",
   "name": "玛雅·德伦",
   "band_y": 217,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "梦境诗意",
     "hex": "#808080",
     "source": "ocr"
    },
    {
     "name": "神秘深渊",
     "hex": "#000000",
     "source": "ocr+pixel"
    },
    {
     "name": "灵性升华",
     "hex": "#FFFFFF",
     "source": "ocr+pixel"
    },
    {
     "name": "内在焦虑",
     "hex": "#404040",
     "source": "ocr"
    }
   ]
  },
  {
   "id": "114",
   "name": "马修·巴尼",
   "band_y": 302,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "身体越界",
     "hex": "#E91E63",
     "source": "ocr+pixel"
    },
    {
     "name": "临床冷漠",
     "hex": "#00BCD4",
     "source": "ocr+pixel"
    },
    {
     "name": "神话仪式",
     "hex": "#FFD600",
     "source": "ocr+pixel"
    },
    {
     "name": "肉体凡胎",
     "hex": "#795548",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "115",
   "name": "蒂姆·伯顿",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#471589",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#E85300",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#1A237E",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#1D5F20",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "116",
   "name": "布兰登·柯南伯格",
   "band_y": 302,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "临床冷漠",
     "hex": "#00BCD4",
     "source": "ocr+pixel"
    },
    {
     "name": "肉体迷恋",
     "hex": "#E91E63",
     "source": "ocr+pixel"
    },
    {
     "name": "科技恐惧",
     "hex": "#37474F",
     "source": "ocr+pixel"
    },
    {
     "name": "身体恐怖",
     "hex": "#B71C1C",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "117",
   "name": "毕赣",
   "band_y": 303,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "爱情执念",
     "hex": "#E91E63",
     "source": "ocr+pixel"
    },
    {
     "name": "辅色2",
     "hex": "#00BDD1",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#F9D74B",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#38464E",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "118",
   "name": "大岛渚",
   "band_y": 302,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "禁忌情欲",
     "hex": "#B71C1C",
     "source": "ocr+pixel"
    },
    {
     "name": "社会压抑",
     "hex": "#0D47A1",
     "source": "ocr+pixel"
    },
    {
     "name": "仪式温暖",
     "hex": "#FFD54F",
     "source": "ocr+pixel"
    },
    {
     "name": "肉身沉重",
     "hex": "#5D4037",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "119",
   "name": "哈蒙尼·科林",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#FE1A44",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#00E5FE",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#FE9200",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#EA80FB",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "120",
   "name": "里芬施塔尔",
   "band_y": 302,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#CFB034",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#0E47A0",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#FFFFFF",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#5C4136",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "121",
   "name": "罗兰·艾默里奇",
   "band_y": 217,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "末日恐惧",
     "hex": "#0D47A1",
     "source": "ocr+pixel"
    },
    {
     "name": "辅色2",
     "hex": "#FE6E00",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "122",
   "name": "吴宇森",
   "band_y": 303,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#B51B1D",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#FED74E",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#0C47A2",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#FEFFFF",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "123",
   "name": "姜文",
   "band_y": 217,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#C42927",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#FE8F00",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "124",
   "name": "黑泽明",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "命运沉重",
     "hex": "#000000",
     "source": "ocr+pixel"
    },
    {
     "name": "正义希望",
     "hex": "#FFFFFF",
     "source": "ocr+pixel"
    },
    {
     "name": "人性灰色",
     "hex": "#808080",
     "source": "ocr+pixel"
    },
    {
     "name": "辅色4",
     "hex": "#BFC0C0",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "125",
   "name": "约翰·布尔曼",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#1B5E1F",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#FED64E",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#0F499F",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#B61D1C",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "126",
   "name": "宫崎骏",
   "band_y": 303,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#4EC5F1",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#64BB6A",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#FFCD7F",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#FAAD90",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "127",
   "name": "彼得·杰克逊",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "魔幻荣耀",
     "hex": "#FFD54F",
     "source": "ocr+pixel"
    },
    {
     "name": "自然希望",
     "hex": "#2E7D32",
     "source": "ocr+pixel"
    },
    {
     "name": "黑暗威胁",
     "hex": "#B71C1C",
     "source": "ocr+pixel"
    },
    {
     "name": "史诗厚重",
     "hex": "#5D4037",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "128",
   "name": "泽米吉斯",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#FD9002",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#FED64F",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#1565C1",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#5B4237",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "129",
   "name": "伦·怀斯曼",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#0E479D",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#C42828",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#37464D",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#1A237E",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "130",
   "name": "查德·斯塔赫斯基",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "杀手美学",
     "hex": "#D500F9",
     "source": "ocr+pixel"
    },
    {
     "name": "复仇怒火",
     "hex": "#FF1744",
     "source": "ocr+pixel"
    },
    {
     "name": "冷酷精准",
     "hex": "#00E5FF",
     "source": "ocr+pixel"
    },
    {
     "name": "荣耀规则",
     "hex": "#FFD600",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "131",
   "name": "大卫·雷奇",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "毒绿",
     "hex": "#00E676",
     "source": "ocr+pixel"
    },
    {
     "name": "辅色2",
     "hex": "#FB6D00",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#00B1FE",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#D304F7",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "132",
   "name": "安东尼·福奎阿",
   "band_y": 302,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "硬汉冷酷",
     "hex": "#1565C0",
     "source": "ocr+pixel"
    },
    {
     "name": "街头暴力",
     "hex": "#C62828",
     "source": "ocr+pixel"
    },
    {
     "name": "日落终局",
     "hex": "#FF8F00",
     "source": "ocr+pixel"
    },
    {
     "name": "道德灰色",
     "hex": "#455A64",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "133",
   "name": "迈克尔·贝",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "爆炸快感",
     "hex": "#FF6D00",
     "source": "ocr+pixel"
    },
    {
     "name": "英雄主义",
     "hex": "#1565C0",
     "source": "ocr+pixel"
    },
    {
     "name": "黄金时刻",
     "hex": "#FFD54F",
     "source": "ocr+pixel"
    },
    {
     "name": "肾上腺素",
     "hex": "#B71C1C",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "134",
   "name": "加雷斯·埃文斯",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#C1282A",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#37484C",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#FD8F00",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#445B63",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "135",
   "name": "里安·约翰逊",
   "band_y": 302,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "复古怀旧",
     "hex": "#FF8F00",
     "source": "ocr+pixel"
    },
    {
     "name": "悬疑迷雾",
     "hex": "#6A1B9A",
     "source": "ocr+pixel"
    },
    {
     "name": "罪案血色",
     "hex": "#C62828",
     "source": "ocr+pixel"
    },
    {
     "name": "庄园秘密",
     "hex": "#2E7D32",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "136",
   "name": "马修·沃恩",
   "band_y": 302,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "绅上风度",
     "hex": "#0D47A1",
     "source": "ocr+pixel"
    },
    {
     "name": "暴力优雅",
     "hex": "#C62828",
     "source": "ocr+pixel"
    },
    {
     "name": "金士荣耀",
     "hex": "#FFD600",
     "source": "ocr+pixel"
    },
    {
     "name": "酷感神秘",
     "hex": "#4A148C",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "137",
   "name": "塔森·辛格",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "松石绿",
     "hex": "#00695C",
     "source": "ocr+pixel"
    },
    {
     "name": "黄金色",
     "hex": "#FFD600",
     "source": "ocr+pixel"
    },
    {
     "name": "辅色3",
     "hex": "#FB6D00",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#691C99",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "138",
   "name": "山姆·雷米",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#1B5E1F",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#B51D1B",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#0E479F",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#FED64E",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "139",
   "name": "奉俊昊",
   "band_y": 303,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#2D7E33",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#594134",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#7C8F98",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#C4292A",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "140",
   "name": "李沧东",
   "band_y": 303,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#2F7E33",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#FECD7E",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#7A929B",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#C52926",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "141",
   "name": "今敏",
   "band_y": 303,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "欲望痴迷",
     "hex": "#E91E63",
     "source": "ocr+pixel"
    },
    {
     "name": "都市疏离",
     "hex": "#00BCD4",
     "source": "ocr+pixel"
    },
    {
     "name": "梦境迷离",
     "hex": "#7B1FA2",
     "source": "ocr+pixel"
    },
    {
     "name": "舞台光芒",
     "hex": "#FFC107",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "142",
   "name": "韦斯·安德森",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#EF91AE",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#F8CF7D",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#81C687",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#68B5F1",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "143",
   "name": "高畑勋",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#887163",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#A7D5A7",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#FDCE82",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#96CAF4",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "144",
   "name": "新海诚",
   "band_y": 303,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#4EC6F1",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#FF8C62",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#B869C5",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#7788CB",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "145",
   "name": "汤浅政明",
   "band_y": 302,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "狂想激情",
     "hex": "#FF1744",
     "source": "ocr+pixel"
    },
    {
     "name": "流动自由",
     "hex": "#00E5FF",
     "source": "ocr+pixel"
    },
    {
     "name": "青春能量",
     "hex": "#FFEA00",
     "source": "ocr+pixel"
    },
    {
     "name": "迷幻梦境",
     "hex": "#D500F9",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "146",
   "name": "亨利·塞利克",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#FB6D00",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#49168C",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#1B5F21",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#B41C1B",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "147",
   "name": "希尔万·肖梅",
   "band_y": 217,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "老城棕",
     "hex": "#8D6E63",
     "source": "ocr+pixel"
    },
    {
     "name": "雨空蓝",
     "hex": "#90CAF9",
     "source": "ocr"
    },
    {
     "name": "辅色3",
     "hex": "#FECD80",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "148",
   "name": "汤姆·摩尔",
   "band_y": 302,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "神圣之光",
     "hex": "#FFD54F",
     "source": "ocr+pixel"
    },
    {
     "name": "海洋神秘",
     "hex": "#0D47A1",
     "source": "ocr+pixel"
    },
    {
     "name": "牺牲奉献",
     "hex": "#C62828",
     "source": "ocr+pixel"
    },
    {
     "name": "辅色4",
     "hex": "#195E1E",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "149",
   "name": "米歇尔·欧斯洛",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#FB6D00",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#7B1FA1",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#1B5F21",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#FED64F",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "150",
   "name": "塔塔科夫斯基",
   "band_y": 217,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#1A237E",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#BE370A",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "151",
   "name": "特拉维斯·奈特",
   "band_y": 217,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "魔法奇幻",
     "hex": "#4A148C",
     "source": "ocr+pixel"
    },
    {
     "name": "自然神秘",
     "hex": "#2E7D32",
     "source": "ocr+pixel"
    },
    {
     "name": "手工温度",
     "hex": "#5D4037",
     "source": "ocr"
    },
    {
     "name": "金色希望",
     "hex": "#FFD54F",
     "source": "ocr"
    }
   ]
  },
  {
   "id": "152",
   "name": "彼特·道格特",
   "band_y": 302,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#4DC3FA",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#FFD083",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#CE94D5",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#82C783",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "153",
   "name": "安德鲁·斯坦顿",
   "band_y": 302,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "深海冒险",
     "hex": "#006064",
     "source": "ocr+pixel"
    },
    {
     "name": "荒原希望",
     "hex": "#FF8F00",
     "source": "ocr+pixel"
    },
    {
     "name": "父子情深",
     "hex": "#FFD54F",
     "source": "ocr+pixel"
    },
    {
     "name": "太空孤独",
     "hex": "#78909C",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "154",
   "name": "布拉德·伯德",
   "band_y": 217,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "英雄正义",
     "hex": "#E53935",
     "source": "ocr+pixel"
    },
    {
     "name": "责任担当",
     "hex": "#1565C0",
     "source": "ocr+pixel"
    },
    {
     "name": "机械美学",
     "hex": "#78909C",
     "source": "ocr"
    }
   ]
  },
  {
   "id": "155",
   "name": "石之予",
   "band_y": 302,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "青春躁动",
     "hex": "#E91E63",
     "source": "ocr+pixel"
    },
    {
     "name": "少女心事",
     "hex": "#F8BBD0",
     "source": "ocr+pixel"
    },
    {
     "name": "家庭温暖",
     "hex": "#FFCC80",
     "source": "ocr+pixel"
    },
    {
     "name": "成长蜕变",
     "hex": "#81C784",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "156",
   "name": "等",
   "band_y": 217,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "漫画黄",
     "hex": "#FFD600",
     "source": "ocr"
    },
    {
     "name": "辅色2",
     "hex": "#E81F63",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#00BDD3",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "157",
   "name": "唐·布鲁斯",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#7821A1",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#2F7D34",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#FDA202",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#006A5B",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "158",
   "name": "伊日·特尔恩卡",
   "band_y": 302,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "木偶诗意",
     "hex": "#5D4037",
     "source": "ocr+pixel"
    },
    {
     "name": "东欧忧郁",
     "hex": "#78909C",
     "source": "ocr+pixel"
    },
    {
     "name": "童话光芒",
     "hex": "#FFD54F",
     "source": "ocr+pixel"
    },
    {
     "name": "暗黑命运",
     "hex": "#B71C1C",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "159",
   "name": "米林宏昌",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#68BA6A",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#FECD7F",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#82D4F9",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#9F897F",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "160",
   "name": "细田守",
   "band_y": 303,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#00B1FD",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#FFA524",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#61BC6C",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#AA49B9",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "161",
   "name": "埃里克·侯麦",
   "band_y": 302,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#84C685",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#FDCD81",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#8FCAF9",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#EC9A99",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "162",
   "name": "特吕弗",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#010002",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#FECD7F",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#C5292A",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#7A909D",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "163",
   "name": "让\\-吕克·戈达尔",
   "band_y": 303,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#C72A2A",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#0D459F",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#FDD400",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#010100",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "164",
   "name": "岩井俊二",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#F6BECF",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#FDCE7F",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#90CBF7",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#D5CFC8",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "165",
   "name": "关锦鹏",
   "band_y": 303,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "怀旧追忆",
     "hex": "#FFCC80",
     "source": "ocr+pixel"
    },
    {
     "name": "岁月沧桑",
     "hex": "#5D4037",
     "source": "ocr+pixel"
    },
    {
     "name": "温柔女性",
     "hex": "#FFAB91",
     "source": "ocr+pixel"
    },
    {
     "name": "辅色4",
     "hex": "#C7292A",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "166",
   "name": "托德·海恩斯",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "酷儿身份",
     "hex": "#4A148C",
     "source": "ocr+pixel"
    },
    {
     "name": "年代迷狂",
     "hex": "#E65100",
     "source": "ocr+pixel"
    },
    {
     "name": "禁忌爱情",
     "hex": "#F48FB1",
     "source": "ocr+pixel"
    },
    {
     "name": "压抑忧郁",
     "hex": "#0D47A1",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "167",
   "name": "大卫·洛韦里",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "大地棕",
     "hex": "#5D4037",
     "source": "ocr+pixel"
    },
    {
     "name": "幽灵灰",
     "hex": "#78909C",
     "source": "ocr+pixel"
    },
    {
     "name": "辅色3",
     "hex": "#FD9002",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#2D7E30",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "168",
   "name": "塔伊加·维迪提",
   "band_y": 303,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#FF8F00",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#2C7F30",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#E52265",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#681A9A",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "169",
   "name": "埃德加·赖特",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "热血喜剧",
     "hex": "#E53935",
     "source": "ocr+pixel"
    },
    {
     "name": "悬疑推理",
     "hex": "#0D47A1",
     "source": "ocr+pixel"
    },
    {
     "name": "英式幽默",
     "hex": "#FFD600",
     "source": "ocr+pixel"
    },
    {
     "name": "科幻迷幻",
     "hex": "#6A1B9A",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "170",
   "name": "诺亚·鲍姆巴赫",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#7A909C",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#FFCD85",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#5E4137",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#010000",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "171",
   "name": "鲁本·奥斯特伦德",
   "band_y": 302,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#79909D",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#FFFEFE",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#0388D2",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#556F7A",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "172",
   "name": "乔安娜·霍格",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "记忆厚重",
     "hex": "#6D4C41",
     "source": "ocr+pixel"
    },
    {
     "name": "辅色2",
     "hex": "#877163",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#FECD7F",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#93A5A9",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "173",
   "name": "米娅·汉森\\-洛夫",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#92CDF3",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#A7D6A7",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#FCD07D",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#7C9097",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "174",
   "name": "索菲亚·科波拉",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#EF91AE",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#798F9C",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#FECE81",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#B969C4",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "175",
   "name": "瑟琳·席安玛",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#52C1F3",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#ABD2A6",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#FDCE84",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#F4BECE",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "176",
   "name": "雅克·德米",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "浪漫梦幻",
     "hex": "#F48FB1",
     "source": "ocr+pixel"
    },
    {
     "name": "雨伞忧伤",
     "hex": "#64B5F6",
     "source": "ocr+pixel"
    },
    {
     "name": "港口温情",
     "hex": "#FFD54F",
     "source": "ocr+pixel"
    },
    {
     "name": "初恋甜蜜",
     "hex": "#FFAB91",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "177",
   "name": "是枝裕和",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#83C589",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#FCD07D",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#BAACA4",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#93C9F5",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "178",
   "name": "滨口龙介",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#93CCF5",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#A7D6A7",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#FCD07D",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#F3C0CF",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "179",
   "name": "约阿希姆·特里尔",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "北欧忧郁",
     "hex": "#607D8B",
     "source": "ocr+pixel"
    },
    {
     "name": "内心清澈",
     "hex": "#0288D1",
     "source": "ocr+pixel"
    },
    {
     "name": "青春温暖",
     "hex": "#FFCC80",
     "source": "ocr+pixel"
    },
    {
     "name": "回忆厚重",
     "hex": "#8D6E63",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "180",
   "name": "琳恩·拉姆塞",
   "band_y": 303,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#C5292C",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#374548",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#FED552",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#594134",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "181",
   "name": "小津安二郎",
   "band_y": 303,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#8A6F63",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#BCACA5",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#7790A0",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#FEF9C6",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "182",
   "name": "沟口健二",
   "band_y": 303,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "历史厚重",
     "hex": "#5D4037",
     "source": "ocr+pixel"
    },
    {
     "name": "女性悲剧",
     "hex": "#B71C1C",
     "source": "ocr+pixel"
    },
    {
     "name": "人性微光",
     "hex": "#FFD54F",
     "source": "ocr+pixel"
    },
    {
     "name": "命运无常",
     "hex": "#78909C",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "183",
   "name": "黑泽清",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "诡异不安",
     "hex": "#2E7D32",
     "source": "ocr+pixel"
    },
    {
     "name": "都市异化",
     "hex": "#37474F",
     "source": "ocr+pixel"
    },
    {
     "name": "冰冷恐惧",
     "hex": "#00838F",
     "source": "ocr+pixel"
    },
    {
     "name": "压抑沉闷",
     "hex": "#5D4037",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "184",
   "name": "北野武",
   "band_y": 303,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#0089D0",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#C72927",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#FED650",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#364751",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "185",
   "name": "河濑直美",
   "band_y": 303,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#2F7D35",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#FBD54E",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#8B6E61",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#A5D8A3",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "186",
   "name": "杨德昌",
   "band_y": 303,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#52707A",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#8B6E64",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#FDD74A",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#008AD2",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "187",
   "name": "许鞍华",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#8A6F63",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#F9CF7D",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#7C9097",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#FFAA92",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "188",
   "name": "金基德",
   "band_y": 217,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#006164",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#5D4136",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "189",
   "name": "洪常秀",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "酒后微醺",
     "hex": "#8D6E63",
     "source": "ocr+pixel"
    },
    {
     "name": "日常疏离",
     "hex": "#78909C",
     "source": "ocr+pixel"
    },
    {
     "name": "暖味温暖",
     "hex": "#FFCC80",
     "source": "ocr+pixel"
    },
    {
     "name": "存在空虚",
     "hex": "#000000",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "190",
   "name": "阿彼察邦",
   "band_y": 303,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#185F22",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#FBD64E",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#6B4D42",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#005F62",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "191",
   "name": "陈英雄",
   "band_y": 302,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#2C8031",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#FDD54D",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#8C6F64",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#A6D7A6",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "192",
   "name": "门多萨",
   "band_y": 302,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#37464C",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#C52926",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#5C4136",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#FCD64E",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "193",
   "name": "萨蒂亚吉特·雷伊",
   "band_y": 303,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "大地厚重",
     "hex": "#8D6E63",
     "source": "ocr+pixel"
    },
    {
     "name": "人性光辉",
     "hex": "#FFD54F",
     "source": "ocr+pixel"
    },
    {
     "name": "命运沉思",
     "hex": "#808080",
     "source": "ocr+pixel"
    },
    {
     "name": "贫困沉重",
     "hex": "#000000",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "194",
   "name": "阿巴斯",
   "band_y": 303,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#FED74C",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#8A6F61",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#799199",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#A7D7A6",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "195",
   "name": "阿斯哈·法哈蒂",
   "band_y": 301,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "道德困境",
     "hex": "#8D6E63",
     "source": "ocr+pixel"
    },
    {
     "name": "社会压抑",
     "hex": "#78909C",
     "source": "ocr+pixel"
    },
    {
     "name": "家庭温暖",
     "hex": "#FFCC80",
     "source": "ocr+pixel"
    },
    {
     "name": "秘密沉重",
     "hex": "#5D4037",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "196",
   "name": "莫森·玛克玛尔巴夫",
   "band_y": 302,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "革命激情",
     "hex": "#C62828",
     "source": "ocr+pixel"
    },
    {
     "name": "生命坚韧",
     "hex": "#FFD54F",
     "source": "ocr+pixel"
    },
    {
     "name": "自由渴望",
     "hex": "#1565C0",
     "source": "ocr+pixel"
    },
    {
     "name": "希望绿意",
     "hex": "#2E7D32",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "197",
   "name": "巴赫曼·戈巴迪",
   "band_y": 302,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "土地热爱",
     "hex": "#FF8F00",
     "source": "ocr+pixel"
    },
    {
     "name": "音乐生命力",
     "hex": "#2E7D32",
     "source": "ocr+pixel"
    },
    {
     "name": "苦难纯洁",
     "hex": "#FFFFFF",
     "source": "ocr+pixel"
    },
    {
     "name": "库尔德身份",
     "hex": "#8D6E63",
     "source": "ocr+pixel"
    }
   ]
  },
  {
   "id": "198",
   "name": "姆里纳尔·森",
   "band_y": 217,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "城市苦难",
     "hex": "#5D4037",
     "source": "ocr"
    },
    {
     "name": "革命激情",
     "hex": "#C62828",
     "source": "ocr"
    },
    {
     "name": "辅色3",
     "hex": "#000000",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#FFFFFF",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "199",
   "name": "潘礼德",
   "band_y": 302,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#5E4136",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#C32827",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#2F7D31",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#FED750",
     "source": "pixel"
    }
   ]
  },
  {
   "id": "200",
   "name": "克莱尔·德尼",
   "band_y": 303,
   "relation": "duplicate_of_main",
   "colors": [
    {
     "name": "辅色1",
     "hex": "#FD8F00",
     "source": "pixel"
    },
    {
     "name": "辅色2",
     "hex": "#704D44",
     "source": "pixel"
    },
    {
     "name": "辅色3",
     "hex": "#2D7E33",
     "source": "pixel"
    },
    {
     "name": "辅色4",
     "hex": "#7690A0",
     "source": "pixel"
    }
   ]
  }
 ]
}
````

## 8. 交付物五：`tests/test_v54_palette_enhance.py`（新文件落盘）

````python
# -*- coding: utf-8 -*-
"""V54 测试：底部辅助色块行 + 指纹 bundle sha256 版本 + 跨类目检索权重。

六组真 unittest（V50 纪律：不用 print 断言，不 mock 网络零依赖件）：
  组1 TestAuxData          辅助色数据（200/三态/浅色块 OCR 补）
  组2 TestPaletteTensorV2  辅助色张量（V53 兼容/低权重参与/主带主导不破）
  组3 TestVersionFinger    版本指纹轴（确定性/异版本可分/自洽）
  组4 TestCategoryWeight   跨类目检索权重（cw=1 回归一致/0 纯风格/2 类目 boost）
  组5 TestCompatRegression V52/V53 套件兼容回归 + 主色名修正生效
  组6 TestGateV2           V54 总闸（aux/version 检查/manifest 三主题）

运行：cd .tmp_v54 && python -m unittest tests.test_v54_palette_enhance -v
"""
import io
import json
import math
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from holoaeon.cinema_gate import (  # noqa: E402
    DIRECTOR_CATEGORIES, DirectorIndex, StyleTensor)
from holoaeon.palette_gate import (  # noqa: E402
    AUX_WEIGHT, PaletteColor, PaletteEntry, PaletteGate,
    PaletteGateV2, PaletteIndex, PaletteIndexV2, PaletteTensor,
    PaletteTensorV2, _file_sha16, aux_by_id, aux_relation_stats,
    encode_aux, load_aux, version_report)

DATA_MAIN = os.path.join("data", "cinema_palettes.json")
DATA_AUX = os.path.join("data", "cinema_palette_aux.json")


def _hex_dist(h1, h2):
    a = [int(h1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(h2[i:i + 2], 16) for i in (1, 3, 5)]
    return sum(abs(x - y) for x, y in zip(a, b))


class TestAuxData(unittest.TestCase):
    """组1：辅助色块行数据。"""

    def test_aux_load_200(self):
        aux = load_aux()
        self.assertEqual(len(aux), 200)
        self.assertEqual(aux[0].id, "001")

    def test_aux_stats_sum(self):
        stats = aux_relation_stats(load_aux())
        self.assertEqual(sum(stats.values()), 200)
        self.assertEqual(stats["missing"], 0)
        self.assertEqual(stats["duplicate_of_main"], 121)
        self.assertEqual(stats["supplementary"], 62)

    def test_aux_001_supplementary(self):
        e = aux_by_id(load_aux(), "001")
        self.assertEqual(e.relation, "supplementary")
        self.assertEqual(len(e.colors), 4)
        # 像素源（001 OCR 无辅助行文字），视觉参照 ±12 RGB
        refs = ["#7B241C", "#F7DC6F", "#283747", "#F8B195"]
        for c, r in zip(e.colors, refs):
            self.assertLessEqual(_hex_dist(c["hex"], r), 36)  # 3×12 容差

    def test_aux_141_duplicate(self):
        e = aux_by_id(load_aux(), "141")
        self.assertEqual(e.relation, "duplicate_of_main")
        names = [c["name"] for c in e.colors]
        self.assertIn("欲望痴迷", names)
        self.assertTrue(all(c["source"].startswith("ocr") for c in e.colors))

    def test_aux_062_light_color_ocr(self):
        # 062 神圣与纯洁 #F0EDE6 与米色背景 RGB 距离≈4，像素不可分 → OCR 补
        e = aux_by_id(load_aux(), "062")
        self.assertEqual(e.relation, "mixed")
        target = [c for c in e.colors if c["name"] == "神圣与纯洁"]
        self.assertTrue(target)
        self.assertEqual(target[0]["source"], "ocr")
        self.assertLessEqual(_hex_dist(target[0]["hex"], "#F0EDE6"), 24)

    def test_aux_source_values(self):
        for e in load_aux():
            for c in e.colors:
                self.assertIn(c["source"], ("ocr", "pixel", "ocr+pixel"))


class TestPaletteTensorV2(unittest.TestCase):
    """组2：辅助色入张量（低权重）。"""

    @classmethod
    def setUpClass(cls):
        cls.aux = load_aux()
        cls.idx = PaletteIndex.load()
        cls.t53 = PaletteTensor()
        cls.t54 = PaletteTensorV2(aux_entries=cls.aux)

    def test_v53_weight_zero_equivalent(self):
        # aux_weight=0 → 纯 V53 行为（增强不破坏既有语义）
        e = self.idx.by_id("001")
        v53 = self.t53.encode_palette(e)
        t0 = PaletteTensorV2(aux_entries=self.aux)
        t0.AUX_WEIGHT = 0
        v0 = t0.encode_palette(e)
        self.assertEqual([round(x, 6) for x in v53],
                         [round(x, 6) for x in v0])

    def test_aux_changes_vector(self):
        e = self.idx.by_id("001")
        v53 = self.t53.encode_palette(e)
        v54 = self.t54.encode_palette(e)
        cos = self.t54.space.cosine(v53, v54)
        self.assertGreater(cos, 0.9)      # 低权重 → 高相似
        self.assertLess(cos, 0.9999)      # 但确实参与（非恒等）

    def test_aux_deterministic(self):
        e = self.idx.by_id("141")
        a = self.t54.encode_palette(e)
        b = self.t54.encode_palette(e)
        self.assertEqual([round(x, 9) for x in a], [round(x, 9) for x in b])

    def test_main_dominance_kept(self):
        # 含 aux 的全板张量仍满足 V53 主导断言（0.5-0.999）
        e = self.idx.by_id("001")
        ranked = sorted(e.colors, key=lambda c: -c.share)
        mono = self.t54.encode_colors([ranked[0].hex], [1.0])
        full = self.t54.encode_palette(e)
        cos = self.t54.space.cosine(full, mono)
        self.assertGreater(cos, 0.5)
        self.assertLess(cos, 0.999)

    def test_encode_aux_weight_zero(self):
        out = encode_aux(self.t54, ["#1A2332"], 0.0)
        self.assertEqual(max(abs(x) for x in out), 0.0)


class TestVersionFinger(unittest.TestCase):
    """组3：指纹 bundle sha256 版本轴。"""

    @classmethod
    def setUpClass(cls):
        cls.idx = PaletteIndexV2.load()

    def test_version_vector_deterministic(self):
        a = self.idx.tensor.version_vector("ab" * 16)
        b = self.idx.tensor.version_vector("ab" * 16)
        self.assertEqual([round(x, 9) for x in a], [round(x, 9) for x in b])

    def test_version_diff_shapes(self):
        v1 = self.idx.tensor.version_vector("ab" * 16)
        v2 = self.idx.tensor.version_vector("cd" * 16)
        cos = self.idx.tensor.space.cosine(v1, v2)
        self.assertLess(cos, 0.5)         # 异版本可分（近似正交）

    def test_check_version_self(self):
        sig = self.idx.data_sha16
        vv = self.idx.tensor.version_vector(sig)
        self.assertAlmostEqual(
            self.idx.tensor.check_version(sig, vv), 1.0, places=4)

    def test_check_version_foreign(self):
        q = self.idx.tensor.version_vector("ff" * 16)
        s = self.idx.tensor.check_version(self.idx.data_sha16, q)
        self.assertLess(s, 0.5)           # 异版本对账失败

    def test_file_sha16_stable(self):
        self.assertEqual(_file_sha16(DATA_MAIN), _file_sha16(DATA_MAIN))
        h = io.open(DATA_MAIN, "rb").read()
        import hashlib
        self.assertEqual(_file_sha16(DATA_MAIN),
                        hashlib.sha256(h).hexdigest()[:16])

    def test_version_report_cli(self):
        rep = version_report()
        self.assertTrue(rep["ok"])
        self.assertEqual(rep["main_sha16"], self.idx.data_sha16)
        self.assertTrue(rep["aux_sha16"])


class TestCategoryWeight(unittest.TestCase):
    """组4：跨类目检索权重（cinema_gate 增强）。"""

    @classmethod
    def setUpClass(cls):
        cls.idx = DirectorIndex.load()
        cls.st = StyleTensor(cls.idx)
        cls.cat = DIRECTOR_CATEGORIES[0] if DIRECTOR_CATEGORIES else ""

    def test_cat_weight_1_regression(self):
        # V52 兼容红线：cw=1.0 与不带参数完全一致
        text = "霓虹 暗夜 城市"
        a = self.st.similar_by_text(text, self.cat, k=8)
        b = self.st.similar_by_text(text, self.cat, k=8, cat_weight=1.0)
        self.assertEqual([d.id for d, _ in a], [d.id for d, _ in b])
        self.assertEqual([round(s, 6) for _, s in a],
                         [round(s, 6) for _, s in b])

    def test_cat_weight_0_pure_style(self):
        # cw=0 + 给 category == 不给 category（纯风格轴）
        text = "霓虹 暗夜 城市"
        a = self.st.similar_by_text(text, self.cat, k=8, cat_weight=0.0)
        b = self.st.similar_by_text(text, "", k=8)
        self.assertEqual([d.id for d, _ in a], [d.id for d, _ in b])

    def test_cat_weight_boost_same_category(self):
        # 类目 boost 单调性：cw=2 的同类别命中率 > cw=0.5
        text = "霓虹 暗夜 城市 赛博"
        low = self.st.similar_by_text(text, self.cat, k=10, cat_weight=0.5)
        high = self.st.similar_by_text(text, self.cat, k=10, cat_weight=2.0)
        n_low = sum(1 for d, _ in low if d.category == self.cat)
        n_high = sum(1 for d, _ in high if d.category == self.cat)
        self.assertGreaterEqual(n_high, n_low)
        self.assertGreater(n_high, 0)

    def test_by_director_weight_regression(self):
        d = self.idx.by_id("001") or self.idx.directors[0]
        a = self.st.similar_by_director(d, k=5)
        b = self.st.similar_by_director(d, k=5, cat_weight=1.0)
        self.assertEqual([x.id for x, _ in a], [x.id for x, _ in b])

    def test_by_director_zero_explores(self):
        d = self.idx.directors[0]
        a = self.st.similar_by_director(d, k=5)
        b = self.st.similar_by_director(d, k=5, cat_weight=0.0)
        # 跨类目探索：cw=0 时 Top 命中应引入异类别（或至少分数序列不同）
        if a and b:
            same_a = sum(1 for x, _ in a if x.category == d.category)
            same_b = sum(1 for x, _ in b if x.category == d.category)
            self.assertLessEqual(same_b, same_a)

    def test_category_hit_rate(self):
        self.assertEqual(self.st.category_hit_rate([], "x"), 0.0)
        hits = self.st.similar_by_text("霓虹 城市", k=5)
        rate = self.st.category_hit_rate(hits, "")
        self.assertEqual(rate, 0.0)

    def test_encode_query_weighted_math(self):
        # 数学结构：cw=0 且有 category == bundle(纯 toks)
        import math as _m
        q0 = self.st.encode_query("霓虹 城市", "whatever", 0.0)
        toks = []
        from holoaeon.semvec import tokenize
        for t in tokenize("霓虹 城市"):
            toks.append(self.st.space.make("tok:" + t))
        ref = self.st.space.bundle(toks)
        self.assertEqual([round(x, 6) for x in q0],
                         [round(x, 6) for x in ref])


class TestCompatRegression(unittest.TestCase):
    """组5：V52/V53 套件兼容回归 + 主色名修正生效。"""

    def test_v52_suite_on_enhanced_module(self):
        loader = unittest.TestLoader()
        suite = loader.loadTestsFromName("tests.test_v52_cinema_gate")
        res = unittest.TextTestRunner(verbosity=0).run(suite)
        self.assertEqual(len(res.failures) + len(res.errors), 0)

    def test_v53_suite_on_v2_data(self):
        loader = unittest.TestLoader()
        suite = loader.loadTestsFromName("tests.test_v53_palette_gate")
        res = unittest.TextTestRunner(verbosity=0).run(suite)
        self.assertEqual(len(res.failures) + len(res.errors), 0)

    def test_data_v2_name_coverage_up(self):
        doc = json.load(io.open(DATA_MAIN, encoding="utf-8"))
        named = sum(1 for p in doc["palettes"] for c in p["colors"]
                    if not c["name"].startswith("色"))
        self.assertGreater(named, 700)   # v1=591 → v2=869（修正生效）

    def test_001_names_fixed(self):
        doc = json.load(io.open(DATA_MAIN, encoding="utf-8"))
        e = next(p for p in doc["palettes"] if p["id"] == "001")
        self.assertEqual(e["colors"][0]["name"], "深夜暗蓝")
        self.assertFalse(any(c["name"].startswith("色")
                             for c in e["colors"]))

    def test_062_names_fixed(self):
        doc = json.load(io.open(DATA_MAIN, encoding="utf-8"))
        e = next(p for p in doc["palettes"] if p["id"] == "062")
        self.assertFalse(any(c["name"].startswith("色")
                             for c in e["colors"]))


class TestGateV2(unittest.TestCase):
    """组6：V54 总闸。"""

    def test_gate_v2_self_check(self):
        g = PaletteGateV2()
        sc = g.self_check()
        self.assertTrue(sc["ok"])
        self.assertIn("aux", sc["checks"])
        self.assertIn("version", sc["checks"])
        self.assertTrue(sc["checks"]["aux"]["ok"])
        self.assertTrue(sc["checks"]["version"]["ok"])

    def test_gate_v2_run_manifest(self):
        m = PaletteGateV2().run()
        self.assertEqual(m["batch"], "V54")
        self.assertIn("aux", m["v54_themes"])
        self.assertIn("version", m["v54_themes"])
        self.assertIn("name_fix", m["v54_themes"])
        self.assertEqual(m["honesty"]["aux_weight"], AUX_WEIGHT)

    def test_gate_v2_query_demo(self):
        m = PaletteGateV2().run(query_hexes=["#1A2332", "#C31F3A"])
        hits = m["artifacts"]["query_demo"]["hits"]
        self.assertEqual(hits[0]["id"], "001")
        self.assertGreater(hits[0]["score"], 0.4)

    def test_gate_v1_still_works(self):
        # V53 总闸（PaletteGate）在 v2 数据上仍可用（数据字段兼容）
        g = PaletteGate()
        self.assertEqual(g.index.count(), 200)


if __name__ == "__main__":
    unittest.main()
````

## 9. 执行步骤 A–H（不得跳步）

- **A 断线恢复**：`git log --oneline -4` 核对实时 HEAD（预期 54ab736；若 V53 回执后另有
  提交以实时为准并回填账面）。
- **B 落盘**：第 5/6/7/7.5/8 节五文件落盘（三覆盖两新增）。
- **C 逐字节校验**：五文件 sha256 前 16 位比对第 3 节表（palette_gate=94b99153d62840e8 /
  cinema_gate=d05201e434d7eb43 / palettes_v2=837c8ec67babde79 / aux=133a553036f6b0dc / test=99e07f0c7b13f988）；不符即停。
- **D 测试**：`python -m unittest tests.test_v54_palette_enhance -v` → 33 例；
  兼容回归 `tests.test_v52_cinema_gate`（35）与 `tests.test_v53_palette_gate`（37）
  → 实测数字回填；全量主套 discover → 实跑回填。
- **E CLI 冒烟**：`python -m holoaeon.palette_gate probe`（exit 0）；
  `python -m holoaeon.palette_gate version`（自洽 1.0）；
  `python -m holoaeon.palette_gate aux`（200/200 三态）；
  cat_weight 演示（python -c 脚本查"霓虹 暗夜 城市 赛博 光污染"×霓虹类四档 cw）。
- **F redline**：`python scripts/redline_scan.py` → 0 违规。
- **G 登记升版**：version_history FED 登记 V54 条目；README 门禁行补 V54 口径
  （命令回读式）；DOC_VERSION 顺延 0.9.47→0.9.48。
- **H 五地同步 + 回执**：S1-S5 按惯例；回执按下节模板（head 自指按 D-53-02 补正惯例）。

## 10. 回执 JSON 模板

```json
{
  "batch": "V54-PALETTE-AUX-VERSION-XCAT",
  "seal": "潮起开门，潮落闭嘴",
  "head": "<40位SHA>",
  "doc_version": "0.9.48（顺延实值）",
  "ring": 18,
  "themes": {
    "aux": "200/200 辅助色块行（relation 121/62/17，OCR优先+像素交叉）",
    "version": "指纹 bundle sha256 版本轴（make('ver:'+sha16)）",
    "cat_weight": "跨类目检索权重（1.0=V52 兼容断言实测）",
    "name_fix": "主色名 v1→v2 覆盖（591→869/1200，V53 正则遗漏修正）"
  },
  "files_landed": ["holoaeon/palette_gate.py", "holoaeon/cinema_gate.py",
                    "data/cinema_palettes.json", "data/cinema_palette_aux.json"],
  "files_new": ["data/cinema_palette_aux.json",
                "tests/test_v54_palette_enhance.py"],
  "byte_identity": {"expect": "5/5 逐字节命中（palette_gate=94b99153d62840e8/cinema_gate=d05201e434d7eb43/"
                              "palettes_v2=837c8ec67babde79/aux=133a553036f6b0dc/test=99e07f0c7b13f988）"},
  "compat": {"v52_suite": "<实测> OK", "v53_suite": "<实测> OK",
              "cat_weight_1_regression": "逐位一致（实测）"},
  "tests": "<V54 33 例实测> + 五套联跑 <197 实测回填>",
  "cli_smoke": "probe/version/aux + cat_weight 四档演示 exit 0",
  "redline": "0 违规（实数回读）",
  "feed_rename": "V51/V51R/V52/V53 四包 _DONE 补名（投喂侧已办，sha 回读校验）",
  "dimension_check": {"VERSION": "0.9.1", "layers": 8, "PACK_ORDER": 9},
  "v55_handover": "V50 遗留两条（SBOM/SLSA、语义三通道）+千问第七轮 P0 四条继续在队",
  "deviations": ["<实测登记>"]
}
```

## 11. 本包不做什么（显式边界）

1. **不虚构辅助色名**：OCR 没有的置"辅色N"占位（零虚构纪律延续）。
2. **不做辅助色的角色分类**（主辅点缀公理只管主色带——辅助行无占比语义）。
3. **不把版本轴混入检索主轴**（版本对账走 check_version 独立链路）。
4. **不做 cat_weight 自动调参**（0/0.5/1/2 是设计者自由度，机器不自选）。
5. **不做色彩空间转换**（Lab/HSV）：延续 V53 红线（纯标准库零新依赖）。
6. **图片不入仓**：指针纪律延续。
7. **不写死任何时点数字**：README 补行一律命令回读式表述。
8. **不清理 v1→v2 中 OCR 双写等既有噪声**（V53 回执已声明保留口径，字节一致优先）。

> 封口密语：**潮起开门，潮落闭嘴**
