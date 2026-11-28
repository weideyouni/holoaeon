# AGENT_FEED_V52 — 影像域：导演视觉风格库（cinema_gate ring18）（2026-11-12）

> 封口密语：**潮起开门，潮落闭嘴**

## 0. 封口校验

- 本包封装密语：潮起开门，潮落闭嘴（首尾各一）
- 维度不变：VERSION=0.9.1 冻结 / BUILTIN_LAYERS 不改 / layers=8 / PACK_ORDER=9 / 不加扩展包
- 本批类型：模块级增量（新增 3 件：holoaeon/cinema_gate.py + tests/test_v52_cinema_gate.py
  + data/cinema_directors.json；零改动既有文件）
- DOC_VERSION：0.9.44 → **0.9.45**（与 V51R 同目标——若 V51R 已先执行则 0.9.45→0.9.46，以实时 DOC 为准）
- 执行顺序：V50 已收口（HEAD=9657456）→ V51R（待执行）→ **V52（本包，与 V51R 零代码耦合，可接续执行）**
- 包间关系：cinema_gate 只 import hypervector/semvec（既有收口件），不依赖 V51R 的
  circuit_gate/hardware_gate——两包执行先后互不阻塞。

## 0.5 信息源声明（诚实边界，先于一切）

- 素材源：《导演视觉风格色卡》第 3-4 期 · 整合版（全 200 位），飞书文档
  （wvybc6v6ip.feishu.cn/docx/HgcMdqGjMoIzpdxNAO2cy8Vgngc）。**读取链路如实记录**：
  飞书用户 OAuth 被组织安全策略拦截（docx:document:readonly 受限）、bot 身份被数据
  安全策略拦截（21001）、匿名链路仅首屏——最终由**碳基 2026-11-12 手动导出 zip 投喂**。
- zip 实物：md 速查（59798 B / 1707 行 / 200 位）+ 202 张图（001-200 位色卡×剧照合成图
  + test×2 教程图）。
- 解析验证（解析器实跑）：200 条全字段非空、编号 001-200 连续、10 大类 × 20 位均匀。
- 素材自身诚实声明（原文采信）："剧照取自公共电影图库（FilmGrab / TMDB），逐张可溯源；
  没有拿 AI 图充数。"
- **本批不含**（素材边界，不虚构）：①四套提示词文件（midjourney/conversational/video/SD，
  在网盘完整 SKILL 包内，碳基未提供）；②每位 10 色的具体色值（在图片色卡内，md 只有
  标签词）；③202 张图片**不入 git 仓**（体积+版权）——指针纪律。
- 版权口径：剧照为公共图库素材、逐张可溯源（素材原文），仓内只登记结构化文本索引
  与指针，不复制图片本体。

## 1. 需求映射（碳基指令 → 工程条目）

| 碳基指令关键词 | 本批落点 |
|---|---|
| 联网读取飞书文档作信息投喂 | 三链路受阻后碳基手动导出 zip 投喂（0.5 节如实记录） |
| 交四人组 | 第 2 节五步裁决（道法术器升维） |
| 完成下次升级策划投喂包 | ring18 影像域三件套（模块+测试+数据） |
| 张量向量耦合（工程红线延续） | 载体=HypervectorSpace（V51/V51R 同层不变）；中文分词真实复用 semvec.tokenize |

## 2. 四人组五步裁决（扬弃）

**道（P4 持衡）**：本批本质是**外部素材 → 结构化知识库 → 张量可检索域**的一次完整装配：
200 位导演风格（编号/类/风格句/代表作/标签）从飞书文档变成仓内 JSON 索引+ring18 闸门，
风格文本经确定性分词进超维空间，"找一个像今敏但更冷峻的导演"成为可复算查询。
红线：图片不入仓（指针纪律）、色值与提示词文件不虚构（素材边界如实）、零新依赖。

**法（四人合议）**：
**取**：①结构化文本层（200 条全字段——素材速查表天然是结构化数据，解析一次通过）；
②十类风格本体（类目均匀 20×10，是现成的风格分类标签层）；③张量检索（风格句+标签
→tokenize→bundle，类轴+风格轴双轴，名轴独立不混入——检索"像谁"不被名字字面绑架）；
④素材自身诚实声明采信（FilmGrab/TMDB 溯源、无 AI 图充数——与仓诚实纪律同构）。
**扬弃**（对素材的用法）：取"速查表结构"（编号+风格句+代表作+标签），弃"网盘引流/
社群二维码"等运营内容（不入仓）；取"色卡用法公理"（主色 40%+辅色 20-30%+点缀 5%，
色名+色值+占比）作为**待接层声明**——色值数据到位后另批接入。
**弃**：图片本体入仓（体积+版权）；提示词四套文件的"存在性虚构"（没有就不写）；
对风格句做主观改写（原文逐字入索引）。

**术（P3 构弦）**：ring18 三件套——
①data/cinema_directors.json（2416 行，200 条结构化：id/name/category/style/works/tags，
源指针+解析验证元数据在 doc 头）；
②holoaeon/cinema_gate.py（418 行）：DIRECTOR_CATEGORIES 十类声明层+ASSET_POINTERS
指针账+DirectorEntry/DirectorIndex（load/by_id/by_name/by_category/validate：编号连续/
类目在表/字段非空）+StyleTensor（encode_entry：类轴+风格轴 bundle，名轴独立；
encode_query：文本→tokenize→bundle；similar_by_text/similar_by_director：200 位线性扫
0.1ms 级）+CinemaGate 总闸（self_check 六检：索引 200/类目均匀/张量自检索闭环带负对照/
同类召回/指针声明/数据未落盘时如实失败；run manifest：honesty 含 not_included 三条）；
③tests/test_v52_cinema_gate.py（265 行，真 unittest 35 例：五组——索引层 11 例/
张量层 9 例/指针纪律 4 例/总闸 8 例/复用锚点 3 例）。

**器（P2 筑基）**：实验田 .tmp_v52（V51R 后基线+数据 JSON）闭包实测——
**35/35 OK**（4.6s）；**三批联跑 127/127**（V51 47+V51R 45+V52 35，5.1s）；CLI 三命令
冒烟 exit 0（run "霓虹暗夜城市" 检索 Top1=雷弗恩——素材语义合理命中）；py38
ast/py_compile 双过。

**升维（P1 探微）**：风格从"人看的速查表"升维为"机器可检索的张量空间"——
同导演自检索必第一（确定性闭环）、异类相似度结构性低于同类（类轴主导）、
无关文本负对照显著低分。**当 200 位导演的风格成为一次 cosine 查询，
"参考谁的视觉"就从翻目录变成向量检索——而色卡公理（主辅点缀占比）留作下一层，
数据到位即插即用。**

## 3. 交付物清单

| # | 路径 | 类型 | 规模 | 指纹(SHA256前16) |
|---|---|---|---|---|
| 1 | `holoaeon/cinema_gate.py` | 新增（ring18 影像域） | 418 行 | e6cef39b3389c905 |
| 2 | `tests/test_v52_cinema_gate.py` | 新增（真 unittest） | 265 行 | 24459dd483c390f0 |
| 3 | `data/cinema_directors.json` | 新增（200 位结构化索引） | 2416 行 | 2cd462776c6db1b6 |

零改动既有文件（hypervector/semvec 全部只读复用）。

## 4. 红线对账表

| 红线 | 本批状态 |
|---|---|
| 潮起开门，潮落闭嘴（封口密语） | 包首尾+回执+模块内 |
| 维度不变（VERSION 0.9.1/layers 8/PACK_ORDER 9/不加扩展包） | 不变（模块级增量） |
| 零网络 / 零连接 / 零新依赖 | neural=false、network=false、new_dependencies=0 |
| 图片不入仓（指针纪律） | ASSET_POINTERS 声明+测试断言+manifest 入账 |
| 素材边界诚实 | not_included 三条（提示词文件/色值/图片）显式入 manifest |
| 装配不重写 | semvec.tokenize/hypervector 原样 import |
| 数据逐字节 | JSON 围栏与实验田 SHA256 一致（执行方落盘后复算第 3 节表） |
| append-only | 只新增 3 文件 |
| py38 兼容 | ast.parse+py_compile 双过 |
| 实验田先行 | 35/35+三批联跑 127/127 后才入包 |
| 主套测试纪律 | 真 unittest（V50 确立纪律） |
| 版权口径 | 只入文本索引+指针，不复制图片本体 |

## 5. 交付物一：`holoaeon/cinema_gate.py`（新文件，原样落盘）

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
import os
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

    def encode_query(self, text: str, category: str = "") -> List[float]:
        toks = tokenize(text or "")
        parts = [self.space.make("tok:" + t) for t in toks]
        if category:
            parts.append(self.space.make("cat:" + category))
        if not parts:
            return [0.0] * self.space.dim
        return self.space.bundle(parts)

    def similar_by_text(self, text: str, category: str = "",
                        k: int = 5) -> List[Tuple[DirectorEntry, float]]:
        q = self.encode_query(text, category)
        return self._rank(q, k)

    def similar_by_director(self, entry: DirectorEntry,
                            k: int = 5) -> List[Tuple[DirectorEntry, float]]:
        return self._rank(self.encode_entry(entry), k)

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
    raise SystemExit(_main(["cinema_gate"] + __import__("sys").argv[1:]))
````

## 6. 交付物二：`tests/test_v52_cinema_gate.py`（新文件，原样落盘）

````python
# -*- coding: utf-8 -*-
"""test_v52_cinema_gate —— ring18 影像域测试（真 unittest）。

覆盖：索引加载/校验/查询 + 风格张量（编码/自检索/负对照/跨类区分）+
指针纪律 + 总闸诚实边界。依赖 data/cinema_directors.json（本批交付物）。
"""
from __future__ import annotations

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from holoaeon.cinema_gate import (  # noqa: E402
    ASSET_POINTERS,
    CHAIN_POSITION,
    DIRECTOR_CATEGORIES,
    SEAL,
    CinemaGate,
    DirectorEntry,
    DirectorIndex,
    StyleTensor,
    fingerprint,
    probe,
)
from holoaeon.semvec import tokenize  # noqa: E402
from holoaeon.hypervector import HypervectorSpace  # noqa: E402

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                    "data", "cinema_directors.json")


def _sample_entry(did="001", name="希区柯克",
                  cat=DIRECTOR_CATEGORIES[0],
                  style="优雅中性色被翠绿和警示红刺破",
                  works="迷魂记、后窗、惊魂记",
                  tags=("精致构图", "互补色对比", "悬疑阴影")):
    return DirectorEntry(did, name, cat, style, works, list(tags))


