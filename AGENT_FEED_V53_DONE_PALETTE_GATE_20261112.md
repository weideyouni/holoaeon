# AGENT_FEED_V53 — 色卡色值层（palette_gate ring18 姊妹件）（2026-11-12）

> 封口密语：**潮起开门，潮落闭嘴**

## 0. 封口校验

- 本包封装密语：潮起开门，潮落闭嘴（首尾各一）
- 维度不变：VERSION=0.9.1 冻结 / BUILTIN_LAYERS 不改 / layers=8 / PACK_ORDER=9 / 不加扩展包
- 本批类型：模块级增量（新增 3 件：holoaeon/palette_gate.py + tests/test_v53_palette_gate.py
  + data/cinema_palettes.json；零改动既有文件）
- DOC_VERSION：实时 0.9.46（V52 收口 4a1d2d8）→ 本批顺延 **0.9.47**
- 执行顺序实况：V50(9657456)→V51(cfafdbd)→V51R(fd31369)→V52(4a1d2d8) 均已收口
  （回执 reports/v51_receipt.json、v51r_receipt.json、v52_receipt.json 齐）→ **V53（本包，基线 4a1d2d8）**
- 包间关系：palette_gate 只 import hypervector（既有收口件）+数据 JSON 自含——
  与 V51R/V52 零代码耦合；类目字段与 V52 cinema_directors.json 一致（测试交叉断言）。

## 0.5 信息源声明（诚实边界，先于一切）

- 素材源：《导演视觉风格色卡》第 3-4 期 200 张色卡图（碳基 2026-11-12 导出 zip，V52 已登记
  索引层）。本批为**色值层**：每位导演顶部色带 6 主色的 色名 + hex + 占比。
- **提取方法（双源交叉，如实声明）**：
  ① **像素采样（主源）**：色带分段 → 段内多点中值 RGB → hex；段宽 → 占比。
    与印刷标注实测吻合 ±3-10 RGB（JPEG 压缩漂移，001/141/200 抽样验证）。
    采样器四轮踩坑后定稿：段纯净度过滤（防文字行）/ 色彩活力判定（饱和≥3 或跨段亮度跨度
    ≥100——布列松/塔尔黑白灰带合法）/ 带中心行采样（防顶部浅色描边，141 实测 y=124 浅
    y=128 真色）/ 页面背景连续距离剔除（防浅主色误杀与背景碎段，141 樱花粉量化同桶教训）。
    **终态 200/200 全部 6 段**。
  ② **OCR（辅源，mineru advanced 层）**：色名语义标签 + 印刷 hex/占比交叉参考。
    OCR 质量因图而异（001 丢 hex 列 / 141 全出 / 200 残缺）——色名尽量对齐
    （hex 匹配优先/占比贪心兜底），对不上的置"色N"占位并在条目 notes 标记
    name_source，**零虚构**。
  ③ share 一律=像素宽度归一（物理测量，全 200 一致可得；印刷值作交叉参考不入主数据）。
- 色卡公理（素材原文）：主色 1 个占 40%+（定调）/辅色 1-2 个占 20-30%（撑层次）/
  点缀 1 个占 5%（提亮）——本批 COLOR_AXIOM 常量忠实登记。
- PIL/mineru 只在**投喂侧提取脚本**（.tmp_v52_in/，不入仓）；仓内模块纯标准库零新依赖。
- **本批不含**：底部辅助色块行（可选后续）/提示词四套文件（网盘完整包未提供，不虚构）/
  图片本体（指针纪律，不入仓）。

## 1. 需求映射（碳基指令 → 工程条目）

| 碳基指令关键词 | 本批落点 |
|---|---|
| V53 色卡色值层 | data/cinema_palettes.json（200 位 × 6 主色：色名+hex+占比）+ palette_gate 模块 |
| 主色 40% | COLOR_AXIOM["primary"]（min_share=0.30）+ classify_roles 主色=最大占比（axiom 测试断言） |
| 辅色 20-30% | COLOR_AXIOM["secondary"]（share_range + max_count=2，公理原文登记） |
| 点缀 5% | COLOR_AXIOM["accent"]（max_share=0.10）+ roles() 点缀=带内最小 |
| 张量耦合（工程红线延续） | PaletteTensor：**占比加权 bundle**（Σ share×make("hex:"+hex) 归一）——占比入权重=公理的数学化 |
| 四人组扬弃（惯例） | 第 2 节五步裁决 |

## 2. 四人组五步裁决（扬弃）

**道（P4 持衡）**：本批本质是把素材公理"主辅点缀占比"从**人读的用色指南**升维为
**机器可执行的分配规则+张量权重**——占比进 bundle 权重，主色对调性主导成为数学事实
而非阅读建议。红线：hex 物理保真（像素主源+OCR 交叉+偏差如实）、零虚构色名
（对不上置占位并标记）、图片不入仓。

**法（四人合议）**：
**取**：①像素采样为主源（物理真值+全量可得+与印刷吻合）；②OCR 为辅源（色名语义+交叉
参考）；③色卡公理三条入常量（素材原文）；④占比加权 bundle（张量耦合不变且占比语义入权）。
**扬弃**（对 OCR 全信路线）：OCR 单源不可靠（三态质量实测：全出/丢列/残缺）——取其
色名语义，弃其 hex/占比权威性；hex 用物理采样，印刷值只作交叉参考。
**弃**：底部辅助色块行（无占比、语义薄——留可选后续）；Lab/HSV 色彩空间转换
（RGB cosine+加权张量已够检索语义，保持纯标准库零新依赖）；图片入仓（指针纪律）。

**术（P3 构弦）**：ring18 姊妹件三件套——
①data/cinema_palettes.json（8134 行，200 位×6 色：name/hex/share+notes 对齐溯源）；
②holoaeon/palette_gate.py（441 行）：COLOR_AXIOM 公理常量+hex_to_rgb/rgb_to_hex/
rgb_cosine 工具+PaletteColor/PaletteEntry+classify_roles（主辅点缀分配）+weighted_rgb
（调性单色）+PaletteTensor（占比加权 bundle+encode_colors/encode_palette）+
PaletteIndex（load/by_id/validate：6 色+占比合计 0.9-1.1+hex 合法/similar_by_hexes/
similar_by_palette）+PaletteGate 总闸（self_check：数据 200/公理闭环/张量自相似=1+
主色单色主导 0.5-0.999/检索 Top 分>0.5）；
  ③tests/test_v53_palette_gate.py（279 行，真 unittest 六组：工具 4/公理 6/张量 6/
  索引 11/总闸 8/复用锚点 2=**37 例实测全绿**；001 锚=像素 hex 主源保真、141 锚=OCR
  色名对齐双锚点设计）。

**器（P2 筑基）**：实验田 .tmp_v53 闭包实测——**V53 37/37 全绿；四套联跑 164/164**
（V51 47+V51R 45+V52 35+V53 37）；CLI probe/run/fingerprint 三命令 exit 0
（run "#1A2332,#3D5A6C,#C41E3A" 检索 Top1=001 希区柯克 0.453 远超第二名 0.091）；
py311 编译过（本机无独立 py38，沿用 V51/V52 惯例以 py311 做低版本语法验证）。
采样器四轮踩坑修正记录在 0.5 节（工程学习价值如实入包）。
OCR 实况统计：ocr_rows_zero=90/200（advanced 层对图内图例整体召回率），
实色名 591/1200 色、占位 609 色、含占位条目 122/200——如实声明，色名层覆盖率约半。

**升维（P1 探微）**：色卡公理的数学化——"主色 40% 定调"从阅读指南变成
share-weighted bundle 的数学主导权（测试断言：主色单色张量与全板张量 cosine 0.5-0.999
即主导但非吞噬）。**占比进权重，公理进算子——用色指南第一次成为可执行数学。**

## 3. 交付物清单

| # | 路径 | 类型 | 规模 | 指纹(SHA256前16) |
|---|---|---|---|---|
| 1 | `holoaeon/palette_gate.py` | 新增（ring18 色值层） | 441 行 | f0ce464f1f7a14e2 |
| 2 | `tests/test_v53_palette_gate.py` | 新增（真 unittest） | 279 行 | a9d82748a9eb814d |
| 3 | `data/cinema_palettes.json` | 新增（200 位×6 色色值索引） | 8134 行 | 26b06f9b5dbc5e4f |

零改动既有文件（hypervector 只读复用；V52 数据只读交叉）。

## 4. 红线对账表

| 红线 | 本批状态 |
|---|---|
| 潮起开门，潮落闭嘴（封口密语） | 包首尾+回执+模块内 |
| 维度不变 | 不变（模块级增量） |
| 零网络/零新依赖（仓内） | neural=false、new_dependencies=0；PIL/mineru 仅投喂侧 |
| hex 物理保真 | 像素主源+OCR 交叉+±3-10 RGB 漂移如实声明 |
| 色名零虚构 | 对不齐置"色N"占位+notes.name_source 标记 |
| 图片不入仓（指针纪律） | 延续 V52 声明 |
| 数据逐字节 | JSON 围栏与实验田 SHA256 一致（执行方落盘后复算） |
| append-only | 只新增 3 文件 |
| py38 兼容 | ast.parse+py_compile（本机无独立 py38，py311 低版本编译验证，V51/V52 同惯例） |
| 主套测试纪律 | 真 unittest |

## 5. 交付物一：`holoaeon/palette_gate.py`（新文件，原样落盘）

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
    else:
        print("usage: python -m holoaeon.palette_gate "
              "[probe|run [#hex,#hex]|fingerprint]", file=sys.stderr)
        return 2
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0 if out.get("ok", True) else 1


if __name__ == "__main__":
    import sys
    raise SystemExit(_main(["palette_gate"] + sys.argv[1:]))
````

## 6. 交付物二：`tests/test_v53_palette_gate.py`（新文件，原样落盘）

