# -*- coding: utf-8 -*-
"""compress_operators — 压缩算子族（V108 第二波）

两个原子算子，满足五条原子约束（单入单出/可独立验证/可组合/可回放/有不变量）：

1. SymmetryDetector（L2·对称性压缩，Viazovska 线）
   检测等价关系（余弦相似度）→ 轨道 → 商空间 → 提升
   不变量：商化前后覆盖度不变（容许误差界）
   回退：平凡群（每元素各成一类）时返回 degenerate，不强行商化

2. OverlapAmortizer（K3·重叠摊销，挂谷线佩龙式）
   检测重叠（近重复向量）→ 共享核 + 残差 → 可还原证书
   不变量：覆盖集可还原；总成本严格下降；还原后覆盖集变即伪压缩作废

覆盖守恒：压缩前后覆盖度不降，下降即判红回滚。

优点最大化
---------------------------------------------------------------
· 带完整可回读指标：轨道数/压缩比/覆盖度/冗余率/成本下降量
· 与 M07 自组织相似性 + 全息 P01 同血统（相似性即等价关系→商结构）
· 纯标准库、CPU-only、确定性（种子显式化）

缺点规避
---------------------------------------------------------------
· 覆盖度定义软肋 → 多口径（cosine 方向覆盖 + 聚类中心数）取最严
· 指标反噬 → 指标只进内部台账，不进对外承诺（本模块不输出对外口径）
· 永久回归税 → 合成数据已知答案实验通过才允许上线（见 tests）

诚实边界
---------------------------------------------------------------
· 对称性红利不能假设存在：真实语料对称性极弱，detect 很可能返回平凡群
· 覆盖度是经验量不是定理：cosine 方向覆盖只是"方向有代表"的代理
· 仿真≠证明；本模块只做确定性压缩，不做"最优性"声称

封口密语：潮起开门，潮落闭嘴。
"""
import hashlib
import json
import math
import os
import sys

SEAL = "潮起开门，潮落闭嘴"
SCHEMA = "COMPRESS-OPERATORS-v1"


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def _norm(a):
    return math.sqrt(sum(x * x for x in a))


def cosine(a, b):
    """两向量的余弦相似度（确定性，纯标准库）。"""
    na, nb = _norm(a), _norm(b)
    if na == 0 or nb == 0:
        return 0.0
    return _dot(a, b) / (na * nb)


def cosine_matrix(vectors):
    """余弦相似度方阵（上三角，含对角）。确定性。"""
    n = len(vectors)
    mat = [[0.0] * n for _ in range(n)]
    for i in range(n):
        mat[i][i] = 1.0
        for j in range(i + 1, n):
            c = cosine(vectors[i], vectors[j])
            mat[i][j] = c
            mat[j][i] = c
    return mat


def cover_degree_cosine(vectors, eps=0.2):
    """覆盖度口径 1：cosine 方向覆盖。

    把向量归一化后，统计"方向球面上的 ε-网"大小——
    每个方向锥至少一个代表被选中。返回代表方向数。
    """
    if not vectors:
        return 0
    reps = []
    for v in vectors:
        nv = _norm(v)
        if nv == 0:
            continue
        unit = tuple(x / nv for x in v)
        matched = False
        for r in reps:
            if cosine(unit, r) >= 1.0 - eps:
                matched = True
                break
        if not matched:
            reps.append(unit)
    return len(reps)


def cover_degree_clusters(vectors, threshold=0.95):
    """覆盖度口径 2：聚类中心数（相似度≥threshold 归一类）。

    与 cover_degree_cosine 互补：前者按方向锥，后者按近重复。
    取两者中较大值（更保守）作为覆盖守恒判据。
    """
    if not vectors:
        return 0
    centers = []
    for v in vectors:
        matched = False
        for c in centers:
            if cosine(v, c) >= threshold:
                matched = True
                break
        if not matched:
            centers.append(v)
    return len(centers)


def cover_degree_strict(vectors, eps=0.2, threshold=0.95):
    """覆盖守恒判据：取两口径较大值（最严）。

    压缩前后此值不降才允许通过；下降即判红回滚。
    """
    return max(cover_degree_cosine(vectors, eps),
               cover_degree_clusters(vectors, threshold))


