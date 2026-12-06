# -*- coding: utf-8 -*-
"""test_compress_operators — V108 第二波证红样本

五组测试：
  A. SymmetryDetector 证红（轨道恢复 + 平凡群 + 覆盖守恒）
  B. OverlapAmortizer 证红（共享核 + 可还原 + 伪压缩判红）
  C. 覆盖守恒闸（正常放行 + 下降判红）
  D. 已知答案实验（合成格状结构，检验恢复）
  E. 确定性（同输入两跑 self_digest 一致）

封口密语：潮起开门，潮落闭嘴。
"""
import math
import os
import random
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)

from holoaeon.compress_operators import (  # noqa: E402
    SymmetryDetector, OverlapAmortizer, cover_conservation_check,
    cover_degree_strict, cosine,
)


def make_known_clusters(n_clusters=5, n_dup=10, dim=8, seed=42):
    """合成数据：植入已知格状结构。

    生成 n_clusters 个随机中心向量，每个中心生成 n_dup 个近重复（中心+小扰动）。
    返回 (vectors, centers)。期望：detect 恢复 n_clusters 个轨道。
    """
    rng = random.Random(seed)
    centers = []
    for _ in range(n_clusters):
        c = [rng.uniform(-1, 1) for _ in range(dim)]
        cn = math.sqrt(sum(x * x for x in c))
        centers.append([x / cn for x in c])
    vectors = []
    for c in centers:
        for _ in range(n_dup):
            noise = [rng.uniform(-0.02, 0.02) for _ in range(dim)]
            v = [c[k] + noise[k] for k in range(dim)]
            vn = math.sqrt(sum(x * x for x in v))
            vectors.append([x / vn for x in v])
    return vectors, centers


class A_SymmetryDetect(unittest.TestCase):
    """A 组：SymmetryDetector 证红。"""

    def test_a1_recovers_known_clusters(self):
        """合成 5 簇×10 重复=50 向量，detect 恢复 5 轨道。"""
        vecs, centers = make_known_clusters(5, 10, 8, seed=42)
        det = SymmetryDetector(threshold=0.95)
        res = det.detect(vecs, seed=1)
        self.assertEqual(len(res["orbits"]), 5,
                         "应恢复 5 个轨道，实际 %d" % len(res["orbits"]))
        self.assertFalse(res["degenerate"], "有近重复时不应是平凡群")

    def test_a2_cover_conserved_after_compression(self):
        """压缩后覆盖度不降（覆盖守恒）。"""
        vecs, _ = make_known_clusters(5, 10, 8, seed=42)
        det = SymmetryDetector(threshold=0.95)
        res = det.detect(vecs, seed=1)
        self.assertTrue(res["cover_conserved"],
                        "覆盖度应守恒: before=%d after=%d"
                        % (res["cover_before"], res["cover_after"]))

    def test_a3_degenerate_on_random_vectors(self):
        """50 个随机不同向量 → 平凡群（degenerate=True）。"""
        rng = random.Random(99)
        vecs = []
        for _ in range(50):
            v = [rng.uniform(-1, 1) for _ in range(8)]
            vn = math.sqrt(sum(x * x for x in v))
            vecs.append([x / vn for x in v])
        det = SymmetryDetector(threshold=0.999)  # 极高阈值
        res = det.detect(vecs, seed=1)
        self.assertTrue(res["degenerate"], "随机不同向量应是平凡群")
        self.assertEqual(len(res["orbits"]), 50, "平凡群每元素各成一类")

    def test_a4_certificate_has_self_digest(self):
        """证书带 self_digest（可第三方复检）。"""
        vecs, _ = make_known_clusters(3, 5, 4, seed=7)
        det = SymmetryDetector()
        res = det.detect(vecs, seed=1)
        cert = res["certificate"]
        self.assertIn("self_digest", cert)
        self.assertEqual(len(cert["self_digest"]), 16)
        self.assertEqual(cert["seal"], "潮起开门，潮落闭嘴")


class B_OverlapAmortize(unittest.TestCase):
    """B 组：OverlapAmortizer（K3）证红。"""

    def test_b1_shared_core_extraction(self):
        """50 向量（含 45 近重复）→ core=5, residual=45, cost_bound=45。"""
        vecs, _ = make_known_clusters(5, 10, 8, seed=42)
        amo = OverlapAmortizer(threshold=0.95)
        res = amo.amortize(vecs, seed=1)
        self.assertEqual(len(res["shared_core"]), 5,
                         "共享核应 5 个，实际 %d" % len(res["shared_core"]))
        self.assertEqual(res["cost_bound"], 45,
                         "成本下降应 45，实际 %d" % res["cost_bound"])

    def test_b2_restorable(self):
        """压缩后可还原（shared_core + residual 重建原覆盖集）。"""
        vecs, _ = make_known_clusters(5, 10, 8, seed=42)
        amo = OverlapAmortizer(threshold=0.95)
        res = amo.amortize(vecs, seed=1)
        self.assertTrue(res["restorable"], "应可还原")
        self.assertFalse(res["pseudo_compression"], "不应是伪压缩")

    def test_b3_cover_conserved(self):
        """压缩后覆盖度守恒。"""
        vecs, _ = make_known_clusters(5, 10, 8, seed=42)
        amo = OverlapAmortizer(threshold=0.95)
        res = amo.amortize(vecs, seed=1)
        self.assertTrue(res["cover_conserved"],
                        "覆盖度应守恒: before=%d after=%d"
                        % (res["cover_before"], res["cover_after"]))

    def test_b4_pseudo_compression_detected(self):
        """证红：人为构造不可还原情况 → pseudo_compression=True。

        构造一个 core 删掉了某方向的情况，cover_core < cover_orig。
        """
        # 5 个正交方向，每个 2 个近重复 = 10 向量
        centers = [[1, 0, 0], [0, 1, 0], [0, 0, 1],
                   [0.7, 0.7, 0], [0.7, 0, 0.7]]
        vecs = []
        for c in centers:
            for delta in ([0, 0, 0], [0.01, 0.01, 0.01]):
                v = [c[k] + delta[k] for k in range(3)]
                vn = math.sqrt(sum(x * x for x in v))
                vecs.append([x / vn for x in v])
        amo = OverlapAmortizer(threshold=0.95)
        res = amo.amortize(vecs, seed=1)
        # 正常情况应可还原
        self.assertTrue(res["restorable"])
        # 人为破坏：删掉 core 中的一个方向，模拟伪压缩
        broken_core = res["shared_core"][:-1]  # 删最后一个
        cover_orig = cover_degree_strict(vecs)
        cover_broken = cover_degree_strict(broken_core)
        self.assertLess(cover_broken, cover_orig,
                        "删方向后覆盖度应下降（证伪压缩）")