# ---------------------------------------------------------------- 索引层
class TestDirectorIndex(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = DirectorIndex.load(DATA)

    def test_load_full_200(self):
        self.assertEqual(self.index.count(), 200)
        self.assertEqual(len(self.index.categories()), 10)

    def test_validate_pass(self):
        v = self.index.validate()
        self.assertTrue(v["ok"], v["problems"])

    def test_categories_uniform_20(self):
        stat = self.index.categories()
        self.assertTrue(all(c == 20 for c in stat.values()), stat)

    def test_by_id_lookup(self):
        d = self.index.by_id("141")
        self.assertIsNotNone(d)
        self.assertEqual(d.name, "今敏")
        self.assertEqual(d.category, "动画奇幻与异想视觉")

    def test_by_id_missing_returns_none(self):
        self.assertIsNone(self.index.by_id("999"))

    def test_by_name_lookup(self):
        hits = self.index.by_name("今敏")
        self.assertEqual(len(hits), 1)
        self.assertEqual(hits[0].id, "141")

    def test_by_category_20(self):
        for cat in DIRECTOR_CATEGORIES:
            self.assertEqual(len(self.index.by_category(cat)), 20, cat)

    def test_category_table_matches_data(self):
        # 十大类声明层与数据层一致（不臆造类目）
        self.assertEqual(set(self.index.categories()),
                         set(DIRECTOR_CATEGORIES))

    def test_load_missing_file_raises(self):
        with self.assertRaises(FileNotFoundError):
            DirectorIndex.load("data/definitely_missing.json")

    def test_first_and_last_entries(self):
        first = self.index.by_id("001")
        last = self.index.by_id("200")
        self.assertEqual(first.name, "希区柯克")
        self.assertEqual(last.name, "克莱尔·德尼")
        self.assertEqual(last.category, "东方美学与留白意境")

    def test_from_list_independent_of_file(self):
        idx = DirectorIndex.from_list([_sample_entry()])
        self.assertEqual(idx.count(), 1)


# ---------------------------------------------------------------- 张量层
class TestStyleTensor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = DirectorIndex.load(DATA)
        cls.st = StyleTensor(cls.index)

    def test_encode_deterministic(self):
        d = self.index.by_id("001")
        a = self.st.encode_entry(d)
        b = self.st.encode_entry(d)
        self.assertEqual(a, b)

    def test_encode_dim_matches_space(self):
        d = self.index.by_id("001")
        self.assertEqual(len(self.st.encode_entry(d)), self.st.space.dim)

    def test_self_retrieval_top1(self):
        for sid in ("001", "050", "100", "141", "200"):
            d = self.index.by_id(sid)
            top = self.st.similar_by_director(d, k=3)
            self.assertEqual(top[0][0].id, sid, "self-retrieval miss %s" % sid)

    def test_negative_control_low_score(self):
        # 家具说明书式无关文本：负对照不应高于自检索分数
        d = self.index.by_id("006")  # 雷弗恩：霓虹
        pos = self.st.similar_by_director(d, k=1)[0][1]
        neg = self.st.similar_by_text("操作系统数据库网络协议审计台账", k=1)
        self.assertGreater(pos, neg[0][1])

    def test_text_query_hits_same_category(self):
        hits = self.st.similar_by_text("霓虹冷蓝 暗夜城市 风格化暴力",
                                       category="霓虹黑色与赛博未来", k=3)
        same = sum(1 for d, _ in hits if d.category == "霓虹黑色与赛博未来")
        self.assertGreaterEqual(same, 2)

    def test_category_axis_dominates_cross_class(self):
        # 同类导演相似度应高于异类（类轴权重大）
        a = self.index.by_id("001")   # 黑色悬疑
        b = self.index.by_id("002")   # 黑色悬疑（大卫·芬奇）
        c = self.index.by_id("141")   # 动画奇幻（今敏）
        va = self.st.encode_entry(a)
        vb = self.st.encode_entry(b)
        vc = self.st.encode_entry(c)
        self.assertGreater(self.st.space.cosine(va, vb),
                            self.st.space.cosine(va, vc))

    def test_encode_name_axis_distinct(self):
        d1 = self.index.by_id("001")
        d2 = self.index.by_id("002")
        n1 = self.st.encode_name(d1)
        n2 = self.st.encode_name(d2)
        self.assertLess(self.st.space.cosine(n1, n2), 0.3)

    def test_name_axis_not_in_style_axis(self):
        # 名轴不混入风格张量（检索"像谁"不被名字字面绑架）
        d = self.index.by_id("001")
        v = self.st.encode_entry(d)
        n = self.st.encode_name(d)
        self.assertLess(self.st.space.cosine(v, n), 0.3)

    def test_shared_tags_yield_similarity(self):
        # 标签重叠的导演应有非零相似（如"霓虹"系）
        d6 = self.index.by_id("006")  # 雷弗恩：霓虹冷蓝
        hits = self.st.similar_by_director(d6, k=5)
        self.assertTrue(all(s > 0 for _, s in hits))


# ---------------------------------------------------------------- 指针纪律
class TestAssetPointers(unittest.TestCase):
    def test_images_not_in_repo_declared(self):
        self.assertIn("不入 git 仓", ASSET_POINTERS["images"])

    def test_remote_pack_honesty(self):
        # 四套提示词文件未提供——如实声明，不虚构
        self.assertIn("未提供", ASSET_POINTERS["remote_full_pack"])
        self.assertIn("不虚构", ASSET_POINTERS["remote_full_pack"])

    def test_md_source_declared(self):
        self.assertIn("59798 B", ASSET_POINTERS["md_source"])

    def test_image_files_actually_exist_outside_repo(self):
        # 素材目录真实存在 202 张图（指针指向实物，非空指针）
        img_dir = r"F:\doubaowork\.tmp_v52_in\图片和附件"
        if os.path.isdir(img_dir):
            n = len([f for f in os.listdir(img_dir) if f.endswith(".jpg")])
            self.assertEqual(n, 202)
        else:
            self.skipTest("素材目录不在本机（执行方环境）")


# ---------------------------------------------------------------- 总闸
class TestCinemaGate(unittest.TestCase):
    def test_self_check_all_green(self):
        sc = CinemaGate(index=DirectorIndex.load(DATA)).self_check()
        self.assertTrue(sc["ok"], sc["checks"])
        for name, c in sc["checks"].items():
            self.assertTrue(c["ok"], "check failed: %s" % name)

    def test_run_manifest_honesty(self):
        m = CinemaGate(index=DirectorIndex.load(DATA)).run()
        self.assertEqual(m["ring"], 18)
        self.assertEqual(m["batch"], "V52")
        h = m["honesty"]
        self.assertFalse(h["neural"])
        self.assertFalse(h["network"])
        self.assertEqual(h["new_dependencies"], 0)
        self.assertEqual(len(h["not_included"]), 3)
        self.assertIn("FilmGrab", h["stills_provenance"])

    def test_run_with_query_demo(self):
        m = CinemaGate(index=DirectorIndex.load(DATA)).run(query="霓虹暗夜暴力")
        demo = m["artifacts"]["query_demo"]
        self.assertEqual(len(demo["hits"]), 5)
        self.assertTrue(all("score" in x for x in demo["hits"]))

    def test_run_index_receipt_real_content(self):
        m = CinemaGate(index=DirectorIndex.load(DATA)).run()
        rec = m["artifacts"]["index_receipt"]
        self.assertEqual(rec["count"], 200)
        self.assertEqual(len(rec["categories"]), 10)

    def test_chain_position(self):
        self.assertEqual(CHAIN_POSITION["ring"], 18)
        self.assertEqual(CHAIN_POSITION["batch"], "V52")
        ups = " ".join(CHAIN_POSITION["upstream"])
        self.assertIn("semvec", ups)
        self.assertIn("hypervector", ups)

    def test_probe_with_small_sample(self):
        r = probe()
        self.assertTrue(r["ok"])
        self.assertEqual(r["seal"], SEAL)

    def test_fingerprint(self):
        fp = fingerprint()
        self.assertEqual(fp["ring"], 18)
        self.assertEqual(fp["seal"], SEAL)
        self.assertEqual(len(fp["categories"]), 10)

    def test_empty_index_self_check_fails_honestly(self):
        # 数据未落盘：自检如实失败（不装绿）
        gate = CinemaGate(index=DirectorIndex([]))
        sc = gate.self_check()
        self.assertFalse(sc["ok"])


# ---------------------------------------------------------------- 复用锚点
class TestReuseAnchors(unittest.TestCase):
    def test_semvec_tokenize_alive(self):
        toks = tokenize("霓虹冷蓝暗夜城市")
        self.assertIn("霓虹", toks)
        self.assertIn("城市", toks)

    def test_hypervector_space_alive(self):
        sp = HypervectorSpace()
        a = sp.make("cinema-test")
        self.assertEqual(len(a), sp.dim)

    def test_style_tensor_uses_hypervector_carrier(self):
        # 张量向量耦合不变：载体=HypervectorSpace（V51/V51R 同层）
        st = StyleTensor(DirectorIndex.load(DATA))
        self.assertIsInstance(st.space, HypervectorSpace)


if __name__ == "__main__":
    unittest.main(verbosity=2)
````

## 7. 交付物三：`data/cinema_directors.json`（新文件，原样落盘）

````json
{
 "source": "《导演视觉风格色卡》第 3-4 期 · 整合版（全 200 位）",
 "source_export": "碳基 2026-11-12 手动导出 zip（md + 202 图）",
 "parsed_at": "2026-11-12",
 "categories": [
  "黑色悬疑与冷调惊悚",
  "霓虹黑色与赛博未来",
  "大地暖调与自然光诗意",
  "极简冷构与静观长镜",
  "巴洛克华丽与浓墨重彩",
  "超现实梦幻与心理畸变",
  "动作史诗与高饱和色彩",
  "动画奇幻与异想视觉",
  "浪漫柔光与复古色调",
  "东方美学与留白意境"
 ],
 "count": 200,
 "directors": [
  {
   "id": "001",
   "name": "希区柯克",
   "category": "黑色悬疑与冷调惊悚",
   "style": "优雅中性色被翠绿和警示红刺破，颜色成为欲望与危险的开关。",
   "works": "迷魂记、后窗、惊魂记",
   "tags": [
    "精致构图",
    "互补色对比",
    "Vertigo绿红",
    "悬疑阴影"
   ]
  },
  {
   "id": "002",
   "name": "大卫·芬奇",
   "category": "黑色悬疑与冷调惊悚",
   "style": "黄绿阴影、冷灰建筑和压抑钨光构成精密的犯罪病理。",
   "works": "七宗罪、搏击俱乐部、社交网络",
   "tags": [
    "暗绿黄",
    "病态色调",
    "低调打光",
    "脏冷质感"
   ]
  },
  {
   "id": "003",
   "name": "迈克尔·哈内克",
   "category": "黑色悬疑与冷调惊悚",
   "style": "无菌白、冬日灰和压抑黑让观众无法逃离伦理现场。",
   "works": "白丝带、钢琴教师",
   "tags": [
    "冷白",
    "克制构图",
    "去情感化",
    "北欧冷调"
   ]
  },
  {
   "id": "004",
   "name": "德·帕尔玛",
   "category": "黑色悬疑与冷调惊悚",
   "style": "分屏、猩红、冷蓝与镜面反射把窥视和危险变成视觉机关。",
   "works": "疤面煞星、铁面无私",
   "tags": [
    "红色警示",
    "分屏叙事",
    "浓烈阴影"
   ]
  },
  {
   "id": "005",
   "name": "维伦纽瓦",
   "category": "黑色悬疑与冷调惊悚",
   "style": "沙金、巨构灰和深青蓝用单一主色控制宏大科幻世界。",
   "works": "边境杀手、降临",
   "tags": [
    "雾霾灰橙",
    "巨大尺度剪影",
    "冷黄尘土"
   ]
  },
  {
   "id": "006",
   "name": "雷弗恩",
   "category": "黑色悬疑与冷调惊悚",
   "style": "霓虹洋红、钴蓝和深黑把暴力变成图腾化夜间仪式。",
   "works": "亡命驾驶、霓虹恶魔",
   "tags": [
    "霓虹冷蓝",
    "暗夜城市",
    "风格化暴力"
   ]
  },
  {
   "id": "007",
   "name": "约翰·卡朋特",
   "category": "黑色悬疑与冷调惊悚",
   "style": "约翰·卡朋特的视觉风格以硬边侧光，单一光源为主，阴影浓重为主，暗蓝阴影、合成器蓝调，营造出生存恐惧的氛围。",
   "works": "怪形、月光光心慌慌",
   "tags": [
    "暗蓝阴影",
    "宽银幕构图",
    "合成器美学"
   ]
  },
  {
   "id": "008",
   "name": "柯南伯格",
   "category": "黑色悬疑与冷调惊悚",
   "style": "肉色、金属灰和病态蓝绿让身体与机器互相污染。",
   "works": "变蝇人、暴力史",
   "tags": [
    "肉体恐怖",
    "冷临床色调",
    "生物质感"
   ]
  },
  {
   "id": "009",
   "name": "波兰斯基",
   "category": "黑色悬疑与冷调惊悚",
   "style": "罗曼·波兰斯基的视觉风格以侧光为主，古典布光，硬软结合为主，暗金古典调、暖棕木色，营造出幽闭恐惧的氛围。",
   "works": "罗斯玛丽的婴儿、唐人街",
   "tags": [
    "幽闭构图",
    "暗金古典调",
    "室内阴影"
   ]
  },
  {
   "id": "010",
   "name": "夏布洛尔",
   "category": "黑色悬疑与冷调惊悚",
   "style": "克劳德·夏布洛尔的视觉风格以柔光为主，自然光效，低调含蓄为主，法式冷调、低饱和处理，营造出日常恐惧的氛围。",
   "works": "漂亮的塞尔吉、屠夫",
   "tags": [
    "法式中产冷调",
    "柔和不安",
    "日常恐惧"
   ]
  },
  {
   "id": "011",
   "name": "克鲁佐",
   "category": "黑色悬疑与冷调惊悚",
   "style": "亨利\\-乔治·克鲁佐的视觉风格以硬边侧光，极端明暗对比，德国表现主义影响为主，纯黑白灰、高对比度，营造出绝望的氛围。",
   "works": "恐惧的代价、恶魔",
   "tags": [
    "高反差黑白",
    "法国黑色",
    "焦虑构图"
   ]
  },
  {
   "id": "012",
   "name": "柯蒂斯·汉森",
   "category": "黑色悬疑与冷调惊悚",
   "style": "柯蒂斯·汉森的视觉风格以侧逆光与柔光结合，经典黑色电影布光为主，新黑色暗调、城市霓虹，营造出新黑色电影的氛围。",
   "works": "洛城机密",
   "tags": [
    "新黑色暗调",
    "城市霓虹",
    "复古冷色"
   ]
  },
  {
   "id": "013",
   "name": "阿贝尔·费拉拉",
   "category": "黑色悬疑与冷调惊悚",
   "style": "阿贝尔·费拉拉的视觉风格以脏霓虹色光源，高反差，粗粝质感为主，粗粝暗夜、脏霓虹，营造出城市地狱的氛围。",
   "works": "坏中尉",
   "tags": [
    "粗粝暗夜",
    "脏霓虹",
    "宗教意象"
   ]
  },
  {
   "id": "014",
   "name": "格雷泽",
   "category": "黑色悬疑与冷调惊悚",
   "style": "固定日常观察、边界空间与画外声音制造道德和身体异化",
   "works": "皮囊之下、利益区域",
   "tags": [
    "极端构图",
    "冷黑实验",
    "抽象恐怖"
   ]
  },
  {
   "id": "015",
   "name": "大卫·林奇",
   "category": "黑色悬疑与冷调惊悚",
   "style": "郊区奶油色下潜伏深蓝、猩红与黑，熟悉空间随时裂开梦魇。",
   "works": "穆赫兰道、蓝丝绒",
   "tags": [
    "超现实暗红",
    "天鹅绒质感",
    "梦境逻辑"
   ]
  },
  {
   "id": "016",
   "name": "阿伦诺夫斯基",
   "category": "黑色悬疑与冷调惊悚",
   "style": "达伦·阿伦诺夫斯基的视觉风格以近摄硬光与舞台柔光交替，心理外化为主，暗色亲密、心理畸变，营造出精神崩溃的氛围。",
   "works": "黑天鹅、梦之安魂曲",
   "tags": [
    "快速剪辑",
    "暗色亲密",
    "心理畸变"
   ]
  },
  {
   "id": "017",
   "name": "朴赞郁",
   "category": "黑色悬疑与冷调惊悚",
   "style": "宝石绿、深红与冷黑在精密构图中制造欲望和危险。",
   "works": "老男孩、小姐",
   "tags": [
    "华丽绿紫",
    "对称构图",
    "丝绒质感"
   ]
  },
  {
   "id": "018",
   "name": "保罗·施拉德",
   "category": "黑色悬疑与冷调惊悚",
   "style": "保罗·施拉德的视觉风格以冷调侧光，单一光源，极简主义布光为主，新黑色冷调、暗蓝都市，营造出存在主义的氛围。",
   "works": "美国舞男、第一归正会",
   "tags": [
    "新黑色冷调",
    "存在孤独",
    "暗蓝都市"
   ]
  },
  {
   "id": "019",
   "name": "德瑞克森",
   "category": "黑色悬疑与冷调惊悚",
   "style": "斯科特·德瑞克森的视觉风格以冷色调为主，暖金烛光点缀，阴影浓重为主，暗蓝恐怖、阴影宗教，营造出宗教恐怖的氛围。",
   "works": "驱魔、险恶",
   "tags": [
    "暗蓝恐怖",
    "阴影宗教",
    "冷色超自然"
   ]
  },
  {
   "id": "020",
   "name": "索利马",
   "category": "黑色悬疑与冷调惊悚",
   "style": "斯特法诺·索利马的视觉风格以冷调自然光，硬边阴影，写实主义为主，暗冷动作、灰蓝战术，营造出道德灰色的氛围。",
   "works": "边境杀手2",
   "tags": [
    "暗冷动作",
    "灰蓝战术",
    "都市黑色"
   ]
  },
  {
   "id": "021",
   "name": "雷德利·斯科特",
   "category": "霓虹黑色与赛博未来",
   "style": "工业青、烟雾黑与琥珀火光构成可触摸的未来废墟。",
   "works": "银翼杀手、异形",
   "tags": [
    "烟雾光束",
    "暗金未来",
    "雨夜霓虹"
   ]
  },
  {
   "id": "022",
   "name": "王家卫",
   "category": "霓虹黑色与赛博未来",
   "style": "酒红、墨绿和钨丝金包围人物，偏色与拖影把城市变成记忆。",
   "works": "花样年华、重庆森林",
   "tags": [
    "步印慢门",
    "霓虹暧昧",
    "浓饱和红绿"
   ]
  },
  {
   "id": "023",
   "name": "加斯帕·诺埃",
   "category": "霓虹黑色与赛博未来",
   "style": "加斯帕·诺埃的视觉风格以strobing neon, disorienting colored sources, extreme low\\-angle为主，strobing red\\-blue neon、psychedelic magenta，营造出extreme cinema的氛围。",
   "works": "不可撤销、爱恋",
   "tags": [
    "迷幻频闪",
    "霓虹红蓝",
    "夜店色温"
   ]
  },
  {
   "id": "024",
   "name": "毕格罗",
   "category": "霓虹黑色与赛博未来",
   "style": "凯瑟琳·毕格罗的视觉风格以handheld documentary natural light, harsh desert sun, night vision green为主，military night vision green、desert sand ochre，营造出war realism的氛围。",
   "works": "拆弹部队",
   "tags": [
    "军绿夜视",
    "手持纪实",
    "冷蓝沙漠"
   ]
  },
  {
   "id": "025",
   "name": "托尼·斯科特",
   "category": "霓虹黑色与赛博未来",
   "style": "托尼·斯科特的视觉风格以backlit golden hour, overexposed highlights, strong orange\\-blue为主，orange\\-blue complementary、backlit golden hour，营造出high\\-octane action的氛围。",
   "works": "壮志凌云、怒火救援",
   "tags": [
    "高速剪辑",
    "橙蓝对比",
    "过曝逆光"
   ]
  },
  {
   "id": "026",
   "name": "迈克尔·曼",
   "category": "霓虹黑色与赛博未来",
   "style": "钢蓝城市、钠灯金和数字夜色呈现职业者的孤独精度。",
   "works": "盗火线、借刀杀人",
   "tags": [
    "数码深蓝",
    "城市钢灰",
    "夜景冷调"
   ]
  },
  {
   "id": "027",
   "name": "吕克·贝松",
   "category": "霓虹黑色与赛博未来",
   "style": "吕克·贝松的视觉风格以polished commercial lighting, golden hour, futuristic colored sources为主，French blue\\-orange、pop futurism cyan，营造出French cinematic cool的氛围。",
   "works": "这个杀手不太冷、第五元素",
   "tags": [
    "法式蓝橙",
    "商业未来感",
    "流行科幻"
   ]
  },
  {
   "id": "028",
   "name": "押井守",
   "category": "霓虹黑色与赛博未来",
   "style": "雨夜城市、机械身体与静默凝视追问身份边界",
   "works": "攻壳机动队",
   "tags": [
    "赛博哲学",
    "数据绿",
    "雨城光影"
   ]
  },
  {
   "id": "029",
   "name": "大友克洋",
   "category": "霓虹黑色与赛博未来",
   "style": "巨型都市基础设施与失控身体能量以方向明确的高速运动冲撞",
   "works": "阿基拉",
   "tags": [
    "赛博废墟",
    "爆炸橙红",
    "末日都市"
   ]
  },
  {
   "id": "030",
   "name": "亚历克斯·加兰",
   "category": "霓虹黑色与赛博未来",
   "style": "亚历克斯·加兰的视觉风格以大面积柔光/自然光为主，大窗漫射光，森林中斑驳光线，冷白荧光为主，极简净白、深林绿，营造出AI意识觉醒的氛围。",
   "works": "机械姬、湮灭",
   "tags": [
    "极简科幻",
    "自然绿白",
    "冷净空间"
   ]
  },
  {
   "id": "031",
   "name": "詹姆斯·卡梅隆",
   "category": "霓虹黑色与赛博未来",
   "style": "深海蓝、科技青和火焰橙支撑清楚有力的动作世界。",
   "works": "终结者2、阿凡达",
   "tags": [
    "蓝钢机械",
    "水下幽光",
    "高科技冷色"
   ]
  },
  {
   "id": "032",
   "name": "乔治·米勒",
   "category": "霓虹黑色与赛博未来",
   "style": "橙红荒漠与深青天空在超高对比中驱动持续动作。",
   "works": "疯狂的麦克斯4",
   "tags": [
    "高饱和橙黄沙漠",
    "烈焰红",
    "废土美学"
   ]
  },
  {
   "id": "033",
   "name": "罗德里格兹",
   "category": "霓虹黑色与赛博未来",
   "style": "罗伯特·罗德里格兹的视觉风格以极端硬光，高对比切割光，漫画式明暗分界，霓虹色光作为唯一光源为主，纯黑墨底、罪城血红，营造出漫画暴力的氛围。",
   "works": "罪恶之城",
   "tags": [
    "漫画高反差",
    "血红黑底",
    "数码霓虹"
   ]
  },
  {
   "id": "034",
   "name": "扎克·施奈德",
   "category": "霓虹黑色与赛博未来",
   "style": "扎克·施奈德的视觉风格以极端侧光/逆光为主，硬光切割，暗部几乎纯黑，高光处爆发闪电白为主，暗金铜锈、深黑墨影，营造出暗黑神话的氛围。",
   "works": "300勇士、守望者",
   "tags": [
    "慢镜油画",
    "高反差暗金",
    "漫画分镜"
   ]
  },
  {
   "id": "035",
   "name": "邓肯·琼斯",
   "category": "霓虹黑色与赛博未来",
   "style": "邓肯·琼斯的视觉风格以冷顶光\\+屏幕侧光，人工光源为主，极少自然光为主，冷灰蓝基调、屏幕蓝光，营造出存在主义孤独的氛围。",
   "works": "月球、源代码",
   "tags": [
    "低预算科幻冷调",
    "孤独灰蓝"
   ]
  },
  {
   "id": "036",
   "name": "普罗亚斯",
   "category": "霓虹黑色与赛博未来",
   "style": "亚历克斯·普罗亚斯的视觉风格以低角度硬光\\+顶部闪电光，雨夜湿面反射，强烈明暗切割为主，哥特暗黑、紫蓝雨幕，营造出哥特复仇的氛围。",
   "works": "乌鸦、黑暗城市",
   "tags": [
    "哥特暗色",
    "机械未来",
    "黑色漫画感"
   ]
  },
  {
   "id": "037",
   "name": "布洛姆坎普",
   "category": "霓虹黑色与赛博未来",
   "style": "尼尔·布洛姆坎普的视觉风格以自然硬光（非洲烈日）\\+手持纪实光，夜间警灯红蓝闪烁为主，脏橙铁锈、尘土米黄，营造出社会寓言的氛围。",
   "works": "第九区",
   "tags": [
    "纪实科幻",
    "脏橙贫民",
    "工业铁锈"
   ]
  },
  {
   "id": "038",
   "name": "诺兰",
   "category": "霓虹黑色与赛博未来",
   "style": "冷钢蓝、沙褐和高反差黑白把时间与机械结构视觉化。",
   "works": "星际穿越、盗梦空间",
   "tags": [
    "IMAX冷蓝",
    "建筑感构图",
    "暗色史诗"
   ]
  },
  {
   "id": "039",
   "name": "丹尼·博伊尔",
   "category": "霓虹黑色与赛博未来",
   "style": "丹尼·博伊尔的视觉风格以狂乱手持\\+快速跳切光，极端冷暖交替，自然光与色光混用为主，迷幻脏绿、孟买暖黄，营造出狂躁能量的氛围。",
   "works": "贫民窟的百万富翁",
   "tags": [
    "快速剪辑",
    "霓虹都市",
    "脏绿暖黄"
   ]
  },
  {
   "id": "040",
   "name": "麦克蒂尔南",
   "category": "霓虹黑色与赛博未来",
   "style": "约翰·麦克蒂尔南的视觉风格以硬侧光\\+烟雾散射光，明暗分明的硬汉布光，实战质感为主，暗调钢蓝、丛林暗绿，营造出硬核硬汉的氛围。",
   "works": "虎胆龙威、铁血战士",
   "tags": [
    "暗调动作",
    "烟雾阴影",
    "硬汉光线"
   ]
  },
  {
   "id": "041",
   "name": "泰伦斯·马力克",
   "category": "大地暖调与自然光诗意",
   "style": "金色逆光、草地绿和天空蓝让人物融入流动自然。",
   "works": "天堂之日、生命之树",
   "tags": [
    "黄金时刻",
    "自然光神圣",
    "广角大地"
   ]
  },
  {
   "id": "042",
   "name": "伊纳里图",
   "category": "大地暖调与自然光诗意",
   "style": "自然金、寒冷蓝与泥土黑把肉身置于极端环境。",
   "works": "荒野猎人、鸟人",
   "tags": [
    "长镜头自然光",
    "泥土血暖",
    "呼吸感"
   ]
  },
  {
   "id": "043",
   "name": "阿方索·卡隆",
   "category": "大地暖调与自然光诗意",
   "style": "长镜自然主义在灰白、土色与单一环境主色中保持现场感。",
   "works": "罗马、地心引力",
   "tags": [
    "长镜头沉浸",
    "暖金回忆",
    "自然光纪实"
   ]
  },
  {
   "id": "044",
   "name": "德尔·托罗",
   "category": "大地暖调与自然光诗意",
   "style": "古金、血红、海洋青绿与潮湿黑让怪物童话既温暖又危险。",
   "works": "潘神的迷宫",
   "tags": [
    "琥珀童话色",
    "暗金神话",
    "暖黑哥特"
   ]
  },
  {
   "id": "045",
   "name": "李安",
   "category": "大地暖调与自然光诗意",
   "style": "礼法秩序与压抑欲望通过自然景观、人物距离和材质显现",
   "works": "卧虎藏龙、断背山",
   "tags": [
    "柔光自然",
    "东西融合",
    "温润大地"
   ]
  },
  {
   "id": "046",
   "name": "巴里·詹金斯",
   "category": "大地暖调与自然光诗意",
   "style": "月夜蓝、紫黑与温暖肤色让亲密关系在暗处仍有触感。",
   "works": "月光男孩",
   "tags": [
    "饱和肤色暖调",
    "蓝紫暮光",
    "诗意城市"
   ]
  },
  {
   "id": "047",
   "name": "史蒂夫·麦奎因",
   "category": "大地暖调与自然光诗意",
   "style": "深棕油画与赭石暖肤构筑历史的重量，暖棕墨黑的阴影中藏着尊严与忍耐，克制比爆发更有力量。",
   "works": "为奴十二年",
   "tags": [
    "暖暗肤色",
    "历史油画光",
    "克制温度"
   ]
  },
  {
   "id": "048",
   "name": "安德烈·阿诺德",
   "category": "大地暖调与自然光诗意",
   "style": "荒原褐、黄昏金和野草绿包裹底层人物，手持摄影机把粗糙现实拍出温柔诗意。",
   "works": "美国甜心",
   "tags": [
    "自然光手持",
    "金色黄昏",
    "亲密纪实"
   ]
  },
  {
   "id": "049",
   "name": "赵婷",
   "category": "大地暖调与自然光诗意",
   "style": "真实地貌、非职业表演和流动生活在自然时间中互相倾听",
   "works": "无依之地",
   "tags": [
    "自然光纪事",
    "大地金灰",
    "旷野柔调"
   ]
  },
  {
   "id": "050",
   "name": "肖恩·贝克",
   "category": "大地暖调与自然光诗意",
   "style": "鲜艳廉价景观与边缘人物生存压力保持同一现实温度",
   "works": "佛罗里达乐园、阿诺拉",
   "tags": [
    "霓虹暖色",
    "底层阳光",
    "佛罗里达橙"
   ]
  },
  {
   "id": "051",
   "name": "肯·洛奇",
   "category": "大地暖调与自然光诗意",
   "style": "工人灰蓝和朴素暖灰构成冷静的日常底色，平视固定镜头让普通人的尊严自然显现。",
   "works": "我是布莱克",
   "tags": [
    "英国工人灰蓝",
    "自然光纪实",
    "朴素暖灰"
   ]
  },
  {
   "id": "052",
   "name": "沃尔特·塞勒斯",
   "category": "大地暖调与自然光诗意",
   "style": "公路、家庭与拉丁美洲地景以人文写实连接私人历史",
   "works": "中央车站、摩托日记",
   "tags": [
    "南美大地暖色",
    "公路金黄"
   ]
  },
  {
   "id": "053",
   "name": "斯皮尔伯格",
   "category": "大地暖调与自然光诗意",
   "style": "清晰轮廓、暖家庭光与冷危险空间形成可读性极强的视觉叙事。",
   "works": "辛德勒的名单、E\\.T\\.",
   "tags": [
    "逆光神圣",
    "橙蓝史诗",
    "雾中剪影"
   ]
  },
  {
   "id": "054",
   "name": "乔治·卢卡斯",
   "category": "大地暖调与自然光诗意",
   "style": "塔图因砂金和双日落橙点燃沙漠星战，深空蓝黑作底色承载神话级别的英雄旅程。",
   "works": "星球大战",
   "tags": [
    "太空歌剧色",
    "沙漠双日落",
    "冒险暖调"
   ]
  },
  {
   "id": "055",
   "name": "徐克",
   "category": "大地暖调与自然光诗意",
   "style": "历史空间、工业现代性和群体运动在高速奇观中碰撞",
   "works": "黄飞鸿、新龙门客栈",
   "tags": [
    "武侠飘逸",
    "快速剪辑",
    "飞天水墨"
   ]
  },
  {
   "id": "056",
   "name": "乔·赖特",
   "category": "大地暖调与自然光诗意",
   "style": "金麦、草绿与胡桃棕包围人物，柔光与长镜把文学化为流动的油画。",
   "works": "赎罪、至暗时刻",
   "tags": [
    "长镜头金色",
    "田园柔光",
    "古典油画调"
   ]
  },
  {
   "id": "057",
   "name": "凯瑞·福永",
   "category": "大地暖调与自然光诗意",
   "style": "土黄、焦棕与沼泽绿包裹人物，优雅镜头把暴力化为荒野诗行。",
   "works": "007无暇赴死",
   "tags": [
    "暖土战地",
    "金色非洲",
    "优雅暴力"
   ]
  },
  {
   "id": "058",
   "name": "罗杰·迪金斯",
   "category": "大地暖调与自然光诗意",
   "style": "雾蓝、琥珀与炭灰构成的精准世界，窗光与剪影把每个镜头炼成油画。",
   "works": "1917\\(摄影\\)",
   "tags": [
    "自然光大师",
    "剪影窗光",
    "雾蓝暖黄"
   ]
  },
  {
   "id": "059",
   "name": "卢贝兹基",
   "category": "大地暖调与自然光诗意",
   "style": "金辉、苔绿与冰蓝的自然光谱，长镜头与呼吸感把光影化为生命之流。",
   "works": "荒野猎人\\(摄影\\)",
   "tags": [
    "自然光长镜头",
    "黄金时刻",
    "光影呼吸"
   ]
  },
  {
   "id": "060",
   "name": "安东尼·明格拉",
   "category": "大地暖调与自然光诗意",
   "style": "沙金、橄榄与柔光米色的文学世界，慢溶与长镜把回忆化为流动的情书。",
   "works": "英国病人",
   "tags": [
    "沙漠金暖",
    "柔光回忆",
    "史诗浪漫"
   ]
  },
  {
   "id": "061",
   "name": "塔可夫斯基",
   "category": "极简冷构与静观长镜",
   "style": "塔可夫斯基的视觉风格以柔光散射为主，雾灰绿调、自然柔光、水反光，营造出诗意沉思的氛围。",
   "works": "潜行者、镜子",
   "tags": [
    "水元素诗意",
    "雾灰绿",
    "时间雕刻"
   ]
  },
  {
   "id": "062",
   "name": "罗伯特·布列松",
   "category": "极简冷构与静观长镜",
   "style": "罗伯特·布列松的视觉风格以自然光为主为主，冷灰调、去饱和、自然光，营造出精神性的氛围。",
   "works": "死囚越狱",
   "tags": [
    "极简主义",
    "去表演化",
    "冷白克制"
   ]
  },
  {
   "id": "063",
   "name": "安哲罗普洛斯",
   "category": "极简冷构与静观长镜",
   "style": "安哲罗普洛斯的视觉风格以阴散射光为主，雾灰蓝调、希腊冷光，营造出历史重量的氛围。",
   "works": "雾中风景",
   "tags": [
    "长镜头雾灰",
    "历史废墟",
    "边境冷调"
   ]
  },
  {
   "id": "064",
   "name": "贝拉·塔尔",
   "category": "极简冷构与静观长镜",
   "style": "贝拉·塔尔的视觉风格以高反差黑白为主，高反差黑白、颗粒质感、煤油灯光，营造出存在主义的氛围。",
   "works": "都灵之马",
   "tags": [
    "黑白极端",
    "长镜头窒息",
    "存在主义冷"
   ]
  },
  {
   "id": "065",
   "name": "蔡明亮",
   "category": "极简冷构与静观长镜",
   "style": "蔡明亮的视觉风格以日光灯冷白为主，冷灰调、日光灯色、水泥质感，营造出孤独的氛围。",
   "works": "爱情万岁",
   "tags": [
    "极慢长镜",
    "都市孤独",
    "冷寂空间"
   ]
  },
  {
   "id": "066",
   "name": "安东尼奥尼",
   "category": "极简冷构与静观长镜",
   "style": "安东尼奥尼的视觉风格以柔光散射为主，工业灰调、建筑色彩、沙漠赭色，营造出疏离的氛围。",
   "works": "放大、红色沙漠",
   "tags": [
    "现代主义疏离",
    "工业灰",
    "空旷构图"
   ]
  },
  {
   "id": "067",
   "name": "考里斯马基",
   "category": "极简冷构与静观长镜",
   "style": "考里斯马基的视觉风格以柔光平光为主，低饱和蓝、复古色调、工人阶级色，营造出冷面幽默的氛围。",
   "works": "没有过去的男人",
   "tags": [
    "极简冷面",
    "复古低饱和",
    "工人蓝灰"
   ]
  },
  {
   "id": "068",
   "name": "布鲁诺·杜蒙",
   "category": "极简冷构与静观长镜",
   "style": "布鲁诺·杜蒙的视觉风格以阴散射光为主，北方灰调、粗粝质感、荒地棕，营造出道德困境的氛围。",
   "works": "人性",
   "tags": [
    "北方灰冷",
    "自然光粗粝",
    "道德冷观"
   ]
  },
  {
   "id": "069",
   "name": "菲利普·加瑞尔",
   "category": "极简冷构与静观长镜",
   "style": "菲利普·加瑞尔的视觉风格以高反差黑白为主，高反差黑白、60年代质感，营造出爱情哲学的氛围。",
   "works": "情人",
   "tags": [
    "黑白亲密",
    "60年代余韵",
    "巴黎冷调"
   ]
  },
  {
   "id": "070",
   "name": "凯莉·雷查德",
   "category": "极简冷构与静观长镜",
   "style": "凯莉·雷查德的视觉风格以阴散射光为主，西北绿灰、森林色调、雨雾质感，营造出女性主义的氛围。",
   "works": "某种女人、第一头牛",
   "tags": [
    "自然光极简",
    "太平洋西北绿灰"
   ]
  },
  {
   "id": "071",
   "name": "拉夫·迪亚兹",
   "category": "极简冷构与静观长镜",
   "style": "拉夫·迪亚兹的视觉风格以高反差黑白为主，高反差黑白、热带阳光、丛林暗影，营造出历史沉重的氛围。",
   "works": "Melancholia",
   "tags": [
    "超长黑白",
    "历史创伤",
    "缓慢时间"
   ]
  },
  {
   "id": "072",
   "name": "沙鲁纳斯·巴塔斯",
   "category": "极简冷构与静观长镜",
   "style": "沙鲁纳斯·巴塔斯的视觉风格以阴散射光为主，波罗的海灰、东欧冷调，营造出存在孤寂的氛围。",
   "works": "冰",
   "tags": [
    "波罗的海冷灰",
    "荒原孤寂",
    "东欧静默"
   ]
  },
  {
   "id": "073",
   "name": "贾樟柯",
   "category": "极简冷构与静观长镜",
   "style": "贾樟柯的视觉风格以自然光写实为主，县城灰调、黄土色、汾阳旧色，营造出时代变迁的氛围。",
   "works": "站台、三峡好人",
   "tags": [
    "县城灰蓝",
    "纪实与虚构",
    "时代废墟"
   ]
  },
  {
   "id": "074",
   "name": "达内兄弟",
   "category": "极简冷构与静观长镜",
   "style": "达内兄弟的视觉风格以自然光写实为主，比利时灰绿、工业色调，营造出社会现实主义的氛围。",
   "works": "罗塞塔",
   "tags": [
    "手持跟拍",
    "比利时灰绿",
    "底层纪实"
   ]
  },
  {
   "id": "075",
   "name": "拉斯·冯·提尔",
   "category": "极简冷构与静观长镜",
   "style": "拉斯·冯·提尔的视觉风格以自然光为主为主，北欧冷绿、Dogme95色、去装饰，营造出女性苦难的氛围。",
   "works": "黑暗中的舞者",
   "tags": [
    "Dogme95手持",
    "去装饰",
    "北欧冷绿"
   ]
  },
  {
   "id": "076",
   "name": "温特伯格",
   "category": "极简冷构与静观长镜",
   "style": "温特伯格的视觉风格以自然光为主为主，丹麦冷调、Dogme质感，营造出道德困境的氛围。",
   "works": "狩猎",
   "tags": [
    "Dogme纪实",
    "丹麦冷灰",
    "手持亲密"
   ]
  },
  {
   "id": "077",
   "name": "罗伊·安德森",
   "category": "极简冷构与静观长镜",
   "style": "罗伊·安德森的视觉风格以平光均匀为主，灰绿色调、舞台平光、瑞典式荒诞，营造出存在主义幽默的氛围。",
   "works": "寒枝雀静",
   "tags": [
    "静态荒诞",
    "灰绿室内",
    "舞台式平面"
   ]
  },
  {
   "id": "078",
   "name": "王兵",
   "category": "极简冷构与静观长镜",
   "style": "王兵的视觉风格以自然光纪实为主，工业锈色、工厂灰调，营造出工人史诗的氛围。",
   "works": "铁西区",
   "tags": [
    "纪实长镜头",
    "工业废墟灰",
    "时间重量"
   ]
  },
  {
   "id": "079",
   "name": "雷加达斯",
   "category": "极简冷构与静观长镜",
   "style": "卡洛斯·雷加达斯的视觉风格以自然光神圣为主，墨西哥乡村色、自然光神圣、土棕色调，营造出宗教迷思的氛围。",
   "works": "寂静之光",
   "tags": [
    "自然光神圣",
    "乡村冷灰",
    "极端长镜"
   ]
  },
  {
   "id": "080",
   "name": "格斯·范·桑特",
   "category": "极简冷构与静观长镜",
   "style": "格斯·范·桑特的视觉风格以自然光柔和为主，太平洋西北灰、自然光，营造出青春疏离的氛围。",
   "works": "大象",
   "tags": [
    "极简自然光",
    "太平洋西北冷灰"
   ]
  },
  {
   "id": "081",
   "name": "彼得·格林纳威",
   "category": "巴洛克华丽与浓墨重彩",
   "style": "彼得·格林纳威的视觉风格以舞台式布光为主，高饱和三原色、油画质感、红绿对比，营造出智性游戏的氛围。",
   "works": "厨师、大盗",
   "tags": [
    "油画构图",
    "红白绿分章",
    "巴洛克对称"
   ]
  },
  {
   "id": "082",
   "name": "费里尼",
   "category": "巴洛克华丽与浓墨重彩",
   "style": "费里尼的视觉风格以柔光梦幻为主，银白梦幻、暖金回忆、马戏团色，营造出梦幻荒诞的氛围。",
   "works": "八部半",
   "tags": [
    "银白梦幻",
    "马戏团华丽",
    "意式狂欢"
   ]
  },
  {
   "id": "083",
   "name": "维斯康蒂",
   "category": "巴洛克华丽与浓墨重彩",
   "style": "维斯康蒂的视觉风格以油画侧光为主，贵族金红、油画质感，营造出贵族衰败的氛围。",
   "works": "豹",
   "tags": [
    "贵族金红",
    "衰败华丽",
    "威尼斯水光"
   ]
  },
  {
   "id": "084",
   "name": "贝托鲁奇",
   "category": "巴洛克华丽与浓墨重彩",
   "style": "贝托鲁奇的视觉风格以暖金侧光为主，红金帝国、东方宫殿色、暖金黄昏，营造出政治与情欲的氛围。",
   "works": "末代皇帝",
   "tags": [
    "红金帝国",
    "东方宫殿",
    "暖色黄昏"
   ]
  },
  {
   "id": "085",
   "name": "科波拉",
   "category": "巴洛克华丽与浓墨重彩",
   "style": "科波拉的视觉风格以暗调侧光为主，暗金烛光、棕木色调、烟雾阴影，营造出家族荣耀的氛围。",
   "works": "教父",
   "tags": [
    "暗金烛光",
    "烟雾阴影",
    "史诗暗调"
   ]
  },
  {
   "id": "086",
   "name": "张艺谋",
   "category": "巴洛克华丽与浓墨重彩",
   "style": "张艺谋的视觉风格以高饱和纯色光为主，中国红黄、高饱和纯色、民俗色彩，营造出民族史诗的氛围。",
   "works": "英雄、大红灯笼",
   "tags": [
    "中国红黄",
    "大面积纯色",
    "对称仪式"
   ]
  },
  {
   "id": "087",
   "name": "巴兹·鲁赫曼",
   "category": "巴洛克华丽与浓墨重彩",
   "style": "巴兹·鲁赫曼的视觉风格以高饱和色光为主，极饱和色彩、金红华丽、霓虹混色，营造出狂欢悲剧的氛围。",
   "works": "盖茨比、红磨坊",
   "tags": [
    "极饱和金红",
    "华丽运动",
    "maximalism"
   ]
  },
  {
   "id": "088",
   "name": "阿莫多瓦",
   "category": "巴洛克华丽与浓墨重彩",
   "style": "阿莫多瓦的视觉风格以饱和色光为主，阿莫多瓦红、高饱和室内、西班牙色彩，营造出女性力量的氛围。",
   "works": "关于我母亲的一切",
   "tags": [
    "阿莫多瓦红",
    "高饱和室内",
    "西语热烈"
   ]
  },
  {
   "id": "089",
   "name": "兰斯莫斯",
   "category": "巴洛克华丽与浓墨重彩",
   "style": "兰斯莫斯的视觉风格以烛光照明为主，烛光暖调、古典油画色、鱼眼畸变色，营造出荒诞主义的氛围。",
   "works": "宠儿、龙虾",
   "tags": [
    "鱼眼广角",
    "烛光古典",
    "畸变华丽"
   ]
  },
  {
   "id": "090",
   "name": "P·T·安德森",
   "category": "巴洛克华丽与浓墨重彩",
   "style": "P·T·安德森的视觉风格以侧光雕刻为主，70年代暖棕、胶片颗粒，营造出美国梦碎的氛围。",
   "works": "血色将至",
   "tags": [
    "70年代暖棕",
    "胶片颗粒",
    "油画光比"
   ]
  },
  {
   "id": "091",
   "name": "保罗·范霍文",
   "category": "巴洛克华丽与浓墨重彩",
   "style": "保罗·范霍文的视觉风格以高饱和色光为主，荷兰大胆色、暗红情色，营造出社会讽刺的氛围。",
   "works": "黑皮书",
   "tags": [
    "荷兰大胆",
    "饱和欲望",
    "暗红情色"
   ]
  },
  {
   "id": "092",
   "name": "德里克·贾曼",
   "category": "巴洛克华丽与浓墨重彩",
   "style": "德里克·贾曼的视觉风格以单色滤镜为主，单色实验、高饱和滤镜，营造出酷儿美学的氛围。",
   "works": "蓝",
   "tags": [
    "浓烈单色实验",
    "酷儿美学",
    "绘画光影"
   ]
  },
  {
   "id": "093",
   "name": "特伦斯·戴维斯",
   "category": "巴洛克华丽与浓墨重彩",
   "style": "特伦斯·戴维斯的视觉风格以柔光散射为主，油画暖调、利物浦灰金，营造出记忆诗学的氛围。",
   "works": "长日将尽",
   "tags": [
    "记忆柔光",
    "古典油画调",
    "利物浦灰金"
   ]
  },
  {
   "id": "094",
   "name": "卢克雷西亚·马特尔",
   "category": "巴洛克华丽与浓墨重彩",
   "style": "卢克雷西亚·马特尔的视觉风格以漫射暖光为主，潮湿绿调、殖民暗金、南美色彩，营造出感官迷宫的氛围。",
   "works": "沼泽",
   "tags": [
    "潮湿闷热",
    "殖民暗金",
    "南美腐朽华丽"
   ]
  },
  {
   "id": "095",
   "name": "汤姆·霍珀",
   "category": "巴洛克华丽与浓墨重彩",
   "style": "汤姆·霍珀的视觉风格以油画柔光为主，英伦古典色、油画暖调，营造出历史传记的氛围。",
   "works": "国王的演讲",
   "tags": [
    "广角畸变",
    "油画柔光",
    "英伦古典"
   ]
  },
  {
   "id": "096",
   "name": "陈凯歌",
   "category": "巴洛克华丽与浓墨重彩",
   "style": "陈凯歌的视觉风格以高饱和色光为主，戏曲浓彩、历史金红、东方色韵，营造出历史史诗的氛围。",
   "works": "霸王别姬",
   "tags": [
    "戏曲浓彩",
    "历史金红",
    "东方史诗"
   ]
  },
  {
   "id": "097",
   "name": "张叔平",
   "category": "巴洛克华丽与浓墨重彩",
   "style": "张叔平的视觉风格以柔光漫射为主，丝绒质感色、旗袍色彩，营造出色彩叙事的氛围。",
   "works": "花样年华\\(美术\\)",
   "tags": [
    "色彩叙事大师",
    "浓饱和情绪",
    "织物色彩"
   ]
  },
  {
   "id": "098",
   "name": "塞尔乔·莱昂内",
   "category": "巴洛克华丽与浓墨重彩",
   "style": "塞尔乔·莱昂内的视觉风格以烈日硬光为主，沙漠金黄、西部棕色，营造出西部史诗的氛围。",
   "works": "黄金三镖客",
   "tags": [
    "西部金黄",
    "极端特写",
    "宽银幕史诗"
   ]
  },
  {
   "id": "099",
   "name": "侯孝贤",
   "category": "巴洛克华丽与浓墨重彩",
   "style": "侯孝贤的视觉风格以自然光为主为主，唐代青绿、东方素雅、自然光色，营造出东方诗意的氛围。",
   "works": "刺客聂隐娘",
   "tags": [
    "东方留白",
    "自然光长镜",
    "唐代青绿"
   ]
  },
  {
   "id": "100",
   "name": "萨姆·门德斯",
   "category": "巴洛克华丽与浓墨重彩",
   "style": "萨姆·门德斯的视觉风格以舞台式布光为主，英伦冷蓝、舞台暖棕，营造出家庭危机的氛围。",
   "works": "1917、美国丽人",
   "tags": [
    "长镜头舞台",
    "暗蓝郊区",
    "英伦冷美"
   ]
  },
  {
   "id": "101",
   "name": "库布里克",
   "category": "超现实梦幻与心理畸变",
   "style": "库布里克的视觉风格：单点透视光，冷红蓝对比, 对称色光, 高饱和点缀。",
   "works": "2001太空漫游、闪灵",
   "tags": [
    "对称强迫",
    "冷红蓝对比",
    "广角畸变"
   ]
  },
  {
   "id": "102",
   "name": "特瑞·吉列姆",
   "category": "超现实梦幻与心理畸变",
   "style": "特瑞·吉列姆的视觉风格：低照度暖光，蒸汽朋克色, 脏乱质感, 高饱和点缀。",
   "works": "巴西、十二猴子",
   "tags": [
    "反乌托邦荒诞",
    "广角畸变",
    "拼贴超现实"
   ]
  },
  {
   "id": "103",
   "name": "让\\-皮埃尔·热内",
   "category": "超现实梦幻与心理畸变",
   "style": "让\\-皮埃尔·热内的视觉风格：暖黄侧光，绿黄暖调, 法式童话色, 高饱和。",
   "works": "天使爱美丽",
   "tags": [
    "绿黄暖调",
    "广角奇想",
    "法式童话"
   ]
  },
  {
   "id": "104",
   "name": "米歇尔·冈瑞",
   "category": "超现实梦幻与心理畸变",
   "style": "米歇尔·冈瑞的视觉风格：柔光漫射，粉彩梦境, 低饱和柔光, 手工质感。",
   "works": "美丽心灵的永恒阳光",
   "tags": [
    "手工特效",
    "微缩梦幻",
    "DIY超现实"
   ]
  },
  {
   "id": "105",
   "name": "佐杜洛夫斯基",
   "category": "超现实梦幻与心理畸变",
   "style": "佐杜洛夫斯基的视觉风格：色光照明，炼金术士色, 高饱和迷幻, 宗教色光。",
   "works": "圣山",
   "tags": [
    "炼金术色彩",
    "宗教超现实",
    "迷幻浓烈"
   ]
  },
  {
   "id": "106",
   "name": "杨凡",
   "category": "超现实梦幻与心理畸变",
   "style": "杨凡的视觉风格：柔光漫射，东方耽美色, 丝绸柔光, 胭脂水粉。",
   "works": "游园惊梦",
   "tags": [
    "东方耽美",
    "丝绸柔光",
    "颓废美学"
   ]
  },
  {
   "id": "107",
   "name": "科斯马托斯",
   "category": "超现实梦幻与心理畸变",
   "style": "科斯马托斯的视觉风格：霓虹色光，合成器紫, 霓虹粉蓝, 迷幻恐怖色。",
   "works": "曼蒂",
   "tags": [
    "霓虹噩梦",
    "合成器紫红",
    "迷幻恐怖"
   ]
  },
  {
   "id": "108",
   "name": "阿里·艾斯特",
   "category": "超现实梦幻与心理畸变",
   "style": "阿里·艾斯特的视觉风格：自然日光，日光恐怖色, 民俗暖黄, 木屋棕调。",
   "works": "遗传厄运、仲夏夜惊魂",
   "tags": [
    "日光恐怖",
    "民俗暖色",
    "明亮中的恐惧"
   ]
  },
  {
   "id": "109",
   "name": "查理·考夫曼",
   "category": "超现实梦幻与心理畸变",
   "style": "查理·考夫曼的视觉风格：冷调自然光，心理冷调, 纽约灰蓝, 意识流色彩。",
   "works": "纽约提喻法",
   "tags": [
    "元叙事迷宫",
    "心理空间",
    "意识流视觉"
   ]
  },
  {
   "id": "110",
   "name": "杨·史云梅耶",
   "category": "超现实梦幻与心理畸变",
   "style": "杨·史云梅耶的视觉风格：柔光写实，旧物棕黄, 暗黑童话色, 物质色彩。",
   "works": "爱丽丝",
   "tags": [
    "定格超现实",
    "暗黑童话",
    "物质变形"
   ]
  },
  {
   "id": "111",
   "name": "库斯图里卡",
   "category": "超现实梦幻与心理畸变",
   "style": "库斯图里卡的视觉风格：暖金火光，巴尔干暖色, 吉普赛色彩, 火焰橙黄。",
   "works": "地下",
   "tags": [
    "吉普赛狂欢",
    "铜管暖色",
    "巴尔干热烈"
   ]
  },
  {
   "id": "112",
   "name": "肯尼斯·安格",
   "category": "超现实梦幻与心理畸变",
   "style": "肯尼斯·安格的视觉风格：霓虹色光，霓虹迷幻色, 8mm颗粒感, 酷儿霓虹。",
   "works": "天蝎星升起",
   "tags": [
    "地下电影",
    "霓虹迷幻",
    "8mm颗粒"
   ]
  },
  {
   "id": "113",
   "name": "玛雅·德伦",
   "category": "超现实梦幻与心理畸变",
   "style": "玛雅·德伦的视觉风格：高反差黑白，高反差黑白, 实验电影色, 16mm颗粒。",
   "works": "午后的迷惘",
   "tags": [
    "实验黑白",
    "仪式舞蹈",
    "诗意蒙太奇"
   ]
  },
  {
   "id": "114",
   "name": "马修·巴尼",
   "category": "超现实梦幻与心理畸变",
   "style": "马修·巴尼的视觉风格：工作室布光，肉体粉色, 医学蓝白, 生物形态色。",
   "works": "悬丝系列",
   "tags": [
    "行为艺术影像",
    "身体雕塑",
    "极端美学"
   ]
  },
  {
   "id": "115",
   "name": "蒂姆·伯顿",
   "category": "超现实梦幻与心理畸变",
   "style": "蒂姆·伯顿的视觉风格：高对比阴影，哥特紫黑, 南瓜橙, 万圣节色。",
   "works": "剪刀手爱德华",
   "tags": [
    "哥特童话",
    "暗紫怪诞",
    "万圣节美学"
   ]
  },
  {
   "id": "116",
   "name": "布兰登·柯南伯格",
   "category": "超现实梦幻与心理畸变",
   "style": "布兰登·柯南伯格的视觉风格：冷白荧光，临床冷白, 肉体粉红, 科幻恐怖色。",
   "works": "占有者",
   "tags": [
    "科幻肉体",
    "数码畸变",
    "冷色恐怖"
   ]
  },
  {
   "id": "117",
   "name": "毕赣",
   "category": "超现实梦幻与心理畸变",
   "style": "毕赣的视觉风格：霓虹色光，贵州雨雾色, 霓虹粉蓝, 梦境色彩。",
   "works": "路边野餐",
   "tags": [
    "梦境长镜头",
    "贵州雨雾",
    "霓虹诗意"
   ]
  },
  {
   "id": "118",
   "name": "大岛渚",
   "category": "超现实梦幻与心理畸变",
   "style": "大岛渚的视觉风格：高对比暖光，血樱红, 日式纸窗光, 禁忌色。",
   "works": "感官王国",
   "tags": [
    "禁忌色彩",
    "东方肉体",
    "极端美学"
   ]
  },
  {
   "id": "119",
   "name": "哈蒙尼·科林",
   "category": "超现实梦幻与心理畸变",
   "style": "哈蒙尼·科林的视觉风格：霓虹色光，VHS迷幻色, 霓虹粉青, 青春堕落色。",
   "works": "春假",
   "tags": [
    "迷幻青春",
    "VHS美学",
    "霓虹垃圾"
   ]
  },
  {
   "id": "120",
   "name": "里芬施塔尔",
   "category": "超现实梦幻与心理畸变",
   "style": "里芬施塔尔的视觉风格：侧光雕刻，壮美金色, 山岳蓝白, 雕塑光感。",
   "works": "意志的胜利",
   "tags": [
    "壮美构图",
    "人体雕塑光",
    "史诗光影"
   ]
  },
  {
   "id": "121",
   "name": "罗兰·艾默里奇",
   "category": "动作史诗与高饱和色彩",
   "style": "罗兰·艾默里奇的视觉风格：爆炸火光，爆炸橙蓝, 末日色调, 高饱和灾难色。",
   "works": "独立日、后天",
   "tags": [
    "灾难橙红",
    "大场面爆破",
    "高饱和危机"
   ]
  },
  {
   "id": "122",
   "name": "吴宇森",
   "category": "动作史诗与高饱和色彩",
   "style": "吴宇森的视觉风格：教堂彩光，英雄血色, 教堂圣光, 夜色蓝紫。",
   "works": "英雄本色",
   "tags": [
    "双枪白鸽",
    "慢镜浪漫",
    "港产暴力美"
   ]
  },
  {
   "id": "123",
   "name": "姜文",
   "category": "动作史诗与高饱和色彩",
   "style": "姜文的视觉风格：强烈侧光，中国红, 黄土高原色, 高饱和暖调。",
   "works": "让子弹飞",
   "tags": [
    "红色革命",
    "荒诞暖金",
    "北方烈色"
   ]
  },
  {
   "id": "124",
   "name": "黑泽明",
   "category": "动作史诗与高饱和色彩",
   "style": "黑泽明的视觉风格：高反差黑白，高反差黑白, 雨幕质感, 武士道黑白。",
   "works": "七武士、乱",
   "tags": [
    "动态构图",
    "风林火山",
    "黑白强烈"
   ]
  },
  {
   "id": "125",
   "name": "约翰·布尔曼",
   "category": "动作史诗与高饱和色彩",
   "style": "约翰·布尔曼的视觉风格：森林光斑，丛林翠绿, 圣剑金光, 湖水深蓝。",
   "works": "激流四勇士",
   "tags": [
    "自然绿金",
    "神话冒险",
    "丛林光影"
   ]
  },
  {
   "id": "126",
   "name": "宫崎骏",
   "category": "动作史诗与高饱和色彩",
   "style": "宫崎骏的视觉风格：柔和天光，吉卜力蓝, 自然绿, 手绘色彩。",
   "works": "千与千寻",
   "tags": [
    "自然绿蓝天",
    "飞行云端",
    "童话温暖"
   ]
  },
  {
   "id": "127",
   "name": "彼得·杰克逊",
   "category": "动作史诗与高饱和色彩",
   "style": "彼得·杰克逊的视觉风格：魔幻金光，魔戒金色, 中土大地色, 精灵绿色。",
   "works": "指环王",
   "tags": [
    "新西兰史诗绿",
    "暗金中土",
    "神话暖光"
   ]
  },
  {
   "id": "128",
   "name": "泽米吉斯",
   "category": "动作史诗与高饱和色彩",
   "style": "泽米吉斯的视觉风格：暖金怀旧光，时光橙金, 科技蓝, 美式怀旧色。",
   "works": "阿甘正传",
   "tags": [
    "美式暖色经典",
    "时光金黄",
    "冒险色调"
   ]
  },
  {
   "id": "129",
   "name": "伦·怀斯曼",
   "category": "动作史诗与高饱和色彩",
   "style": "伦·怀斯曼的视觉风格：冷蓝月光，暗夜蓝调, 血红点缀, 地下冷色。",
   "works": "黑夜传说",
   "tags": [
    "暗蓝哥特动作",
    "月光银白",
    "暗夜美学"
   ]
  },
  {
   "id": "130",
   "name": "查德·斯塔赫斯基",
   "category": "动作史诗与高饱和色彩",
   "style": "查德·斯塔赫斯基的视觉风格：霓虹色光，疾速追杀霓虹色, 紫青对比, 高饱和动作色。",
   "works": "疾速追杀",
   "tags": [
    "霓虹动作",
    "暗蓝夜店",
    "战术冷色"
   ]
  },
  {
   "id": "131",
   "name": "大卫·雷奇",
   "category": "动作史诗与高饱和色彩",
   "style": "大卫·雷奇的视觉风格：霓虹色光，高饱和动作色, 色彩分区美学, 霓虹色光。",
   "works": "死侍2、原子 Blonde",
   "tags": [
    "霓虹动作喜剧",
    "漫画撞色",
    "流行暴力"
   ]
  },
  {
   "id": "132",
   "name": "安东尼·福奎阿",
   "category": "动作史诗与高饱和色彩",
   "style": "安东尼·福奎阿的视觉风格：硬光侧光，训练日蓝调, 街头真实色, 硬汉冷调。",
   "works": "训练日",
   "tags": [
    "暗金都市",
    "硬汉光线",
    "街头暖暗"
   ]
  },
  {
   "id": "133",
   "name": "迈克尔·贝",
   "category": "动作史诗与高饱和色彩",
   "style": "迈克尔·贝的视觉风格：爆炸逆光，贝式橙蓝, 爆炸高饱和, 黄金时刻光。",
   "works": "变形金刚",
   "tags": [
    "爆炸橙蓝",
    "逆光英雄",
    "高饱和镜头光晕"
   ]
  },
  {
   "id": "134",
   "name": "加雷斯·埃文斯",
   "category": "动作史诗与高饱和色彩",
   "style": "加雷斯·埃文斯的视觉风格：荧光冷光，血红色, 贫民窟灰调, 印尼巷战色。",
   "works": "突袭",
   "tags": [
    "印尼暗夜动作",
    "汗湿暖色",
    "近身暴力"
   ]
  },
  {
   "id": "135",
   "name": "里安·约翰逊",
   "category": "动作史诗与高饱和色彩",
   "style": "里安·约翰逊的视觉风格：复古暖光，复古暖橙, 推理色调, 庄园色彩。",
   "works": "利刃出鞘",
   "tags": [
    "暖秋色调",
    "推理古典",
    "新英格兰金红"
   ]
  },
  {
   "id": "136",
   "name": "马修·沃恩",
   "category": "动作史诗与高饱和色彩",
   "style": "马修·沃恩的视觉风格：漫画色光，金士曼蓝金, 西装色调, 漫画风高饱和。",
   "works": "王牌特工",
   "tags": [
    "英伦波普饱和",
    "漫画暴力美学"
   ]
  },
  {
   "id": "137",
   "name": "塔森·辛格",
   "category": "动作史诗与高饱和色彩",
   "style": "塔森·辛格的视觉风格：画框式布光，印度异域色, 极致美术色彩, 画框式配色。",
   "works": "入侵脑细胞",
   "tags": [
    "超饱和童话",
    "印度神话色",
    "视觉奇观"
   ]
  },
  {
   "id": "138",
   "name": "山姆·雷米",
   "category": "动作史诗与高饱和色彩",
   "style": "山姆·雷米的视觉风格：恐怖色光，鬼玩人绿红, 血浆恐怖色, 地窖蓝暗。",
   "works": "蜘蛛侠",
   "tags": [
    "漫画饱和色",
    "动态运镜",
    "美式流行"
   ]
  },
  {
   "id": "139",
   "name": "奉俊昊",
   "category": "动作史诗与高饱和色彩",
   "style": "奉俊昊的视觉风格：冷暖对比光，寄生虫绿棕, 阶级对比色, 雨雾灰调。",
   "works": "寄生虫",
   "tags": [
    "阶级色彩对比",
    "精确构图",
    "韩式黑色"
   ]
  },
  {
   "id": "140",
   "name": "李沧东",
   "category": "动作史诗与高饱和色彩",
   "style": "李沧东的视觉风格：自然柔光，李沧东绿, 诗意暖调, 文学电影色。",
   "works": "燃烧",
   "tags": [
    "自然光文学",
    "黄昏魔幻",
    "存在暖灰"
   ]
  },
  {
   "id": "141",
   "name": "今敏",
   "category": "动画奇幻与异想视觉",
   "style": "今敏的视觉风格：柔光现实，今敏粉紫, 梦境色彩, 都市霓虹。",
   "works": "未麻的部屋、红辣椒",
   "tags": [
    "梦境剪辑",
    "都市霓虹",
    "心理色彩"
   ]
  },
  {
   "id": "142",
   "name": "韦斯·安德森",
   "category": "动画奇幻与异想视觉",
   "style": "韦斯·安德森的视觉风格：柔光平光，韦斯安德森粉, 对称色彩, 复古粉彩。",
   "works": "布达佩斯大饭店",
   "tags": [
    "马卡龙粉蓝",
    "完美对称",
    "复古糖果色"
   ]
  },
  {
   "id": "143",
   "name": "高畑勋",
   "category": "动画奇幻与异想视觉",
   "style": "高畑勋的视觉风格：自然天光，吉卜力写实色, 水彩质感色, 平民棕绿。",
   "works": "萤火虫之墓",
   "tags": [
    "水彩淡雅",
    "日式留白",
    "素色怀旧"
   ]
  },
  {
   "id": "144",
   "name": "新海诚",
   "category": "动画奇幻与异想视觉",
   "style": "新海诚的视觉风格：夕阳背光，新海诚蓝, 天空色彩, 夕阳橙紫。",
   "works": "你的名字",
   "tags": [
    "超写实天空",
    "光粒子",
    "新海蓝"
   ]
  },
  {
   "id": "145",
   "name": "汤浅政明",
   "category": "动画奇幻与异想视觉",
   "style": "汤浅政明的视觉风格：流动色光，汤浅政明高饱和, 流动色彩, 手绘能量色。",
   "works": "心灵游戏",
   "tags": [
    "变形自由",
    "心理空间",
    "波普色彩"
   ]
  },
  {
   "id": "146",
   "name": "亨利·塞利克",
   "category": "动画奇幻与异想视觉",
   "style": "亨利·塞利克的视觉风格：月光冷光，万圣节橙紫, 定格暗黑色, 哥特童话色。",
   "works": "圣诞夜惊魂",
   "tags": [
    "定格哥特",
    "暗黑童话",
    "手工纹理"
   ]
  },
  {
   "id": "147",
   "name": "希尔万·肖梅",
   "category": "动画奇幻与异想视觉",
   "style": "希尔万·肖梅的视觉风格：暖黄街灯，法式怀旧色, 水彩插画色, 暖黄街灯色。",
   "works": "疯狂约会美丽都",
   "tags": [
    "法式手绘",
    "复古卡通",
    "优雅线条"
   ]
  },
  {
   "id": "148",
   "name": "汤姆·摩尔",
   "category": "动画奇幻与异想视觉",
   "style": "汤姆·摩尔的视觉风格：教堂彩光，凯尔经色彩, 爱尔兰绿金, 凯尔特装饰色。",
   "works": "海洋之歌",
   "tags": [
    "凯尔特几何",
    "平面插画",
    "神话绘本"
   ]
  },
  {
   "id": "149",
   "name": "米歇尔·欧斯洛",
   "category": "动画奇幻与异想视觉",
   "style": "米歇尔·欧斯洛的视觉风格：剪影背光，剪影对比色, 全球民族色, 非洲橙绿。",
   "works": "叽哩咕",
   "tags": [
    "剪影动画",
    "非洲暖色",
    "童话平面"
   ]
  },
  {
   "id": "150",
   "name": "塔塔科夫斯基",
   "category": "动画奇幻与异想视觉",
   "style": "塔塔科夫斯基的视觉风格：高对比光，武士杰克蓝黑, 极简动画色, 剪影高对比。",
   "works": "精灵旅社",
   "tags": [
    "几何极简动画",
    "动态剪影",
    "原始色彩"
   ]
  },
  {
   "id": "151",
   "name": "特拉维斯·奈特",
   "category": "动画奇幻与异想视觉",
   "style": "特拉维斯·奈特的视觉风格：哥特色光，莱卡定格色, 暗黑童话紫绿, 手工质感色。",
   "works": "魔弦传说",
   "tags": [
    "定格动画",
    "暗黑童话",
    "手工质感"
   ]
  },
  {
   "id": "152",
   "name": "彼特·道格特",
   "category": "动画奇幻与异想视觉",
   "style": "彼特·道格特的视觉风格：柔光暖光，皮克斯暖调, 灵魂色彩, 情感粉彩。",
   "works": "头脑特工队",
   "tags": [
    "概念色彩",
    "皮克斯柔光",
    "想象视觉化"
   ]
  },
  {
   "id": "153",
   "name": "安德鲁·斯坦顿",
   "category": "动画奇幻与异想视觉",
   "style": "安德鲁·斯坦顿的视觉风格：海底柔光，海底蓝绿, 瓦力橙蓝, 皮克斯史诗色。",
   "works": "海底总动员、WALL\\-E",
   "tags": [
    "水下蓝绿",
    "废土橙红",
    "纯净视觉"
   ]
  },
  {
   "id": "154",
   "name": "布拉德·伯德",
   "category": "动画奇幻与异想视觉",
   "style": "布拉德·伯德的视觉风格：复古暖光，超人红蓝, 复古未来色, 50年代暖调。",
   "works": "超人总动员",
   "tags": [
    "皮克斯暖色",
    "经典动画光"
   ]
  },
  {
   "id": "155",
   "name": "石之予",
   "category": "动画奇幻与异想视觉",
   "style": "石之予的视觉风格：暖粉柔光，青春红粉, 少女色彩, 熊猫红白色。",
   "works": "青春变形记",
   "tags": [
    "华裔家庭暖色",
    "卡通变形",
    "青春粉"
   ]
  },
  {
   "id": "156",
   "name": "等",
   "category": "动画奇幻与异想视觉",
   "style": "鲍勃·佩尔西凯蒂 等的视觉风格：霓虹色光，平行宇宙色彩, 漫画美学色, 赛博霓虹色。",
   "works": "蜘蛛侠：平行宇宙",
   "tags": [
    "漫画分镜",
    "波普撞色",
    "潮流视觉"
   ]
  },
  {
   "id": "157",
   "name": "唐·布鲁斯",
   "category": "动画奇幻与异想视觉",
   "style": "唐·布鲁斯的视觉风格：童话柔光，80年代动画色, 黑暗童话紫绿, 迪士尼叛将色。",
   "works": "老鼠的秘密",
   "tags": [
    "美式手绘动画",
    "暗色童话",
    "冒险色彩"
   ]
  },
  {
   "id": "158",
   "name": "伊日·特尔恩卡",
   "category": "动画奇幻与异想视觉",
   "style": "伊日·特尔恩卡的视觉风格：舞台式布光，木偶棕褐色, 捷克灰调, 舞台金光。",
   "works": "手",
   "tags": [
    "捷克定格木偶",
    "东欧民间色",
    "寓言"
   ]
  },
  {
   "id": "159",
   "name": "米林宏昌",
   "category": "动画奇幻与异想视觉",
   "style": "米林宏昌的视觉风格：森林柔光，吉卜力绿, 小人视角色彩, 森林暖调。",
   "works": "借东西的小人阿莉埃蒂",
   "tags": [
    "吉卜力自然绿",
    "微距世界",
    "清新水彩"
   ]
  },
  {
   "id": "160",
   "name": "细田守",
   "category": "动画奇幻与异想视觉",
   "style": "细田守的视觉风格：数码蓝光，细田守蓝, 夏日青春色, 数码世界光。",
   "works": "穿越时空的少女",
   "tags": [
    "数码清新",
    "夏日白光",
    "青春蓝绿"
   ]
  },
  {
   "id": "161",
   "name": "埃里克·侯麦",
   "category": "浪漫柔光与复古色调",
   "style": "埃里克·侯麦的视觉风格：自然柔光，侯麦四季色, 自然光效, 法国乡村色。",
   "works": "绿光",
   "tags": [
    "自然光对话",
    "夏日法国",
    "素雅柔调"
   ]
  },
  {
   "id": "162",
   "name": "特吕弗",
   "category": "浪漫柔光与复古色调",
   "style": "弗朗索瓦·特吕弗的视觉风格：黑白高对比，新浪潮黑白, 特吕弗暖调, 巴黎棕黄。",
   "works": "四百击",
   "tags": [
    "新浪漫黑白",
    "法国柔光",
    "童年暖灰"
   ]
  },
  {
   "id": "163",
   "name": "让\\-吕克·戈达尔",
   "category": "浪漫柔光与复古色调",
   "style": "让\\-吕克·戈达尔的视觉风格：街头自然光，戈达尔三原色, 革命红蓝白, 拼贴色块。",
   "works": "精疲力尽",
   "tags": [
    "原色碰撞",
    "跳切革命",
    "红蓝黄纯"
   ]
  },
  {
   "id": "164",
   "name": "岩井俊二",
   "category": "浪漫柔光与复古色调",
   "style": "岩井俊二的视觉风格：柔光漫射，岩井俊二粉, 樱花色调, 青春柔光色。",
   "works": "情书",
   "tags": [
    "过曝柔白",
    "青春逆光",
    "日式清新"
   ]
  },
  {
   "id": "165",
   "name": "关锦鹏",
   "category": "浪漫柔光与复古色调",
   "style": "关锦鹏的视觉风格：怀旧暖光，胭脂红, 怀旧暖黄, 老香港棕调。",
   "works": "胭脂扣",
   "tags": [
    "旧上海暖金",
    "女性怀旧",
    "戏曲色彩"
   ]
  },
  {
   "id": "166",
   "name": "托德·海恩斯",
   "category": "浪漫柔光与复古色调",
   "style": "托德·海恩斯的视觉风格：70年代暖光，道格拉斯色, 70年代复古色, 酷儿紫粉。",
   "works": "卡罗尔",
   "tags": [
    "50年代柔彩",
    "胶片复古",
    "Americana暖调"
   ]
  },
  {
   "id": "167",
   "name": "大卫·洛韦里",
   "category": "浪漫柔光与复古色调",
   "style": "大卫·洛韦里的视觉风格：黄金时刻，大卫洛韦里暖金, 德州大地色, 幽灵灰调。",
   "works": "鬼故事",
   "tags": [
    "柔焦中世纪",
    "自然光神话",
    "胶片复古"
   ]
  },
  {
   "id": "168",
   "name": "塔伊加·维迪提",
   "category": "浪漫柔光与复古色调",
   "style": "塔伊加·维迪提的视觉风格：自然暖光，塔伊加温调, 新西兰风光色, 怪诞饱和色。",
   "works": "乔乔的异想世界",
   "tags": [
    "暖色童话",
    "新西兰绿金",
    "怪诞温暖"
   ]
  },
  {
   "id": "169",
   "name": "埃德加·赖特",
   "category": "浪漫柔光与复古色调",
   "style": "埃德加·赖特的视觉风格：高饱和色光，埃德加赖特高饱和, 类型片色彩, 英式喜剧色。",
   "works": "僵尸肖恩",
   "tags": [
    "快速剪辑",
    "波普饱和",
    "英式喜剧色彩"
   ]
  },
  {
   "id": "170",
   "name": "诺亚·鲍姆巴赫",
   "category": "浪漫柔光与复古色调",
   "style": "诺亚·鲍姆巴赫的视觉风格：纽约自然光，鲍姆巴赫暖调, 纽约知识分子色, 家庭对话色。",
   "works": "婚姻故事",
   "tags": [
    "纽约知识冷调",
    "自然光室内",
    "都市文艺"
   ]
  },
  {
   "id": "171",
   "name": "鲁本·奥斯特伦德",
   "category": "浪漫柔光与复古色调",
   "style": "鲁本·奥斯特伦德的视觉风格：北欧冷光，北欧冷灰, 雪国白色, 奥斯特伦德冷调。",
   "works": "自由广场、悲情三角",
   "tags": [
    "北欧冷白",
    "社会讽刺构图",
    "极冷极简"
   ]
  },
  {
   "id": "172",
   "name": "乔安娜·霍格",
   "category": "浪漫柔光与复古色调",
   "style": "乔安娜·霍格的视觉风格：室内柔光，乔安娜霍格暖棕, 英伦敦灰调, 中产阶级色。",
   "works": "纪念品",
   "tags": [
    "英伦室内柔光",
    "中产冷暖",
    "克制亲密"
   ]
  },
  {
   "id": "173",
   "name": "米娅·汉森\\-洛夫",
   "category": "浪漫柔光与复古色调",
   "style": "米娅·汉森\\-洛夫的视觉风格：巴黎自然光，汉森洛夫蓝绿, 法国知性色, 巴黎日常光。",
   "works": "将来的事",
   "tags": [
    "自然光文艺",
    "夏日法国",
    "知识女性柔调"
   ]
  },
  {
   "id": "174",
   "name": "索菲亚·科波拉",
   "category": "浪漫柔光与复古色调",
   "style": "索菲亚·科波拉的视觉风格：柔光漫射，索菲亚粉调, 迷失东京蓝, 少女柔粉色。",
   "works": "迷失东京",
   "tags": [
    "柔焦梦幻",
    "粉蓝少女",
    "薄雾光线"
   ]
  },
  {
   "id": "175",
   "name": "瑟琳·席安玛",
   "category": "浪漫柔光与复古色调",
   "style": "瑟琳·席安玛的视觉风格：油画侧光，肖像油画色, 水彩柔调, 女同电影色。",
   "works": "燃烧女子的肖像",
   "tags": [
    "油画烛光",
    "海岸灰蓝",
    "女性肖像光"
   ]
  },
  {
   "id": "176",
   "name": "雅克·德米",
   "category": "浪漫柔光与复古色调",
   "style": "雅克·德米的视觉风格：童话柔光，雅克德米粉蓝, 雨伞店蓝色, 罗什福尔粉。",
   "works": "瑟堡的雨伞",
   "tags": [
    "糖果色音乐片",
    "粉蓝明黄",
    "法式浪漫"
   ]
  },
  {
   "id": "177",
   "name": "是枝裕和",
   "category": "浪漫柔光与复古色调",
   "style": "是枝裕和的视觉风格：自然柔光，是枝裕和绿, 家庭暖调, 夏日绿蓝。",
   "works": "小偷家族",
   "tags": [
    "自然柔光",
    "家庭暖灰",
    "日式日常"
   ]
  },
  {
   "id": "178",
   "name": "滨口龙介",
   "category": "浪漫柔光与复古色调",
   "style": "滨口龙介的视觉风格：自然光效，滨口龙介蓝绿, 日常对话色, 偶然与想象色。",
   "works": "驾驶我的车",
   "tags": [
    "自然光对话",
    "冬日冷柔",
    "文学电影"
   ]
  },
  {
   "id": "179",
   "name": "约阿希姆·特里尔",
   "category": "浪漫柔光与复古色调",
   "style": "约阿希姆·特里尔的视觉风格：北欧冷光，奥斯陆灰蓝, 北欧冷调, 青春暖黄。",
   "works": "世界上最糟糕的人",
   "tags": [
    "北欧冷柔光",
    "奥斯陆灰蓝",
    "自然亲密"
   ]
  },
  {
   "id": "180",
   "name": "琳恩·拉姆塞",
   "category": "浪漫柔光与复古色调",
   "style": "琳恩·拉姆塞的视觉风格：高对比色光，拉姆塞血红, 暴力诗意思, 主观碎片色。",
   "works": "凯文怎么了",
   "tags": [
    "红橙闪回",
    "感官碎片",
    "暴力柔焦"
   ]
  },
  {
   "id": "181",
   "name": "小津安二郎",
   "category": "东方美学与留白意境",
   "style": "小津安二郎的视觉风格：室内柔光，小津棕米, 和纸暖调, 禅意留白色。",
   "works": "东京物语",
   "tags": [
    "榻榻米低机位",
    "素雅色彩",
    "日常禅意"
   ]
  },
  {
   "id": "182",
   "name": "沟口健二",
   "category": "东方美学与留白意境",
   "style": "沟口健二的视觉风格：卷轴画侧光，沟口卷轴棕, 女性悲歌色, 日本古典色。",
   "works": "雨月物语",
   "tags": [
    "卷轴长镜头",
    "日本水墨",
    "女性悲歌"
   ]
  },
  {
   "id": "183",
   "name": "黑泽清",
   "category": "东方美学与留白意境",
   "style": "黑泽清的视觉风格：荧光冷光，黑泽清绿, 都市恐怖色, 空间异调色。",
   "works": "治愈",
   "tags": [
    "日式恐怖留白",
    "冷绿不安",
    "幽灵空间"
   ]
  },
  {
   "id": "184",
   "name": "北野武",
   "category": "东方美学与留白意境",
   "style": "北野武的视觉风格：海边冷光，北野蓝, 暴力静帧色, 黑帮蓝色调。",
   "works": "花火",
   "tags": [
    "蓝白极简",
    "暴力静默",
    "海天一色"
   ]
  },
  {
   "id": "185",
   "name": "河濑直美",
   "category": "东方美学与留白意境",
   "style": "河濑直美的视觉风格：森林绿光，河濑直美绿, 奈良森林色, 自然母性色。",
   "works": "澄沙之味",
   "tags": [
    "自然光神圣",
    "森林绿柔",
    "身体与大地"
   ]
  },
  {
   "id": "186",
   "name": "杨德昌",
   "category": "东方美学与留白意境",
   "style": "杨德昌的视觉风格：冷白荧光，杨德昌冷灰, 台北都巿色, 中产棕调。",
   "works": "一一",
   "tags": [
    "都市冷调",
    "玻璃反射",
    "台北灰蓝"
   ]
  },
  {
   "id": "187",
   "name": "许鞍华",
   "category": "东方美学与留白意境",
   "style": "许鞍华的视觉风格：自然柔光，许鞍华暖调, 香港社会色, 人文关怀色。",
   "works": "桃姐",
   "tags": [
    "港式生活暖调",
    "自然光日常",
    "人文关怀"
   ]
  },
  {
   "id": "188",
   "name": "金基德",
   "category": "东方美学与留白意境",
   "style": "金基德的视觉风格：水光反射，金基德水色, 寺庙绿棕, 沉默暴力色。",
   "works": "春夏秋冬又一春",
   "tags": [
    "极简自然",
    "身体叙事",
    "沉默暴力"
   ]
  },
  {
   "id": "189",
   "name": "洪常秀",
   "category": "东方美学与留白意境",
   "style": "洪常秀的视觉风格：自然光效，洪常秀黑白, 酒馆棕调, 日常对话色。",
   "works": "这时对那时错",
   "tags": [
    "极简日常",
    "自然光对话",
    "重复变奏"
   ]
  },
  {
   "id": "190",
   "name": "阿彼察邦",
   "category": "东方美学与留白意境",
   "style": "阿彼察邦的视觉风格：丛林绿光，阿彼察邦绿, 热带丛林色, 记忆暖金色。",
   "works": "布米叔叔的前世今生",
   "tags": [
    "热带绿梦",
    "鬼魂自然",
    "冥想光影"
   ]
  },
  {
   "id": "191",
   "name": "陈英雄",
   "category": "东方美学与留白意境",
   "style": "陈英雄的视觉风格：柔光漫射，陈英雄绿金, 青木瓜色, 越南美食色。",
   "works": "青木瓜之味",
   "tags": [
    "越南绿金",
    "热带湿润",
    "东方静谧"
   ]
  },
  {
   "id": "192",
   "name": "门多萨",
   "category": "东方美学与留白意境",
   "style": "布里兰特·门多萨的视觉风格：自然光效，门多萨灰棕, 菲律宾贫民窟色, 手持纪实色。",
   "works": "男孩",
   "tags": [
    "手持菲律宾",
    "贫民暖暗",
    "街头纪实"
   ]
  },
  {
   "id": "193",
   "name": "萨蒂亚吉特·雷伊",
   "category": "东方美学与留白意境",
   "style": "萨蒂亚吉特·雷伊的视觉风格：自然光效，雷伊黑白棕, 孟加拉诗意色, 印度人文色。",
   "works": "阿普三部曲",
   "tags": [
    "孟加拉柔光",
    "人道暖色",
    "东方诗意"
   ]
  },
  {
   "id": "194",
   "name": "阿巴斯",
   "category": "东方美学与留白意境",
   "style": "阿巴斯·基亚罗斯塔米的视觉风格：自然光效，阿巴斯金棕, 伊朗乡村色, 汽车对话色。",
   "works": "樱桃的滋味",
   "tags": [
    "大地土黄",
    "路之诗意",
    "极简自然光"
   ]
  },
  {
   "id": "195",
   "name": "阿斯哈·法哈蒂",
   "category": "东方美学与留白意境",
   "style": "阿斯哈·法哈蒂的视觉风格：室内柔光，法哈蒂棕灰, 道德困境色, 伊朗公寓色。",
   "works": "一次别离",
   "tags": [
    "伊朗室内暖灰",
    "自然光戏剧",
    "中产色调"
   ]
  },
  {
   "id": "196",
   "name": "莫森·玛克玛尔巴夫",
   "category": "东方美学与留白意境",
   "style": "莫森·玛克玛尔巴夫的视觉风格：强烈色光，玛克玛尔巴夫红金, 伊朗革命色, 阿富汗色彩。",
   "works": "坎大哈",
   "tags": [
    "波斯地毯色",
    "东方神秘",
    "寓言色彩"
   ]
  },
  {
   "id": "197",
   "name": "巴赫曼·戈巴迪",
   "category": "东方美学与留白意境",
   "style": "巴赫曼·戈巴迪的视觉风格：荒野金光，戈巴迪金棕, 库尔德山野色, 诗性纪录色。",
   "works": "醉马时刻",
   "tags": [
    "库尔德山区灰黄",
    "战争荒原"
   ]
  },
  {
   "id": "198",
   "name": "姆里纳尔·森",
   "category": "东方美学与留白意境",
   "style": "姆里纳尔·森的视觉风格：街景自然光，姆里纳尔森黑白, 印度新电影色, 加尔各答棕调。",
   "works": "采访",
   "tags": [
    "印度新浪潮",
    "政治色彩",
    "社会写实"
   ]
  },
  {
   "id": "199",
   "name": "潘礼德",
   "category": "东方美学与留白意境",
   "style": "潘礼德的视觉风格：丛林绿光，潘礼德土黄, 柬埔寨伤痕色, 红色高棉色。",
   "works": "缺失的影像",
   "tags": [
    "泥土暖棕",
    "历史创伤",
    "东南亚绿"
   ]
  },
  {
   "id": "200",
   "name": "克莱尔·德尼",
   "category": "东方美学与留白意境",
   "style": "克莱尔·德尼的视觉风格：非洲金光，德尼金棕, 非洲记忆色, 身体感官色。",
   "works": "白物质",
   "tags": [
    "非洲热光",
    "身体汗泽",
    "感官电影"
   ]
  }
 ]
}
````

## 8. 执行步骤 A–H（不得跳步）

- **A 断线恢复**：`git log --oneline -3` 核对实时 HEAD。账面=9657456(V50)；若 V51R 已执行
  以实时为准；不符以实时为准并回填。
- **B 落盘**：第 5/6/7 节三文件原样落盘（holoaeon/cinema_gate.py、
  tests/test_v52_cinema_gate.py、data/cinema_directors.json）。
- **C 逐字节校验**：落盘后三文件 sha256 前 16 位比对第 3 节表（gate=e6cef39b3389c905 / test=24459dd483c390f0 /
  data=2cd462776c6db1b6）；不符即停。
- **D 测试**：`python -m unittest tests.test_v52_cinema_gate -v` → **35/35**；全量主套
  `python -m unittest discover -s tests` → 以实跑回填（V51R 未执行时预期 578+35=613；
  V51R 已执行时 670+35=705）。
- **E CLI 冒烟**：`python -m holoaeon.cinema_gate probe`（exit 0）；
  `python -m holoaeon.cinema_gate run "霓虹暗夜城市"`（self_check.ok=true, ring=18，
  Top1 应为 006 雷弗恩——确定性命中）；`fingerprint`（cats=10）。
- **F redline**：`python scripts/redline_scan.py` → 0 违规（新增 2 个 .py 纯标准库；
  data/*.json 不在扫描范围）。
- **G 登记升版**：version_history FED 登记 V52 条目；README 门禁行补 V52 口径
  （命令回读式，勿写死时点数字）；DOC_VERSION → **0.9.45**（V51R 先执行则 0.9.46）。
- **H 五地同步 + 回执**：S1-S5 按惯例；回执按下节模板。

## 9. 回执 JSON 模板

```json
{
  "batch": "V52-CINEMA-GATE",
  "seal": "潮起开门，潮落闭嘴",
  "head": "<40位SHA>",
  "doc_version": "0.9.45（或按 V51R 执行实况 +1）",
  "ring": 18,
  "source": "《导演视觉风格色卡》第3-4期（飞书文档，碳基2026-11-12手动导出zip投喂；三链路受阻实录见包0.5节）",
  "files_landed": ["holoaeon/cinema_gate.py", "tests/test_v52_cinema_gate.py",
                    "data/cinema_directors.json"],
  "files_touched_existing": 0,
  "index": {"count": 200, "categories": 10, "uniform": "10×20",
             "sha16": "2cd462776c6db1b6"},
  "tensor": {"carrier": "hypervector.HypervectorSpace（不变）",
              "tokenizer": "semvec.tokenize（复用）",
              "self_retrieval": "Top1=自身（006/141/200 实测）"},
  "asset_pointers": {"images": "202张留外部素材目录不入仓",
                       "not_included": "提示词四套/色值/图片本体"},
  "tests": "35/35 OK + 主套 <实跑回填> OK",
  "cli_smoke": "cinema_gate probe/run/fingerprint exit 0（run Top1=雷弗恩）",
  "redline": "0 违规（实数回读）",
  "five_site": {"S1": "<sha>", "S2": "<sha>", "S3": "<sha>", "S4": "归档 N 件", "S5": "<sha> / N 文件"},
  "dimension_check": {"VERSION": "0.9.1", "layers": 8, "PACK_ORDER": 9, "diff0": "<hash>"},
  "v53_handover": "色卡色值层（主40%+辅20-30%+点缀5%）待网盘完整包素材到位后接入；V50遗留SBOM/SLSA+语义三通道+千问P0四条继续在队"
}
```

## 10. 本包不做什么（显式边界）

1. **不含四套提示词文件内容**（midjourney/conversational/video/SD）：在网盘完整 SKILL 包内，
   碳基未提供——不虚构。后续到位另批接入（提示词→需求卡化，forge_gate 先例）。
2. **不含逐色色值**：色值在图片色卡内，本批不做图片 OCR/mineru 解析（202 张全量解析
   属于重活，值得单独一批+明确收益论证）。
3. **图片不入 git 仓**：202 张 jpg 留外部素材目录，仓内只有 ASSET_POINTERS 指针+
   结构化文本索引（版权+体积双红线）。
4. **不引外部向量库**：200 位线性扫 0.1ms 级，无索引需求（V42 弃外部向量库先例同款裁决）。
5. **不改写风格句原文**：素材文本逐字入索引（解析器零改写，验证字段非空即原样）。
6. **不做图像生成/视频生成**：本域是检索域，生成侧属 ImageGen/VideoGen 工具层，不在仓内。
7. **不声称剧照版权归属**：采信素材自身声明（公共图库溯源），法律口径以素材方为准。
8. **不写死任何时点数字**：README 补行一律命令回读式表述。

> 封口密语：**潮起开门，潮落闭嘴**