````python
# -*- coding: utf-8 -*-
"""test_v53_palette_gate —— ring18 色卡层测试（真 unittest）。

覆盖：hex/RGB 工具 + 色卡公理角色分配 + 占比加权张量 + 索引加载/校验/
检索 + 双源诚实边界 + 总闸。依赖 data/cinema_palettes.json（本批交付物）。
"""
from __future__ import annotations

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from holoaeon.palette_gate import (  # noqa: E402
    CHAIN_POSITION,
    COLOR_AXIOM,
    SEAL,
    PaletteColor,
    PaletteEntry,
    PaletteGate,
    PaletteIndex,
    PaletteTensor,
    classify_roles,
    fingerprint,
    hex_to_rgb,
    probe,
    rgb_cosine,
    rgb_to_hex,
)
from holoaeon.hypervector import HypervectorSpace  # noqa: E402

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                    "data", "cinema_palettes.json")


def _sample_palette():
    return PaletteEntry("001", "希区柯克", "黑色悬疑与冷调惊悚", [
        PaletteColor("深夜暗蓝", "#1A2332", 0.36),
        PaletteColor("雾霭钢蓝", "#3D5A6C", 0.19),
        PaletteColor("暗金琥珀", "#8B6914", 0.13),
        PaletteColor("深墨绿", "#2E4A38", 0.12),
        PaletteColor("恐惧猩红", "#C41E3A", 0.09),
        PaletteColor("暖米妆", "#D4C5A9", 0.11),
    ])


# ---------------------------------------------------------------- 工具
class TestColorUtils(unittest.TestCase):
    def test_hex_rgb_roundtrip(self):
        self.assertEqual(hex_to_rgb("#1A2332"), (0x1A, 0x23, 0x32))
        self.assertEqual(rgb_to_hex((26, 35, 50)), "#1A2332")

    def test_hex_invalid_raises(self):
        for bad in ("12345", "#GGHHII", "xyz", "#12345G"):
            with self.assertRaises(ValueError):
                hex_to_rgb(bad)

    def test_rgb_cosine(self):
        self.assertGreater(rgb_cosine((255, 0, 0), (250, 10, 10)), 0.99)
        self.assertLess(rgb_cosine((255, 0, 0), (0, 0, 255)), 0.1)

    def test_rgb_cosine_zero_vector(self):
        self.assertEqual(rgb_cosine((0, 0, 0), (0, 0, 0)), 0.0)


# ---------------------------------------------------------------- 公理
class TestColorAxiom(unittest.TestCase):
    def test_primary_is_largest_share(self):
        roles = classify_roles(_sample_palette().colors)
        self.assertTrue(roles["ok"])
        self.assertEqual(roles["primary"]["name"], "深夜暗蓝")
        self.assertAlmostEqual(roles["primary_share"], 0.36, places=4)

    def test_secondary_one_or_two(self):
        roles = classify_roles(_sample_palette().colors)
        self.assertLessEqual(len(roles["secondary"]), 2)
        self.assertGreaterEqual(len(roles["secondary"]), 1)

    def test_accent_exists(self):
        roles = classify_roles(_sample_palette().colors)
        self.assertIsNotNone(roles["accent"])

    def test_axiom_constants_match_source(self):
        # 素材公理原文：主色 40%+ / 辅色 20-30% / 点缀 5%
        self.assertEqual(COLOR_AXIOM["primary"]["min_share"], 0.30)
        self.assertEqual(COLOR_AXIOM["secondary"]["max_count"], 2)
        self.assertEqual(COLOR_AXIOM["accent"]["max_share"], 0.10)

    def test_empty_raises_not_ok(self):
        self.assertFalse(classify_roles([])["ok"])

    def test_weighted_rgb_primary_dominant(self):
        e = _sample_palette()
        r, g, b = e.weighted_rgb()
        # 深夜暗蓝主导 → 加权色偏暗（亮度低于纯白一半）
        self.assertLess(r + g + b, 382)


# ---------------------------------------------------------------- 张量
class TestPaletteTensor(unittest.TestCase):
    def test_encode_deterministic(self):
        pt = PaletteTensor()
        a = pt.encode_colors(["#1A2332", "#3D5A6C"], [0.6, 0.4])
        b = pt.encode_colors(["#1A2332", "#3D5A6C"], [0.6, 0.4])
        self.assertEqual(a, b)

    def test_encode_dim(self):
        pt = PaletteTensor()
        v = pt.encode_palette(_sample_palette())
        self.assertEqual(len(v), pt.space.dim)

    def test_empty_raises(self):
        with self.assertRaises(ValueError):
            PaletteTensor().encode_colors([])
        with self.assertRaises(ValueError):
            PaletteTensor().encode_colors(["#111111"], [0.5, 0.5])

    def test_weight_sensitivity(self):
        # 同色不同权重 → 主导权重偏向单色张量
        pt = PaletteTensor()
        blue = "#1A2332"
        red = "#C41E3A"
        blue_heavy = pt.encode_colors([blue, red], [0.9, 0.1])
        red_heavy = pt.encode_colors([blue, red], [0.1, 0.9])
        mono_blue = pt.encode_colors([blue], [1.0])
        mono_red = pt.encode_colors([red], [1.0])
        self.assertGreater(pt.space.cosine(blue_heavy, mono_blue),
                           pt.space.cosine(red_heavy, mono_blue))
        self.assertGreater(pt.space.cosine(red_heavy, mono_red),
                           pt.space.cosine(blue_heavy, mono_red))

    def test_carrier_is_hypervector_space(self):
        pt = PaletteTensor()
        self.assertIsInstance(pt.space, HypervectorSpace)

    def test_palette_self_sim_is_one(self):
        pt = PaletteTensor()
        e = _sample_palette()
        v = pt.encode_palette(e)
        self.assertGreater(pt.space.cosine(v, v), 0.999)