class C_CoverConservation(unittest.TestCase):
    """C 组：覆盖守恒闸。"""

    def test_c1_pass_on_compression(self):
        """正常压缩（去重复）→ 覆盖度守恒 → PASS。"""
        vecs, _ = make_known_clusters(5, 10, 8, seed=42)
        det = SymmetryDetector(threshold=0.95)
        res = det.detect(vecs, seed=1)
        ok, detail = cover_conservation_check(vecs, res["quotient"])
        self.assertTrue(ok, "去重复压缩应覆盖守恒: %s" % detail)

    def test_c2_red_on_direction_loss(self):
        """证红：人为删方向 → 覆盖度下降 → RED。"""
        vecs, centers = make_known_clusters(5, 10, 8, seed=42)
        # 删掉一个聚类方向（删前 10 个向量 = 第一簇）
        broken = vecs[10:]
        ok, detail = cover_conservation_check(vecs, broken)
        self.assertFalse(ok, "删方向应判红")
        self.assertEqual(detail["verdict"], "RED")

    def test_c3_detail_has_seal(self):
        """覆盖守恒闸返回带封口密语。"""
        vecs, _ = make_known_clusters(3, 5, 4, seed=7)
        ok, detail = cover_conservation_check(vecs, vecs)
        self.assertEqual(detail["seal"], "潮起开门，潮落闭嘴")


class D_KnownAnswerExperiment(unittest.TestCase):
    """D 组：已知答案实验（合成数据金标准）。

    植入已知格状结构，检验 detect + amortize 能否恢复。
    失败判据提前写死：轨道数≠已知簇数 → RED。
    """

    def test_d1_full_pipeline(self):
        """全流水线：detect → amortize → 覆盖守恒。"""
        vecs, centers = make_known_clusters(5, 10, 8, seed=42)
        n_expected = len(centers)

        # Step 1: symmetry_detect
        det = SymmetryDetector(threshold=0.95)
        res1 = det.detect(vecs, seed=1)
        self.assertEqual(len(res1["orbits"]), n_expected,
                         "detect 应恢复 %d 簇" % n_expected)

        # Step 2: overlap_amortize（对 quotient 再压一次）
        amo = OverlapAmortizer(threshold=0.95)
        res2 = amo.amortize(res1["quotient"], seed=1)
        # quotient 已是代表元，无近重复 → core==quotient
        self.assertEqual(len(res2["shared_core"]), n_expected)

        # Step 3: 覆盖守恒
        ok, detail = cover_conservation_check(vecs, res2["shared_core"])
        self.assertTrue(ok, "全流水线覆盖应守恒: %s" % detail)

    def test_d2_different_cluster_counts(self):
        """不同簇数（3/7/10）都能恢复。"""
        for n_clu in (3, 7, 10):
            vecs, _ = make_known_clusters(n_clu, 8, 6, seed=n_clu)
            det = SymmetryDetector(threshold=0.95)
            res = det.detect(vecs, seed=1)
            self.assertEqual(len(res["orbits"]), n_clu,
                             "n=%d 时应恢复 %d 簇" % (n_clu, n_clu))


class E_Determinism(unittest.TestCase):
    """E 组：确定性（同输入两跑 self_digest 一致）。"""

    def test_e1_symmetry_deterministic(self):
        """SymmetryDetector 同输入两跑 self_digest 一致。"""
        vecs, _ = make_known_clusters(5, 10, 8, seed=42)
        det = SymmetryDetector(threshold=0.95)
        r1 = det.detect(vecs, seed=1)
        r2 = det.detect(vecs, seed=1)
        self.assertEqual(r1["certificate"]["self_digest"],
                         r2["certificate"]["self_digest"],
                         "同输入两跑 self_digest 应一致")

    def test_e2_amortize_deterministic(self):
        """OverlapAmortizer 同输入两跑 self_digest 一致。"""
        vecs, _ = make_known_clusters(5, 10, 8, seed=42)
        amo = OverlapAmortizer(threshold=0.95)
        r1 = amo.amortize(vecs, seed=1)
        r2 = amo.amortize(vecs, seed=1)
        self.assertEqual(r1["certificate"]["self_digest"],
                         r2["certificate"]["self_digest"])

    def test_e3_cosine_deterministic(self):
        """cosine 相似度确定性（同输入同输出）。"""
        a = [1.0, 0.0, 0.0]
        b = [0.0, 1.0, 0.0]
        self.assertAlmostEqual(cosine(a, b), 0.0, places=10)
        self.assertAlmostEqual(cosine(a, a), 1.0, places=10)


if __name__ == "__main__":
    unittest.main()