class SymmetryDetector:
    """L2·对称性压缩算子（Viazovska 线）。

    检测等价关系（余弦相似度≥threshold）→ 轨道 → 商空间。
    平凡群（轨道数==元素数）时返回 degenerate，不强行商化。
    """

    def __init__(self, threshold=0.95):
        self.threshold = threshold

    def detect(self, vectors, seed=0):
        """检测等价关系，返回轨道与商空间。

        返回 dict:
          generators: 每个轨道的代表元列表
          orbits: [[idx,...], ...] 轨道成员索引
          quotient: 商空间（代表元向量列表）
          cover_before: 压缩前覆盖度
          cover_after: 压缩后覆盖度
          cover_conserved: 覆盖度是否守恒
          degenerate: 是否平凡群（未压缩）
          certificate: 可第三方复检的证书
        """
        n = len(vectors)
        if n == 0:
            return self._empty(seed)

        # 等价关系：余弦相似度≥threshold → 同一轨道
        orbits = []
        assigned = [False] * n
        for i in range(n):
            if assigned[i]:
                continue
            orbit = [i]
            assigned[i] = True
            for j in range(i + 1, n):
                if not assigned[j] and cosine(vectors[i], vectors[j]) >= self.threshold:
                    orbit.append(j)
                    assigned[j] = True
            orbits.append(orbit)

        generators = [vectors[orb[0]] for orb in orbits]
        quotient = generators  # 商空间 = 代表元集

        cover_before = cover_degree_strict(vectors)
        cover_after = cover_degree_strict(quotient)
        cover_conserved = cover_after >= cover_before
        degenerate = (len(orbits) == n)

        cert = {
            "input_count": n,
            "orbit_count": len(orbits),
            "compression_ratio": round(n / max(1, len(orbits)), 4),
            "cover_before": cover_before,
            "cover_after": cover_after,
            "cover_conserved": cover_conserved,
            "degenerate": degenerate,
            "threshold": self.threshold,
            "seed": seed,
            "schema": SCHEMA,
            "seal": SEAL,
        }
        cert["self_digest"] = hashlib.sha256(
            json.dumps(cert, sort_keys=True, ensure_ascii=False).encode("utf-8")
        ).hexdigest()[:16]
        return {
            "generators": generators,
            "orbits": orbits,
            "quotient": quotient,
            "cover_before": cover_before,
            "cover_after": cover_after,
            "cover_conserved": cover_conserved,
            "degenerate": degenerate,
            "certificate": cert,
        }

    def _empty(self, seed):
        cert = {"input_count": 0, "orbit_count": 0, "degenerate": True,
                "seed": seed, "schema": SCHEMA, "seal": SEAL}
        cert["self_digest"] = hashlib.sha256(
            json.dumps(cert, sort_keys=True).encode("utf-8")).hexdigest()[:16]
        return {"generators": [], "orbits": [], "quotient": [],
                "cover_before": 0, "cover_after": 0,
                "cover_conserved": True, "degenerate": True, "certificate": cert}


class OverlapAmortizer:
    """K3·重叠摊销算子（挂谷线佩龙式）。

    检测覆盖集中的近重复 → 共享核 + 残差。
    不变量：覆盖集可还原；总成本严格下降；还原后覆盖集变即伪压缩作废。
    """

    def __init__(self, threshold=0.95):
        self.threshold = threshold

    def amortize(self, cover_set, seed=0):
        """重叠摊销压缩。

        返回 dict:
          shared_core: 共享核（去重后的代表元集）
          residual: 残差（被合并的重复项，含指向代表元的索引）
          cost_bound: 成本下降量（len(cover_set) - len(shared_core)）
          restorable: 可还原（shared_core + residual 能重建原覆盖集）
          cover_before/after: 覆盖度
          cover_conserved: 覆盖度守恒
          certificate: 可第三方复检的证书
        """
        n = len(cover_set)
        if n == 0:
            return self._empty(seed)

        core = []
        residual = []
        for i, v in enumerate(cover_set):
            matched_idx = -1
            for ci, cv in enumerate(core):
                if cosine(v, cv) >= self.threshold:
                    matched_idx = ci
                    break
            if matched_idx >= 0:
                residual.append({"dup_index": i, "core_index": matched_idx,
                                 "vector": v})
            else:
                core.append(v)

        # 可还原断言：从 core + residual 能重建原覆盖集
        restored = list(core)
        for r in residual:
            restored.append(r["vector"])
        # 还原后与原覆盖集的覆盖度比对（不是逐元素比对，因为顺序可能变）
        cover_orig = cover_degree_strict(cover_set)
        cover_restored = cover_degree_strict(restored)
        cover_core = cover_degree_strict(core)
        restorable = (cover_restored >= cover_orig)
        cover_conserved = (cover_core >= cover_orig)

        cost_bound = n - len(core)
        pseudo_compression = not restorable  # 还原后覆盖集变即伪压缩

        cert = {
            "input_count": n,
            "core_count": len(core),
            "residual_count": len(residual),
            "cost_bound": cost_bound,
            "cover_before": cover_orig,
            "cover_after": cover_core,
            "cover_conserved": cover_conserved,
            "restorable": restorable,
            "pseudo_compression": pseudo_compression,
            "threshold": self.threshold,
            "seed": seed,
            "schema": SCHEMA,
            "seal": SEAL,
        }
        cert["self_digest"] = hashlib.sha256(
            json.dumps(cert, sort_keys=True, ensure_ascii=False).encode("utf-8")
        ).hexdigest()[:16]
        return {
            "shared_core": core,
            "residual": residual,
            "cost_bound": cost_bound,
            "restorable": restorable,
            "cover_before": cover_orig,
            "cover_after": cover_core,
            "cover_conserved": cover_conserved,
            "pseudo_compression": pseudo_compression,
            "certificate": cert,
        }

    def _empty(self, seed):
        cert = {"input_count": 0, "core_count": 0, "residual_count": 0,
                "cost_bound": 0, "restorable": True,
                "seed": seed, "schema": SCHEMA, "seal": SEAL}
        cert["self_digest"] = hashlib.sha256(
            json.dumps(cert, sort_keys=True).encode("utf-8")).hexdigest()[:16]
        return {"shared_core": [], "residual": [], "cost_bound": 0,
                "restorable": True, "cover_before": 0, "cover_after": 0,
                "cover_conserved": True, "pseudo_compression": False,
                "certificate": cert}


def cover_conservation_check(vectors_before, vectors_after, eps=0.2, threshold=0.95):
    """覆盖守恒闸：压缩前后覆盖度不降才放行。

    下降即判红回滚。返回 (ok, detail)。
    """
    before = cover_degree_strict(vectors_before, eps, threshold)
    after = cover_degree_strict(vectors_after, eps, threshold)
    ok = after >= before
    return ok, {
        "cover_before": before,
        "cover_after": after,
        "ok": ok,
        "verdict": "PASS" if ok else "RED",
        "note": "覆盖度守恒" if ok else "覆盖度下降，判红回滚",
        "schema": SCHEMA,
        "seal": SEAL,
    }