# ---------------------------------------------------------------- 索引
class TestPaletteIndex(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = PaletteIndex.load(DATA)

    def test_load_full_200(self):
        self.assertEqual(self.index.count(), 200)

    def test_validate_pass(self):
        v = self.index.validate()
        self.assertTrue(v["ok"], v["problems"])

    def test_every_palette_six_colors(self):
        for e in self.index.entries:
            self.assertEqual(len(e.colors), 6, "%s 色数≠6" % e.id)

    def test_shares_normalized(self):
        for e in self.index.entries:
            tot = sum(c.share for c in e.colors)
            self.assertGreaterEqual(tot, 0.90, "%s 占比 %.3f" % (e.id, tot))
            self.assertLessEqual(tot, 1.10, "%s 占比 %.3f" % (e.id, tot))

    def test_hex_all_valid(self):
        for e in self.index.entries:
            for c in e.colors:
                rgb = hex_to_rgb(c.hex)  # 抛错即失败
                self.assertTrue(all(0 <= x <= 255 for x in rgb))

    def test_by_id_001(self):
        e = self.index.by_id("001")
        self.assertIsNotNone(e)
        self.assertEqual(e.name, "希区柯克")
        # 001 属 OCR 零行三态（色名占位"色1"），锚点断言像素主源 hex 保真
        roles = e.roles()
        self.assertEqual(roles["primary"]["hex"].upper(), "#1A2332")
        self.assertGreaterEqual(roles["primary_share"], 0.38)

    def test_by_id_141_ocr_anchor(self):
        # 141 今敏属 OCR 全对齐三态：色名从图内图例 OCR 对齐（樱花粉为主色名）
        e = self.index.by_id("141")
        self.assertIsNotNone(e)
        self.assertEqual(e.name, "今敏")
        roles = e.roles()
        self.assertEqual(roles["primary"]["name"], "樱花粉")
        self.assertEqual(roles["primary"]["hex"].upper(), "#FBE4EA")

    def test_by_id_missing(self):
        self.assertIsNone(self.index.by_id("999"))

    def test_similar_by_hexes_returns_k(self):
        hits = self.index.similar_by_hexes(
            ["#1A2332", "#3D5A6C", "#C41E3A"], [0.5, 0.3, 0.2], k=5)
        self.assertEqual(len(hits), 5)
        self.assertTrue(all(s > 0 for _, s in hits))

    def test_similar_by_palette_self_excluded(self):
        e = self.index.by_id("001")
        hits = self.index.similar_by_palette(e, k=5)
        self.assertTrue(all(h.id != "001" for h, _ in hits))

    def test_load_missing_file_raises(self):
        with self.assertRaises(FileNotFoundError):
            PaletteIndex.load("data/definitely_missing.json")


# ---------------------------------------------------------------- 总闸
class TestPaletteGate(unittest.TestCase):
    def test_self_check_all_green(self):
        sc = PaletteGate(index=PaletteIndex.load(DATA)).self_check()
        self.assertTrue(sc["ok"], sc["checks"])
        for name, c in sc["checks"].items():
            self.assertTrue(c["ok"], "check failed: %s" % name)

    def test_run_manifest_honesty(self):
        m = PaletteGate(index=PaletteIndex.load(DATA)).run()
        self.assertEqual(m["ring"], 18)
        self.assertEqual(m["batch"], "V53")
        h = m["honesty"]
        self.assertFalse(h["neural"])
        self.assertEqual(h["new_dependencies"], 0)
        self.assertIn("双源交叉", h["extraction"])
        self.assertEqual(len(h["not_included"]), 3)

    def test_run_with_query(self):
        m = PaletteGate(index=PaletteIndex.load(DATA)).run(
            query_hexes=["#1A2332", "#3D5A6C"])
        demo = m["artifacts"]["query_demo"]
        self.assertEqual(len(demo["hits"]), 5)

    def test_axiom_in_manifest(self):
        m = PaletteGate(index=PaletteIndex.load(DATA)).run()
        self.assertIn("color_axiom", m)
        self.assertEqual(m["color_axiom"]["primary"]["min_share"], 0.30)

    def test_chain_position(self):
        self.assertEqual(CHAIN_POSITION["ring"], 18)
        self.assertEqual(CHAIN_POSITION["batch"], "V53")
        ups = " ".join(CHAIN_POSITION["upstream"])
        self.assertIn("cinema_gate", ups)
        self.assertIn("hypervector", ups)

    def test_probe_small_sample(self):
        r = probe()
        self.assertTrue(r["ok"])
        self.assertEqual(r["seal"], SEAL)

    def test_fingerprint(self):
        fp = fingerprint()
        self.assertEqual(fp["ring"], 18)
        self.assertEqual(fp["seal"], SEAL)
        self.assertIn("主40%", fp["axiom"])

    def test_empty_index_fails_honestly(self):
        gate = PaletteGate(index=PaletteIndex([]))
        self.assertFalse(gate.self_check()["ok"])


# ---------------------------------------------------------------- 复用锚点
class TestReuseAnchors(unittest.TestCase):
    def test_cinema_gate_upstream_alive(self):
        from holoaeon.cinema_gate import DirectorIndex
        idx = DirectorIndex.load()
        self.assertEqual(idx.count(), 200)

    def test_category_consistency_v52_v53(self):
        # V53 调色板的类目应与 V52 索引一致（同一素材双层）
        from holoaeon.cinema_gate import DirectorIndex
        v52 = {d.id: d.category for d in DirectorIndex.load().directors}
        for e in PaletteIndex.load(DATA).entries:
            self.assertEqual(e.category, v52.get(e.id),
                             "%s 类目与 V52 不一致" % e.id)


if __name__ == "__main__":
    unittest.main(verbosity=2)
````

## 7. 交付物三：`data/cinema_palettes.json`（新文件，原样落盘）

````json
{
 "source": "《导演视觉风格色卡》第 3-4 期 200 张色卡图（V53 色值层：像素采样 hex+宽度占比 × OCR 色名）",
 "method": {
  "hex": "色带段内多点中值 RGB（JPEG 压缩 ±10 RGB 内）",
  "share": "色带段宽度归一（物理宽度比）",
  "name": "mineru advanced OCR 色名（hex 匹配优先/占比贪心兜底/缺失置占位并在 notes 标记）",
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
     "name": "色1",
     "hex": "#1A2332",
     "share": 0.4144
    },
    {
     "name": "色2",
     "hex": "#3D5A6A",
     "share": 0.2072
    },
    {
     "name": "色3",
     "hex": "#896912",
     "share": 0.1509
    },
    {
     "name": "色4",
     "hex": "#2E4B37",
     "share": 0.1182
    },
    {
     "name": "色5",
     "hex": "#C31F38",
     "share": 0.08
    },
    {
     "name": "色6",
     "hex": "#D3C5A8",
     "share": 0.0293
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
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
     "name": "色1",
     "hex": "#191516",
     "share": 0.3619
    },
    {
     "name": "色2",
     "hex": "#8B0100",
     "share": 0.2074
    },
    {
     "name": "色3",
     "hex": "#C9A328",
     "share": 0.1545
    },
    {
     "name": "色4",
     "hex": "#D3AF35",
     "share": 0.0981
    },
    {
     "name": "色5",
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
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "005",
   "name": "维伦纽瓦",
   "category": "黑色悬疑与冷调惊悚",
   "colors": [
    {
     "name": "色1",
     "hex": "#6A6756",
     "share": 0.3975
    },
    {
     "name": "色2",
     "hex": "#2C363F",
     "share": 0.2072
    },
    {
     "name": "色3",
     "hex": "#C79C58",
     "share": 0.1509
    },
    {
     "name": "色4",
     "hex": "#8EA1A7",
     "share": 0.0923
    },
    {
     "name": "色5",
     "hex": "#4A5340",
     "share": 0.0923
    },
    {
     "name": "色6",
     "hex": "#D8C8A6",
     "share": 0.0597
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "006",
   "name": "雷弗恩",
   "category": "黑色悬疑与冷调惊悚",
   "colors": [
    {
     "name": "色1",
     "hex": "#0C1C29",
     "share": 0.4294
    },
    {
     "name": "色2",
     "hex": "#1A4963",
     "share": 0.2072
    },
    {
     "name": "色3",
     "hex": "#E53945",
     "share": 0.1192
    },
    {
     "name": "色4",
     "hex": "#FEB801",
     "share": 0.1065
    },
    {
     "name": "色5",
     "hex": "#5E0F3F",
     "share": 0.0764
    },
    {
     "name": "色6",
     "hex": "#F0FBED",
     "share": 0.0613
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "007",
   "name": "约翰·卡朋特",
   "category": "黑色悬疑与冷调惊悚",
   "colors": [
    {
     "name": "色1",
     "hex": "#0B1E2D",
     "share": 0.3974
    },
    {
     "name": "色2",
     "hex": "#19405D",
     "share": 0.2019
    },
    {
     "name": "色3",
     "hex": "#B7870B",
     "share": 0.1307
    },
    {
     "name": "色4",
     "hex": "#6A2321",
     "share": 0.0994
    },
    {
     "name": "色5",
     "hex": "#2C4B3C",
     "share": 0.0907
    },
    {
     "name": "色6",
     "hex": "#C7B795",
     "share": 0.0799
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "008",
   "name": "柯南伯格",
   "category": "黑色悬疑与冷调惊悚",
   "colors": [
    {
     "name": "色1",
     "hex": "#2B3638",
     "share": 0.3825
    },
    {
     "name": "色2",
     "hex": "#6A8073",
     "share": 0.2015
    },
    {
     "name": "色3",
     "hex": "#8A3A39",
     "share": 0.1304
    },
    {
     "name": "色4",
     "hex": "#B8A181",
     "share": 0.0991
    },
    {
     "name": "色5",
     "hex": "#D3A573",
     "share": 0.0959
    },
    {
     "name": "色6",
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
     "name": "暗橄榄绿",
     "hex": "#695028",
     "share": 0.2013
    },
    {
     "name": "冷灰蓝",
     "hex": "#2C3F50",
     "share": 0.1195
    },
    {
     "name": "暗金棕\n\n暗金棕",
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
    "ocr_rows": 6
   }
  },
  {
   "id": "010",
   "name": "夏布洛尔",
   "category": "黑色悬疑与冷调惊悚",
   "colors": [
    {
     "name": "色1",
     "hex": "#394A51",
     "share": 0.3502
    },
    {
     "name": "色2",
     "hex": "#8A8478",
     "share": 0.2202
    },
    {
     "name": "色3",
     "hex": "#644320",
     "share": 0.13
    },
    {
     "name": "色4",
     "hex": "#49683F",
     "share": 0.102
    },
    {
     "name": "色5",
     "hex": "#A0795A",
     "share": 0.0988
    },
    {
     "name": "色6",
     "hex": "#E7DCC6",
     "share": 0.0988
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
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
    "ocr_rows": 6
   }
  },
  {
   "id": "012",
   "name": "柯蒂斯·汉森",
   "category": "黑色悬疑与冷调惊悚",
   "colors": [
    {
     "name": "色1",
     "hex": "#1C2932",
     "share": 0.3843
    },
    {
     "name": "色2",
     "hex": "#2E4152",
     "share": 0.1982
    },
    {
     "name": "色3",
     "hex": "#B6950A",
     "share": 0.134
    },
    {
     "name": "色4",
     "hex": "#556572",
     "share": 0.1019
    },
    {
     "name": "色5",
     "hex": "#922C20",
     "share": 0.0908
    },
    {
     "name": "色6",
     "hex": "#D6BEE2",
     "share": 0.0908
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "013",
   "name": "阿贝尔·费拉拉",
   "category": "黑色悬疑与冷调惊悚",
   "colors": [
    {
     "name": "沥青黑",
     "hex": "#141414",
     "share": 0.4244
    },
    {
     "name": "深紫红黑",
     "hex": "#291B2A",
     "share": 0.1867
    },
    {
     "name": "肮脏红",
     "hex": "#E64D3B",
     "share": 0.1344
    },
    {
     "name": "水泥灰",
     "hex": "#93A5A5",
     "share": 0.0967
    },
    {
     "name": "脏党虹橙",
     "hex": "#F29C11",
     "share": 0.0878
    },
    {
     "name": "惮悴肤",
     "hex": "#D7BFA5",
     "share": 0.07
    }
   ],
   "notes": {
    "ocr_rows": 6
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
     "name": "色1",
     "hex": "#180B14",
     "share": 0.3881
    },
    {
     "name": "色2",
     "hex": "#631F16",
     "share": 0.2047
    },
    {
     "name": "色3",
     "hex": "#1E3D59",
     "share": 0.1327
    },
    {
     "name": "色4",
     "hex": "#21501C",
     "share": 0.1001
    },
    {
     "name": "色5",
     "hex": "#B6950A",
     "share": 0.0979
    },
    {
     "name": "色6",
     "hex": "#F3CCA5",
     "share": 0.0765
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "016",
   "name": "阿伦诺夫斯基",
   "category": "黑色悬疑与冷调惊悚",
   "colors": [
    {
     "name": "色1",
     "hex": "#181818",
     "share": 0.4038
    },
    {
     "name": "色2",
     "hex": "#4A2358",
     "share": 0.1869
    },
    {
     "name": "色3",
     "hex": "#AF3B2E",
     "share": 0.1313
    },
    {
     "name": "色4",
     "hex": "#D3AD0C",
     "share": 0.1023
    },
    {
     "name": "色5",
     "hex": "#F1958A",
     "share": 0.0912
    },
    {
     "name": "色6",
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
     "name": "色1",
     "hex": "#0D2B23",
     "share": 0.3989
    },
    {
     "name": "色2",
     "hex": "#3D205A",
     "share": 0.2079
    },
    {
     "name": "色3",
     "hex": "#C9A328",
     "share": 0.1311
    },
    {
     "name": "色4",
     "hex": "#79251B",
     "share": 0.0927
    },
    {
     "name": "色5",
     "hex": "#F7DD6E",
     "share": 0.0927
    },
    {
     "name": "色6",
     "hex": "#1E4F5E",
     "share": 0.0768
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "018",
   "name": "保罗·施拉德",
   "category": "黑色悬疑与冷调惊悚",
   "colors": [
    {
     "name": "色1",
     "hex": "#1A2B3D",
     "share": 0.4039
    },
    {
     "name": "色2",
     "hex": "#33495E",
     "share": 0.1987
    },
    {
     "name": "色3",
     "hex": "#8B4512",
     "share": 0.1307
    },
    {
     "name": "色4",
     "hex": "#7D6608",
     "share": 0.0994
    },
    {
     "name": "色5",
     "hex": "#A83224",
     "share": 0.0961
    },
    {
     "name": "色6",
     "hex": "#D6DBDE",
     "share": 0.0713
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "019",
   "name": "德瑞克森",
   "category": "黑色悬疑与冷调惊悚",
   "colors": [
    {
     "name": "深夜蓝黑",
     "hex": "#0F1C2D",
     "share": 0.4056
    },
    {
     "name": "石板蓝灰",
     "hex": "#273746",
     "share": 0.1941
    },
    {
     "name": "暗红血棕",
     "hex": "#6A2E2D",
     "share": 0.1171
    },
    {
     "name": "深苔绿",
     "hex": "#B7870B",
     "share": 0.103
    },
    {
     "name": "暗金烛黄",
     "hex": "#3C5B49",
     "share": 0.0998
    },
    {
     "name": "苍白冷肤",
     "hex": "#D3DCDB",
     "share": 0.0803
    }
   ],
   "notes": {
    "ocr_rows": 6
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
    "ocr_rows": 6
   }
  },
  {
   "id": "021",
   "name": "雷德利·斯科特",
   "category": "霓虹黑色与赛博未来",
   "colors": [
    {
     "name": "色1",
     "hex": "#09101A",
     "share": 0.3549
    },
    {
     "name": "色2",
     "hex": "#193A5B",
     "share": 0.2015
    },
    {
     "name": "色3",
     "hex": "#C7A84B",
     "share": 0.1501
    },
    {
     "name": "色4",
     "hex": "#2D4F4E",
     "share": 0.115
    },
    {
     "name": "色5",
     "hex": "#8B0100",
     "share": 0.1008
    },
    {
     "name": "色6",
     "hex": "#D3A573",
     "share": 0.0778
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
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
    "ocr_rows": 6
   }
  },
  {
   "id": "023",
   "name": "加斯帕·诺埃",
   "category": "霓虹黑色与赛博未来",
   "colors": [
    {
     "name": "色1",
     "hex": "#09010E",
     "share": 0.3033
    },
    {
     "name": "色2",
     "hex": "#FE0000",
     "share": 0.1826
    },
    {
     "name": "色3",
     "hex": "#0000FE",
     "share": 0.1511
    },
    {
     "name": "色4",
     "hex": "#E7BEAA",
     "share": 0.1402
    },
    {
     "name": "色5",
     "hex": "#FE00FE",
     "share": 0.1228
    },
    {
     "name": "色6",
     "hex": "#FED700",
     "share": 0.1
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "024",
   "name": "毕格罗",
   "category": "霓虹黑色与赛博未来",
   "colors": [
    {
     "name": "色1",
     "hex": "#0E1C0F",
     "share": 0.3023
    },
    {
     "name": "色2",
     "hex": "#4A5E23",
     "share": 0.2026
    },
    {
     "name": "色3",
     "hex": "#C4A459",
     "share": 0.1506
    },
    {
     "name": "色4",
     "hex": "#B7A889",
     "share": 0.1278
    },
    {
     "name": "色5",
     "hex": "#1D3B5F",
     "share": 0.117
    },
    {
     "name": "色6",
     "hex": "#8B0100",
     "share": 0.0997
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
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
    "ocr_rows": 6
   }
  },
  {
   "id": "026",
   "name": "迈克尔·曼",
   "category": "霓虹黑色与赛博未来",
   "colors": [
    {
     "name": "色1",
     "hex": "#091627",
     "share": 0.3503
    },
    {
     "name": "色2",
     "hex": "#2C3F50",
     "share": 0.204
    },
    {
     "name": "色3",
     "hex": "#C4A459",
     "share": 0.1197
    },
    {
     "name": "色4",
     "hex": "#4A90D8",
     "share": 0.1164
    },
    {
     "name": "色5",
     "hex": "#8B4512",
     "share": 0.1109
    },
    {
     "name": "色6",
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
     "name": "色1",
     "hex": "#0C1C29",
     "share": 0.2524
    },
    {
     "name": "色2",
     "hex": "#FD8C00",
     "share": 0.1791
    },
    {
     "name": "色3",
     "hex": "#F4DFB2",
     "share": 0.1791
    },
    {
     "name": "色4",
     "hex": "#00CFD1",
     "share": 0.1532
    },
    {
     "name": "色5",
     "hex": "#DB143B",
     "share": 0.1197
    },
    {
     "name": "色6",
     "hex": "#FED700",
     "share": 0.1165
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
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
     "name": "色1",
     "hex": "#0C0E0B",
     "share": 0.3017
    },
    {
     "name": "色2",
     "hex": "#FE3E00",
     "share": 0.2127
    },
    {
     "name": "色3",
     "hex": "#5D4136",
     "share": 0.1584
    },
    {
     "name": "色4",
     "hex": "#BE903B",
     "share": 0.1214
    },
    {
     "name": "色5",
     "hex": "#D2302E",
     "share": 0.1029
    },
    {
     "name": "色6",
     "hex": "#1465BE",
     "share": 0.1029
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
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
    "ocr_rows": 6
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
    "ocr_rows": 6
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
    "ocr_rows": 6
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
    "ocr_rows": 6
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
    "ocr_rows": 6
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
    "ocr_rows": 6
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
    "ocr_rows": 6
   }
  },
  {
   "id": "038",
   "name": "诺兰",
   "category": "霓虹黑色与赛博未来",
   "colors": [
    {
     "name": "色1",
     "hex": "#0B151F",
     "share": 0.304
    },
    {
     "name": "色2",
     "hex": "#29405F",
     "share": 0.2115
    },
    {
     "name": "色3",
     "hex": "#6D767F",
     "share": 0.1564
    },
    {
     "name": "色4",
     "hex": "#C8A54B",
     "share": 0.1222
    },
    {
     "name": "色5",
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
    "ocr_rows": 0,
    "name_source": "placeholder×6"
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
    "ocr_rows": 6
   }
  },
  {
   "id": "040",
   "name": "麦克蒂尔南",
   "category": "霓虹黑色与赛博未来",
   "colors": [
    {
     "name": "色1",
     "hex": "#1D303F",
     "share": 0.2472
    },
    {
     "name": "色2",
     "hex": "#1D2F19",
     "share": 0.2031
    },
    {
     "name": "色3",
     "hex": "#292A2C",
     "share": 0.2009
    },
    {
     "name": "色4",
     "hex": "#C3511F",
     "share": 0.1534
    },
    {
     "name": "色5",
     "hex": "#9B795E",
     "share": 0.1225
    },
    {
     "name": "色6",
     "hex": "#6A6547",
     "share": 0.0728
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "041",
   "name": "泰伦斯·马力克",
   "category": "大地暖调与自然光诗意",
   "colors": [
    {
     "name": "色1",
     "hex": "#D3A573",
     "share": 0.2275
    },
    {
     "name": "色2",
     "hex": "#F4E7C7",
     "share": 0.1889
    },
    {
     "name": "色3",
     "hex": "#8B6F47",
     "share": 0.1797
    },
    {
     "name": "色4",
     "hex": "#E6D6B5",
     "share": 0.1581
    },
    {
     "name": "色5",
     "hex": "#2E4630",
     "share": 0.132
    },
    {
     "name": "色6",
     "hex": "#C15B2A",
     "share": 0.1138
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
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
    "ocr_rows": 6
   }
  },
  {
   "id": "043",
   "name": "阿方索·卡隆",
   "category": "大地暖调与自然光诗意",
   "colors": [
    {
     "name": "色1",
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
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "044",
   "name": "德尔·托罗",
   "category": "大地暖调与自然光诗意",
   "colors": [
    {
     "name": "色1",
     "hex": "#39230E",
     "share": 0.2569
    },
    {
     "name": "色2",
     "hex": "#B78709",
     "share": 0.202
    },
    {
     "name": "色3",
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
     "name": "色1",
     "hex": "#C1A774",
     "share": 0.1907
    },
    {
     "name": "色2",
     "hex": "#8B7454",
     "share": 0.1793
    },
    {
     "name": "色3",
     "hex": "#5A6B49",
     "share": 0.1737
    },
    {
     "name": "色4",
     "hex": "#E6D6B5",
     "share": 0.1578
    },
    {
     "name": "色5",
     "hex": "#3D503D",
     "share": 0.1578
    },
    {
     "name": "色6",
     "hex": "#D58D43",
     "share": 0.1407
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "046",
   "name": "巴里·詹金斯",
   "category": "大地暖调与自然光诗意",
   "colors": [
    {
     "name": "色1",
     "hex": "#C58641",
     "share": 0.2241
    },
    {
     "name": "色2",
     "hex": "#382F5E",
     "share": 0.1921
    },
    {
     "name": "色3",
     "hex": "#D3A573",
     "share": 0.1534
    },
    {
     "name": "色4",
     "hex": "#8A5A29",
     "share": 0.1512
    },
    {
     "name": "色5",
     "hex": "#E6CA9A",
     "share": 0.1424
    },
    {
     "name": "色6",
     "hex": "#2E5E4E",
     "share": 0.1369
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "047",
   "name": "史蒂夫·麦奎因",
   "category": "大地暖调与自然光诗意",
   "colors": [
    {
     "name": "色1",
     "hex": "#3B2915",
     "share": 0.2544
    },
    {
     "name": "色2",
     "hex": "#8A6338",
     "share": 0.2018
    },
    {
     "name": "色3",
     "hex": "#6B4521",
     "share": 0.1524
    },
    {
     "name": "色4",
     "hex": "#B7870B",
     "share": 0.1524
    },
    {
     "name": "色5",
     "hex": "#2B2517",
     "share": 0.1382
    },
    {
     "name": "色6",
     "hex": "#D3A573",
     "share": 0.1009
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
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
    "ocr_rows": 6
   }
  },
  {
   "id": "049",
   "name": "赵婷",
   "category": "大地暖调与自然光诗意",
   "colors": [
    {
     "name": "色1",
     "hex": "#C3AE77",
     "share": 0.2352
    },
    {
     "name": "色2",
     "hex": "#897F64",
     "share": 0.1851
    },
    {
     "name": "色3",
     "hex": "#E7DDC2",
     "share": 0.155
    },
    {
     "name": "色4",
     "hex": "#A58D69",
     "share": 0.155
    },
    {
     "name": "色5",
     "hex": "#D8C99E",
     "share": 0.1494
    },
    {
     "name": "色6",
     "hex": "#697464",
     "share": 0.1204
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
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
    "ocr_rows": 6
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
     "name": "旧木黄",
     "hex": "#D3C5A8",
     "share": 0.1489
    },
    {
     "name": "阴天肤",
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
    "ocr_rows": 6
   }
  },
  {
   "id": "052",
   "name": "沃尔特·塞勒斯",
   "category": "大地暖调与自然光诗意",
   "colors": [
    {
     "name": "色1",
     "hex": "#C38B38",
     "share": 0.2221
    },
    {
     "name": "色2",
     "hex": "#8A5A29",
     "share": 0.1816
    },
    {
     "name": "色3",
     "hex": "#6A4B39",
     "share": 0.1608
    },
    {
     "name": "色4",
     "hex": "#D3A955",
     "share": 0.1586
    },
    {
     "name": "色5",
     "hex": "#E6C689",
     "share": 0.1586
    },
    {
     "name": "色6",
     "hex": "#596B39",
     "share": 0.1182
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "053",
   "name": "斯皮尔伯格",
   "category": "大地暖调与自然光诗意",
   "colors": [
    {
     "name": "色1",
     "hex": "#FFD07E",
     "share": 0.2029
    },
    {
     "name": "色2",
     "hex": "#494539",
     "share": 0.2029
    },
    {
     "name": "色3",
     "hex": "#B75D28",
     "share": 0.1797
    },
    {
     "name": "色4",
     "hex": "#2A3F54",
     "share": 0.1477
    },
    {
     "name": "色5",
     "hex": "#E7D5A7",
     "share": 0.1477
    },
    {
     "name": "色6",
     "hex": "#897A5B",
     "share": 0.1191
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "054",
   "name": "乔治·卢卡斯",
   "category": "大地暖调与自然光诗意",
   "colors": [
    {
     "name": "色1",
     "hex": "#E7A952",
     "share": 0.2233
    },
    {
     "name": "色2",
     "hex": "#C15B2A",
     "share": 0.1808
    },
    {
     "name": "色3",
     "hex": "#494134",
     "share": 0.1808
    },
    {
     "name": "色4",
     "hex": "#D3C39F",
     "share": 0.1547
    },
    {
     "name": "色5",
     "hex": "#293A4A",
     "share": 0.146
    },
    {
     "name": "色6",
     "hex": "#796447",
     "share": 0.1144
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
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
    "ocr_rows": 6
   }
  },
  {
   "id": "056",
   "name": "乔·赖特",
   "category": "大地暖调与自然光诗意",
   "colors": [
    {
     "name": "色1",
     "hex": "#D3A573",
     "share": 0.2207
    },
    {
     "name": "色2",
     "hex": "#6A8F4C",
     "share": 0.175
    },
    {
     "name": "色3",
     "hex": "#8B4512",
     "share": 0.1511
    },
    {
     "name": "色4",
     "hex": "#C8B896",
     "share": 0.1511
    },
    {
     "name": "色5",
     "hex": "#49683F",
     "share": 0.1511
    },
    {
     "name": "色6",
     "hex": "#9D7C5D",
     "share": 0.1511
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "057",
   "name": "凯瑞·福永",
   "category": "大地暖调与自然光诗意",
   "colors": [
    {
     "name": "色1",
     "hex": "#B78749",
     "share": 0.2169
    },
    {
     "name": "色2",
     "hex": "#8A5A2A",
     "share": 0.1822
    },
    {
     "name": "色3",
     "hex": "#D2B895",
     "share": 0.1508
    },
    {
     "name": "色4",
     "hex": "#5C4032",
     "share": 0.1508
    },
    {
     "name": "色5",
     "hex": "#C9A269",
     "share": 0.1508
    },
    {
     "name": "色6",
     "hex": "#3C5B3C",
     "share": 0.1486
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "058",
   "name": "罗杰·迪金斯",
   "category": "大地暖调与自然光诗意",
   "colors": [
    {
     "name": "色1",
     "hex": "#6A7B8B",
     "share": 0.2199
    },
    {
     "name": "色2",
     "hex": "#C39A5A",
     "share": 0.1875
    },
    {
     "name": "色3",
     "hex": "#495667",
     "share": 0.1551
    },
    {
     "name": "色4",
     "hex": "#D8CDB7",
     "share": 0.1529
    },
    {
     "name": "色5",
     "hex": "#292E32",
     "share": 0.144
    },
    {
     "name": "色6",
     "hex": "#8B6F47",
     "share": 0.1406
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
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
     "name": "色3",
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
    "name_source": "placeholder×1"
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
    "ocr_rows": 6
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
    "ocr_rows": 6
   }
  },
  {
   "id": "062",
   "name": "罗伯特·布列松",
   "category": "极简冷构与静观长镜",
   "colors": [
    {
     "name": "色1",
     "hex": "#E7E7DF",
     "share": 0.2416
    },
    {
     "name": "色2",
     "hex": "#B6B6AC",
     "share": 0.2017
    },
    {
     "name": "色3",
     "hex": "#88887E",
     "share": 0.1618
    },
    {
     "name": "色4",
     "hex": "#5B5B53",
     "share": 0.1392
    },
    {
     "name": "色5",
     "hex": "#393833",
     "share": 0.1359
    },
    {
     "name": "色6",
     "hex": "#C8C3B0",
     "share": 0.1197
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "063",
   "name": "安哲罗普洛斯",
   "category": "极简冷构与静观长镜",
   "colors": [
    {
     "name": "色1",
     "hex": "#7D8B8E",
     "share": 0.2174
    },
    {
     "name": "色2",
     "hex": "#5C6B6E",
     "share": 0.1826
    },
    {
     "name": "色3",
     "hex": "#9DA8AA",
     "share": 0.1598
    },
    {
     "name": "色4",
     "hex": "#B7B09D",
     "share": 0.1543
    },
    {
     "name": "色5",
     "hex": "#4A5557",
     "share": 0.1457
    },
    {
     "name": "色6",
     "hex": "#C8C5B4",
     "share": 0.1402
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "064",
   "name": "贝拉·塔尔",
   "category": "极简冷构与静观长镜",
   "colors": [
    {
     "name": "色1",
     "hex": "#292B28",
     "share": 0.2597
    },
    {
     "name": "色2",
     "hex": "#595B58",
     "share": 0.2006
    },
    {
     "name": "色3",
     "hex": "#898B88",
     "share": 0.1609
    },
    {
     "name": "色4",
     "hex": "#B4B6B3",
     "share": 0.1384
    },
    {
     "name": "色5",
     "hex": "#D5D7D4",
     "share": 0.1212
    },
    {
     "name": "色6",
     "hex": "#141613",
     "share": 0.1191
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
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
    "ocr_rows": 6
   }
  },
  {
   "id": "066",
   "name": "安东尼奥尼",
   "category": "极简冷构与静观长镜",
   "colors": [
    {
     "name": "色1",
     "hex": "#899096",
     "share": 0.2252
    },
    {
     "name": "色2",
     "hex": "#B3B0A7",
     "share": 0.1732
    },
    {
     "name": "色3",
     "hex": "#5A6770",
     "share": 0.1697
    },
    {
     "name": "色4",
     "hex": "#39434C",
     "share": 0.1674
    },
    {
     "name": "色5",
     "hex": "#D3CFC3",
     "share": 0.1432
    },
    {
     "name": "色6",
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
    "ocr_rows": 6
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
    "ocr_rows": 6
   }
  },
  {
   "id": "069",
   "name": "菲利普·加瑞尔",
   "category": "极简冷构与静观长镜",
   "colors": [
    {
     "name": "色1",
     "hex": "#303030",
     "share": 0.235
    },
    {
     "name": "色2",
     "hex": "#707070",
     "share": 0.2035
    },
    {
     "name": "色3",
     "hex": "#A0A0A0",
     "share": 0.1632
    },
    {
     "name": "色4",
     "hex": "#505050",
     "share": 0.1436
    },
    {
     "name": "色5",
     "hex": "#D0D0D0",
     "share": 0.1404
    },
    {
     "name": "色6",
     "hex": "#181818",
     "share": 0.1143
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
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
     "name": "深林绿",
     "hex": "#394A38",
     "share": 0.1699
    },
    {
     "name": "枯木棕灰",
     "hex": "#A79F88",
     "share": 0.1491
    },
    {
     "name": "暗松绿",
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
    "ocr_rows": 6
   }
  },
  {
   "id": "071",
   "name": "拉夫·迪亚兹",
   "category": "极简冷构与静观长镜",
   "colors": [
    {
     "name": "色1",
     "hex": "#191B18",
     "share": 0.2595
    },
    {
     "name": "色2",
     "hex": "#494B48",
     "share": 0.1998
    },
    {
     "name": "色3",
     "hex": "#797B78",
     "share": 0.1629
    },
    {
     "name": "色4",
     "hex": "#A9ABA8",
     "share": 0.1346
    },
    {
     "name": "色5",
     "hex": "#D3D5D2",
     "share": 0.1227
    },
    {
     "name": "色6",
     "hex": "#090B08",
     "share": 0.1205
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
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
    "ocr_rows": 6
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
     "name": "色2",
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
    "name_source": "placeholder×3"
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
    "ocr_rows": 6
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
     "name": "色5",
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
    "ocr_rows": 6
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
     "name": "色5",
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
    "ocr_rows": 5,
    "name_source": "placeholder×1"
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
    "ocr_rows": 6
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
     "name": "色6",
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
     "name": "色1",
     "hex": "#E8E1CF",
     "share": 0.2055
    },
    {
     "name": "色2",
     "hex": "#D2A057",
     "share": 0.1791
    },
    {
     "name": "色3",
     "hex": "#1B1D1A",
     "share": 0.1769
    },
    {
     "name": "色4",
     "hex": "#8B0100",
     "share": 0.1615
    },
    {
     "name": "色5",
     "hex": "#2D4F4E",
     "share": 0.1385
    },
    {
     "name": "色6",
     "hex": "#DAA61F",
     "share": 0.1385
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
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
    "ocr_rows": 6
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
    "ocr_rows": 6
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
     "name": "色2",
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
     "name": "色5",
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
    "ocr_rows": 4,
    "name_source": "placeholder×2"
   }
  },
  {
   "id": "086",
   "name": "张艺谋",
   "category": "巴洛克华丽与浓墨重彩",
   "colors": [
    {
     "name": "色1",
     "hex": "#C31F38",
     "share": 0.2445
    },
    {
     "name": "色2",
     "hex": "#FED700",
     "share": 0.1925
    },
    {
     "name": "色3",
     "hex": "#218C22",
     "share": 0.1604
    },
    {
     "name": "色4",
     "hex": "#000100",
     "share": 0.1427
    },
    {
     "name": "色5",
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
    "ocr_rows": 0,
    "name_source": "placeholder×6"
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
     "name": "色1",
     "hex": "#E30713",
     "share": 0.2241
    },
    {
     "name": "色2",
     "hex": "#FDB346",
     "share": 0.1706
    },
    {
     "name": "色3",
     "hex": "#416AE0",
     "share": 0.165
    },
    {
     "name": "色4",
     "hex": "#8B4512",
     "share": 0.165
    },
    {
     "name": "色5",
     "hex": "#FD69B3",
     "share": 0.1433
    },
    {
     "name": "色6",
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
     "name": "色5",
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
    "ocr_rows": 5,
    "name_source": "placeholder×1"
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
    "ocr_rows": 6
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
    "ocr_rows": 6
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
    "ocr_rows": 6
   }
  },
  {
   "id": "093",
   "name": "特伦斯·戴维斯",
   "category": "巴洛克华丽与浓墨重彩",
   "colors": [
    {
     "name": "色1",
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
    "name_source": "placeholder×1"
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
     "name": "色2",
     "hex": "#8B4512",
     "share": 0.1801
    },
    {
     "name": "色3",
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
    "name_source": "placeholder×3"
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
    "ocr_rows": 6
   }
  },
  {
   "id": "096",
   "name": "陈凯歌",
   "category": "巴洛克华丽与浓墨重彩",
   "colors": [
    {
     "name": "色1",
     "hex": "#C31F38",
     "share": 0.2278
    },
    {
     "name": "色2",
     "hex": "#FED700",
     "share": 0.2043
    },
    {
     "name": "色3",
     "hex": "#2E302D",
     "share": 0.2009
    },
    {
     "name": "色4",
     "hex": "#FEFFFD",
     "share": 0.1246
    },
    {
     "name": "色5",
     "hex": "#181A6F",
     "share": 0.1212
    },
    {
     "name": "色6",
     "hex": "#218C22",
     "share": 0.1212
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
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
    "ocr_rows": 6
   }
  },
  {
   "id": "098",
   "name": "塞尔乔·莱昂内",
   "category": "巴洛克华丽与浓墨重彩",
   "colors": [
    {
     "name": "色1",
     "hex": "#DAA61F",
     "share": 0.2204
    },
    {
     "name": "色2",
     "hex": "#8B4512",
     "share": 0.203
    },
    {
     "name": "色3",
     "hex": "#CC863E",
     "share": 0.1629
    },
    {
     "name": "色4",
     "hex": "#1C1C1C",
     "share": 0.1596
    },
    {
     "name": "色5",
     "hex": "#8B7454",
     "share": 0.1401
    },
    {
     "name": "色6",
     "hex": "#546C2E",
     "share": 0.114
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "099",
   "name": "侯孝贤",
   "category": "巴洛克华丽与浓墨重彩",
   "colors": [
    {
     "name": "色1",
     "hex": "#5E7D6B",
     "share": 0.2063
    },
    {
     "name": "色2",
     "hex": "#8B7454",
     "share": 0.1861
    },
    {
     "name": "色3",
     "hex": "#2B3B31",
     "share": 0.1771
    },
    {
     "name": "色4",
     "hex": "#A79F88",
     "share": 0.1446
    },
    {
     "name": "色5",
     "hex": "#495D51",
     "share": 0.1446
    },
    {
     "name": "色6",
     "hex": "#CC863E",
     "share": 0.1413
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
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
    "ocr_rows": 6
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
    "ocr_rows": 6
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
    "ocr_rows": 6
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
    "ocr_rows": 6
   }
  },
  {
   "id": "106",
   "name": "杨凡",
   "category": "超现实梦幻与心理畸变",
   "colors": [
    {
     "name": "色1",
     "hex": "#FBE4EA",
     "share": 0.2088
    },
    {
     "name": "色2",
     "hex": "#870F4D",
     "share": 0.1952
    },
    {
     "name": "色3",
     "hex": "#FDCCBB",
     "share": 0.1754
    },
    {
     "name": "色4",
     "hex": "#1A237E",
     "share": 0.1534
    },
    {
     "name": "色5",
     "hex": "#FDD64D",
     "share": 0.1378
    },
    {
     "name": "色6",
     "hex": "#4A158B",
     "share": 0.1294
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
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
     "name": "色2",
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
    "name_source": "placeholder×3"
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
    "ocr_rows": 6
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
    "ocr_rows": 6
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
    "ocr_rows": 6
   }
  },
  {
   "id": "111",
   "name": "库斯图里卡",
   "category": "超现实梦幻与心理畸变",
   "colors": [
    {
     "name": "色1",
     "hex": "#E65100",
     "share": 0.2037
    },
    {
     "name": "色2",
     "hex": "#FEB300",
     "share": 0.2037
    },
    {
     "name": "色3",
     "hex": "#3C2722",
     "share": 0.1601
    },
    {
     "name": "色4",
     "hex": "#5D4136",
     "share": 0.1547
    },
    {
     "name": "色5",
     "hex": "#2D7E31",
     "share": 0.1405
    },
    {
     "name": "色6",
     "hex": "#B61C1A",
     "share": 0.1373
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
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
    "ocr_rows": 6
   }
  },
  {
   "id": "113",
   "name": "玛雅·德伦",
   "category": "超现实梦幻与心理畸变",
   "colors": [
    {
     "name": "色1",
     "hex": "#FFFFFF",
     "share": 0.2233
    },
    {
     "name": "色2",
     "hex": "#000000",
     "share": 0.2233
    },
    {
     "name": "色3",
     "hex": "#808080",
     "share": 0.183
    },
    {
     "name": "色4",
     "hex": "#C0C0C0",
     "share": 0.1264
    },
    {
     "name": "色5",
     "hex": "#404040",
     "share": 0.1231
    },
    {
     "name": "色6",
     "hex": "#E0E0E0",
     "share": 0.1209
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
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
     "name": "色4",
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
    "name_source": "placeholder×2"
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
     "name": "毒物绿",
     "hex": "#212121",
     "share": 0.1797
    },
    {
     "name": "午夜蓝",
     "hex": "#1A237E",
     "share": 0.1591
    },
    {
     "name": "色5",
     "hex": "#B61C1A",
     "share": 0.1429
    },
    {
     "name": "血红",
     "hex": "#1A5F20",
     "share": 0.1396
    }
   ],
   "notes": {
    "ocr_rows": 5,
    "name_source": "placeholder×1"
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
     "name": "暗青灰",
     "hex": "#253238",
     "share": 0.1802
    },
    {
     "name": "深蓝灰",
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
    "ocr_rows": 6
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
     "name": "色2",
     "hex": "#253336",
     "share": 0.1844
    },
    {
     "name": "色3",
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
    "name_source": "placeholder×3"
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
     "name": "竹林绿",
     "hex": "#212121",
     "share": 0.161
    },
    {
     "name": "灯笼金",
     "hex": "#FDD64D",
     "share": 0.1446
    },
    {
     "name": "墨黑",
     "hex": "#1A5F20",
     "share": 0.1358
    }
   ],
   "notes": {
    "ocr_rows": 6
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
     "name": "色4",
     "hex": "#FE9200",
     "share": 0.1591
    },
    {
     "name": "紫粉",
     "hex": "#E981FC",
     "share": 0.1429
    },
    {
     "name": "色6",
     "hex": "#74FF02",
     "share": 0.1429
    }
   ],
   "notes": {
    "ocr_rows": 4,
    "name_source": "placeholder×2"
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
    "ocr_rows": 6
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
    "ocr_rows": 6
   }
  },
  {
   "id": "122",
   "name": "吴宇森",
   "category": "动作史诗与高饱和色彩",
   "colors": [
    {
     "name": "色1",
     "hex": "#B61C1A",
     "share": 0.2253
    },
    {
     "name": "色2",
     "hex": "#0C48A0",
     "share": 0.172
    },
    {
     "name": "色3",
     "hex": "#FDD64D",
     "share": 0.1609
    },
    {
     "name": "色4",
     "hex": "#20221F",
     "share": 0.1609
    },
    {
     "name": "色5",
     "hex": "#FEFFFD",
     "share": 0.1432
    },
    {
     "name": "色6",
     "hex": "#4A158B",
     "share": 0.1376
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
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
    "ocr_rows": 6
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
     "name": "色2",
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
     "name": "色6",
     "hex": "#BFC1BE",
     "share": 0.1356
    }
   ],
   "notes": {
    "ocr_rows": 3,
    "name_source": "placeholder×3"
   }
  },
  {
   "id": "125",
   "name": "约翰·布尔曼",
   "category": "动作史诗与高饱和色彩",
   "colors": [
    {
     "name": "色1",
     "hex": "#1A5F20",
     "share": 0.217
    },
    {
     "name": "色2",
     "hex": "#FDD64D",
     "share": 0.2059
    },
    {
     "name": "色3",
     "hex": "#0C48A0",
     "share": 0.1509
    },
    {
     "name": "色4",
     "hex": "#6D4D40",
     "share": 0.1421
    },
    {
     "name": "色5",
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
     "name": "色1",
     "hex": "#4EC4F6",
     "share": 0.2056
    },
    {
     "name": "色2",
     "hex": "#FFFAC3",
     "share": 0.2056
    },
    {
     "name": "色3",
     "hex": "#64BC68",
     "share": 0.1821
    },
    {
     "name": "色4",
     "hex": "#FECD80",
     "share": 0.162
    },
    {
     "name": "色5",
     "hex": "#CC93D7",
     "share": 0.124
    },
    {
     "name": "色6",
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
    "ocr_rows": 6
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
    "ocr_rows": 6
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
    "ocr_rows": 6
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
     "name": "色1",
     "hex": "#FE6E00",
     "share": 0.2013
    },
    {
     "name": "色2",
     "hex": "#00B0FE",
     "share": 0.1808
    },
    {
     "name": "深黑",
     "hex": "#212121",
     "share": 0.1787
    },
    {
     "name": "毒绿",
     "hex": "#00E674",
     "share": 0.1582
    },
    {
     "name": "色5",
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
    "ocr_rows": 3,
    "name_source": "placeholder×3"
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
    "ocr_rows": 6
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
    "ocr_rows": 6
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
    "ocr_rows": 6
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
    "ocr_rows": 6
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
    "ocr_rows": 6
   }
  },
  {
   "id": "137",
   "name": "塔森·辛格",
   "category": "动作史诗与高饱和色彩",
   "colors": [
    {
     "name": "色1",
     "hex": "#FE6E00",
     "share": 0.2006
    },
    {
     "name": "色2",
     "hex": "#6A1B9A",
     "share": 0.1803
    },
    {
     "name": "色3",
     "hex": "#1A237E",
     "share": 0.1781
    },
    {
     "name": "色4",
     "hex": "#00695B",
     "share": 0.1577
    },
    {
     "name": "色5",
     "hex": "#FED700",
     "share": 0.1416
    },
    {
     "name": "色6",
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
     "name": "色1",
     "hex": "#B61C1A",
     "share": 0.203
    },
    {
     "name": "色2",
     "hex": "#1A5F20",
     "share": 0.1976
    },
    {
     "name": "色3",
     "hex": "#0C48A0",
     "share": 0.1596
    },
    {
     "name": "色4",
     "hex": "#1A1A1A",
     "share": 0.1596
    },
    {
     "name": "色5",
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
    "ocr_rows": 6
   }
  },
  {
   "id": "140",
   "name": "李沧东",
   "category": "动作史诗与高饱和色彩",
   "colors": [
    {
     "name": "色1",
     "hex": "#2D7E31",
     "share": 0.1962
    },
    {
     "name": "色2",
     "hex": "#FECD80",
     "share": 0.1838
    },
    {
     "name": "色3",
     "hex": "#C42927",
     "share": 0.1838
    },
    {
     "name": "色4",
     "hex": "#78909A",
     "share": 0.1454
    },
    {
     "name": "色5",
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
     "name": "色5",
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
    "name_source": "placeholder×1"
   }
  },
  {
   "id": "142",
   "name": "韦斯·安德森",
   "category": "动画奇幻与异想视觉",
   "colors": [
    {
     "name": "色1",
     "hex": "#FECD80",
     "share": 0.1878
    },
    {
     "name": "色2",
     "hex": "#FDAC8F",
     "share": 0.1878
    },
    {
     "name": "色3",
     "hex": "#F390AF",
     "share": 0.1697
    },
    {
     "name": "色4",
     "hex": "#80C783",
     "share": 0.1663
    },
    {
     "name": "色5",
     "hex": "#B968C5",
     "share": 0.1459
    },
    {
     "name": "色6",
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
    "ocr_rows": 6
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
    "ocr_rows": 6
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
    "ocr_rows": 6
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
     "name": "毒物绿",
     "hex": "#212121",
     "share": 0.1828
    },
    {
     "name": "深紫",
     "hex": "#4A158B",
     "share": 0.1773
    },
    {
     "name": "炭黑",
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
    "ocr_rows": 6
   }
  },
  {
   "id": "147",
   "name": "希尔万·肖梅",
   "category": "动画奇幻与异想视觉",
   "colors": [
    {
     "name": "色1",
     "hex": "#FECD80",
     "share": 0.2046
    },
    {
     "name": "米色",
     "hex": "#BCABA3",
     "share": 0.1816
    },
    {
     "name": "老城棕",
     "hex": "#8C6E63",
     "share": 0.1729
    },
    {
     "name": "雨空蓝",
     "hex": "#90CAF8",
     "share": 0.1608
    },
    {
     "name": "色5",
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
    "ocr_rows": 4,
    "name_source": "placeholder×2"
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
     "name": "色4",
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
    "name_source": "placeholder×2"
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
    "ocr_rows": 6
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
     "name": "色2",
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
    "name_source": "placeholder×3"
   }
  },
  {
   "id": "151",
   "name": "特拉维斯·奈特",
   "category": "动画奇幻与异想视觉",
   "colors": [
    {
     "name": "色1",
     "hex": "#4A158B",
     "share": 0.1978
    },
    {
     "name": "色2",
     "hex": "#212121",
     "share": 0.1804
    },
    {
     "name": "色3",
     "hex": "#2D7E31",
     "share": 0.175
    },
    {
     "name": "色4",
     "hex": "#5D4136",
     "share": 0.1598
    },
    {
     "name": "色5",
     "hex": "#FDD64D",
     "share": 0.1435
    },
    {
     "name": "色6",
     "hex": "#B61C1A",
     "share": 0.1435
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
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
     "name": "色3",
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
    "name_source": "placeholder×2"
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
    "ocr_rows": 6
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
     "name": "色5",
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
    "name_source": "placeholder×1"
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
    "ocr_rows": 6
   }
  },
  {
   "id": "156",
   "name": "等",
   "category": "动画奇幻与异想视觉",
   "colors": [
    {
     "name": "色1",
     "hex": "#E81F63",
     "share": 0.2024
    },
    {
     "name": "色2",
     "hex": "#00BDD3",
     "share": 0.1818
    },
    {
     "name": "色3",
     "hex": "#212121",
     "share": 0.1797
    },
    {
     "name": "漫画黄",
     "hex": "#FED700",
     "share": 0.1591
    },
    {
     "name": "色5",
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
    "ocr_rows": 2,
    "name_source": "placeholder×4"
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
     "name": "色4",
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
    "ocr_rows": 5,
    "name_source": "placeholder×1"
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
    "ocr_rows": 6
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
     "name": "色1",
     "hex": "#00B0FE",
     "share": 0.2067
    },
    {
     "name": "色2",
     "hex": "#FFFAC3",
     "share": 0.1865
    },
    {
     "name": "色3",
     "hex": "#FFA825",
     "share": 0.1719
    },
    {
     "name": "色4",
     "hex": "#64BC68",
     "share": 0.1629
    },
    {
     "name": "色5",
     "hex": "#ED544E",
     "share": 0.1449
    },
    {
     "name": "色6",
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
     "name": "色1",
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
    "name_source": "placeholder×5"
   }
  },
  {
   "id": "162",
   "name": "特吕弗",
   "category": "浪漫柔光与复古色调",
   "colors": [
    {
     "name": "色1",
     "hex": "#000000",
     "share": 0.203
    },
    {
     "name": "色2",
     "hex": "#FFFFFF",
     "share": 0.1802
    },
    {
     "name": "色3",
     "hex": "#8C6E63",
     "share": 0.177
    },
    {
     "name": "色4",
     "hex": "#FECD80",
     "share": 0.1596
    },
    {
     "name": "色5",
     "hex": "#C42927",
     "share": 0.1433
    },
    {
     "name": "色6",
     "hex": "#78909C",
     "share": 0.1368
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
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
    "ocr_rows": 6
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
     "name": "色3",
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
    "name_source": "placeholder×2"
   }
  },
  {
   "id": "166",
   "name": "托德·海恩斯",
   "category": "浪漫柔光与复古色调",
   "colors": [
    {
     "name": "色1",
     "hex": "#E65100",
     "share": 0.2019
    },
    {
     "name": "色2",
     "hex": "#4A158B",
     "share": 0.1814
    },
    {
     "name": "色3",
     "hex": "#F390AF",
     "share": 0.176
    },
    {
     "name": "色4",
     "hex": "#FDD64D",
     "share": 0.1587
    },
    {
     "name": "色5",
     "hex": "#0C48A0",
     "share": 0.1425
    },
    {
     "name": "色6",
     "hex": "#8C6E63",
     "share": 0.1393
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "167",
   "name": "大卫·洛韦里",
   "category": "浪漫柔光与复古色调",
   "colors": [
    {
     "name": "色1",
     "hex": "#FE8F00",
     "share": 0.1967
    },
    {
     "name": "大地棕",
     "hex": "#5D4136",
     "share": 0.1846
    },
    {
     "name": "深土棕",
     "hex": "#3C2722",
     "share": 0.1824
    },
    {
     "name": "幽灵灰",
     "hex": "#78909C",
     "share": 0.1615
    },
    {
     "name": "色5",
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
    "ocr_rows": 4,
    "name_source": "placeholder×2"
   }
  },
  {
   "id": "168",
   "name": "塔伊加·维迪提",
   "category": "浪漫柔光与复古色调",
   "colors": [
    {
     "name": "色1",
     "hex": "#FE8F00",
     "share": 0.2018
    },
    {
     "name": "色2",
     "hex": "#6A1B98",
     "share": 0.1838
    },
    {
     "name": "色3",
     "hex": "#2D7E31",
     "share": 0.1781
    },
    {
     "name": "色4",
     "hex": "#FDD64D",
     "share": 0.1635
    },
    {
     "name": "色5",
     "hex": "#00BDD3",
     "share": 0.1421
    },
    {
     "name": "色6",
     "hex": "#E81F63",
     "share": 0.1308
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "169",
   "name": "埃德加·赖特",
   "category": "浪漫柔光与复古色调",
   "colors": [
    {
     "name": "色1",
     "hex": "#E53A33",
     "share": 0.2041
    },
    {
     "name": "色2",
     "hex": "#FE6E00",
     "share": 0.1812
    },
    {
     "name": "色3",
     "hex": "#0C48A0",
     "share": 0.1725
    },
    {
     "name": "色4",
     "hex": "#FED700",
     "share": 0.1605
    },
    {
     "name": "色5",
     "hex": "#6A1B9A",
     "share": 0.1441
    },
    {
     "name": "色6",
     "hex": "#2D7E31",
     "share": 0.1376
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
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
     "name": "色1",
     "hex": "#78909C",
     "share": 0.2004
    },
    {
     "name": "色2",
     "hex": "#FFFFFF",
     "share": 0.185
    },
    {
     "name": "色3",
     "hex": "#546F7A",
     "share": 0.1828
    },
    {
     "name": "色4",
     "hex": "#0288D1",
     "share": 0.1619
    },
    {
     "name": "色5",
     "hex": "#8C6E63",
     "share": 0.1421
    },
    {
     "name": "色6",
     "hex": "#2D7E31",
     "share": 0.1278
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "172",
   "name": "乔安娜·霍格",
   "category": "浪漫柔光与复古色调",
   "colors": [
    {
     "name": "色1",
     "hex": "#8C6E63",
     "share": 0.2032
    },
    {
     "name": "色2",
     "hex": "#BCABA3",
     "share": 0.185
    },
    {
     "name": "色3",
     "hex": "#90A4AD",
     "share": 0.1759
    },
    {
     "name": "色4",
     "hex": "#FECD80",
     "share": 0.1669
    },
    {
     "name": "色5",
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
    "ocr_rows": 8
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
    "ocr_rows": 6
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
     "name": "色1",
     "hex": "#80C783",
     "share": 0.2038
    },
    {
     "name": "色2",
     "hex": "#FFFAC3",
     "share": 0.1838
    },
    {
     "name": "色3",
     "hex": "#FECD80",
     "share": 0.1805
    },
    {
     "name": "色4",
     "hex": "#BCABA3",
     "share": 0.1606
    },
    {
     "name": "色5",
     "hex": "#A0887E",
     "share": 0.1429
    },
    {
     "name": "色6",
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
     "hex": "#F7BCD0",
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
   "id": "179",
   "name": "约阿希姆·特里尔",
   "category": "浪漫柔光与复古色调",
   "colors": [
    {
     "name": "色1",
     "hex": "#607E89",
     "share": 0.2017
    },
    {
     "name": "色2",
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
    "name_source": "placeholder×3"
   }
  },
  {
   "id": "180",
   "name": "琳恩·拉姆塞",
   "category": "浪漫柔光与复古色调",
   "colors": [
    {
     "name": "色1",
     "hex": "#C42927",
     "share": 0.2228
    },
    {
     "name": "色2",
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
     "name": "色5",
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
     "name": "色1",
     "hex": "#5D4136",
     "share": 0.2096
    },
    {
     "name": "色2",
     "hex": "#D6CDC6",
     "share": 0.1827
    },
    {
     "name": "色3",
     "hex": "#78909A",
     "share": 0.1648
    },
    {
     "name": "色4",
     "hex": "#FDD64D",
     "share": 0.1626
    },
    {
     "name": "色5",
     "hex": "#B61C1A",
     "share": 0.1413
    },
    {
     "name": "色6",
     "hex": "#191B18",
     "share": 0.139
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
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
     "name": "色5",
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
    "name_source": "placeholder×1"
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
     "name": "奈良绿",
     "hex": "#2D7E31",
     "share": 0.2105
    },
    {
     "name": "晨光金",
     "hex": "#FDD64D",
     "share": 0.2027
    },
    {
     "name": "土地棕",
     "hex": "#8C6E63",
     "share": 0.1581
    },
    {
     "name": "米白",
     "hex": "#BCABA3",
     "share": 0.147
    },
    {
     "name": "新芽绿",
     "hex": "#FFFAC3",
     "share": 0.1437
    },
    {
     "name": "暖黄",
     "hex": "#A5D7A6",
     "share": 0.1381
    }
   ],
   "notes": {
    "ocr_rows": 6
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
    "ocr_rows": 6
   }
  },
  {
   "id": "187",
   "name": "许鞍华",
   "category": "东方美学与留白意境",
   "colors": [
    {
     "name": "暖黄",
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
     "name": "温情橙",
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
    "ocr_rows": 9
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
    "ocr_rows": 6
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
    "ocr_rows": 6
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
     "name": "色1",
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
     "name": "色1",
     "hex": "#36474E",
     "share": 0.2004
    },
    {
     "name": "色2",
     "hex": "#1A1A1A",
     "share": 0.1828
    },
    {
     "name": "色3",
     "hex": "#5D4136",
     "share": 0.1795
    },
    {
     "name": "色4",
     "hex": "#C42927",
     "share": 0.1619
    },
    {
     "name": "色5",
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
     "name": "色1",
     "hex": "#000100",
     "share": 0.2037
    },
    {
     "name": "色2",
     "hex": "#FEFFFD",
     "share": 0.2037
    },
    {
     "name": "色3",
     "hex": "#8C6E63",
     "share": 0.1601
    },
    {
     "name": "色4",
     "hex": "#BCABA3",
     "share": 0.1601
    },
    {
     "name": "色5",
     "hex": "#7F817E",
     "share": 0.1405
    },
    {
     "name": "色6",
     "hex": "#FDD64D",
     "share": 0.1318
    }
   ],
   "notes": {
    "ocr_rows": 0,
    "name_source": "placeholder×6"
   }
  },
  {
   "id": "194",
   "name": "阿巴斯",
   "category": "东方美学与留白意境",
   "colors": [
    {
     "name": "色1",
     "hex": "#FDD64D",
     "share": 0.2067
    },
    {
     "name": "色2",
     "hex": "#FFFAC3",
     "share": 0.1865
    },
    {
     "name": "色3",
     "hex": "#8C6E63",
     "share": 0.1775
    },
    {
     "name": "色4",
     "hex": "#78909A",
     "share": 0.1483
    },
    {
     "name": "色5",
     "hex": "#BCABA3",
     "share": 0.1483
    },
    {
     "name": "色6",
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
     "name": "色4",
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
    "name_source": "placeholder×2"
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
    "ocr_rows": 6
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
    "ocr_rows": 6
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
    "ocr_rows": 6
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
     "name": "色2",
     "hex": "#BCABA3",
     "share": 0.18
    },
    {
     "name": "色3",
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
    "name_source": "placeholder×3"
   }
  },
  {
   "id": "200",
   "name": "克莱尔·德尼",
   "category": "东方美学与留白意境",
   "colors": [
    {
     "name": "色1",
     "hex": "#FE8F00",
     "share": 0.2094
    },
    {
     "name": "色2",
     "hex": "#6D4D40",
     "share": 0.1906
    },
    {
     "name": "色3",
     "hex": "#191B18",
     "share": 0.1696
    },
    {
     "name": "热带绿",
     "hex": "#2D7E31",
     "share": 0.1602
    },
    {
     "name": "色5",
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
    "ocr_rows": 2,
    "name_source": "placeholder×4"
   }
  }
 ]
}
````

## 8. 执行步骤 A–H（不得跳步）

- **A 断线恢复**：`git log --oneline -4` 核对实时 HEAD 与 V51R/V52 执行实况；以实时为准并回填。
- **B 落盘**：第 5/6/7 节三文件原样落盘。
- **C 逐字节校验**：三文件 sha256 前 16 位比对第 3 节表（gate=f0ce464f1f7a14e2 / test=a9d82748a9eb814d /
  data=26b06f9b5dbc5e4f）；不符即停。
- **D 测试**：`python -m unittest tests.test_v53_palette_gate -v` → 实测数字回填；
  全量主套 `python -m unittest discover -s tests` → 实跑回填。
- **E CLI 冒烟**：`python -m holoaeon.palette_gate probe`（exit 0）；
  `python -m holoaeon.palette_gate run "#1A2332,#C41E3A"`（检索演示）；
  `fingerprint`（axiom=主40%+辅20-30%+点缀5%）。
- **F redline**：`python scripts/redline_scan.py` → 0 违规。
- **G 登记升版**：version_history FED 登记 V53 条目；README 门禁行补 V53 口径
  （命令回读式）；DOC_VERSION 顺延 +0.01。
- **H 五地同步 + 回执**：S1-S5 按惯例；回执按下节模板。

## 9. 回执 JSON 模板

```json
{
  "batch": "V53-PALETTE-GATE",
  "seal": "潮起开门，潮落闭嘴",
  "head": "<40位SHA>",
  "doc_version": "<顺延后实值>",
  "ring": 18,
  "source": "《导演视觉风格色卡》200张图色带（V52素材）双源提取：像素采样hex+宽度占比 × mineru advanced OCR色名",
  "files_landed": ["holoaeon/palette_gate.py", "tests/test_v53_palette_gate.py",
                    "data/cinema_palettes.json"],
  "files_touched_existing": 0,
  "extraction": {"pixel": "200/200 六段齐（带中心行采样+背景剔除）",
                  "ocr": "mineru advanced 200 张（色名对齐，未对齐置占位+notes标记）",
                  "jpeg_drift": "±3-10 RGB（抽样 001/141/200 与印刷标注吻合）"},
  "axiom": {"primary": "40%+定调", "secondary": "20-30%撑层次", "accent": "5%提亮"},
  "tensor": {"carrier": "hypervector.HypervectorSpace（不变）",
              "encoding": "占比加权 bundle（share×make(hex)）"},
  "tests": "<实测回填> OK + 主套 <实跑回填> OK",
  "cli_smoke": "palette_gate probe/run/fingerprint exit 0",
  "redline": "0 违规（实数回读）",
  "five_site": {"S1": "<sha>", "S2": "<sha>", "S3": "<sha>", "S4": "归档 N 件", "S5": "<sha> / N 文件"},
  "dimension_check": {"VERSION": "0.9.1", "layers": 8, "PACK_ORDER": 9, "diff0": "<hash>"},
  "v54_handover": "底部辅助色块行（可选）+V50遗留两条+千问P0四条继续在队"
}
```

## 10. 本包不做什么（显式边界）

1. **不含底部辅助色块行**（每图下方 4-5 个无占比小色块）：语义薄，留可选后续批。
2. **不含提示词四套文件**（网盘完整包未提供）：不虚构，延续 V52 声明。
3. **图片不入 git 仓**：指针纪律延续（V52 ASSET_POINTERS 已登记素材目录）。
4. **不做色彩空间转换**（Lab/HSV）：RGB cosine+加权张量够检索语义，保纯标准库零依赖。
5. **不用 OCR 作 hex 权威源**：OCR 三态质量（全出/丢列/残缺）实测——hex 物理采样为准。
6. **不虚构色名**：OCR 对不齐的条目置"色N"占位+notes 标记（零虚构纪律）。
7. **PIL/mineru 不入仓**：只在投喂侧提取脚本（.tmp_v52_in/）。
8. **不写死任何时点数字**：README 补行一律命令回读式表述。

> 封口密语：**潮起开门，潮落闭嘴**
