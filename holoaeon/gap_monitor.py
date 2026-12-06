# -*- coding: utf-8 -*-
"""gap_monitor — 双轨收敛监控（V109 第三波）

UB（对偶上界）+ LB（并集下界）双证书齐备才发停止信号。
任一证书失效 → gap 标不可信 → 继续跑 + 换表示。

不变量：
  1. 双证书齐备才 stop（stop → both_valid=True）
  2. 任一失效不许停（not both_valid → continue）
  3. gap = ub - lb ≥ 0（UB≥LB 是对偶关系保证）
  4. 同一集合多次迭代，gap 序列单调不增
  5. 同输入同 seed → 同 self_digest

优点最大化
---------------------------------------------------------------
· "何时停"从拍脑袋变成 gap + 双证书可观测判定
· 证书校验器外部注入，可替换为真实对偶/并集边界复核
· 纯标准库、CPU-only、确定性（种子显式化）

缺点规避
---------------------------------------------------------------
· 双证书失效误停 → 不变量 1 锁死：both_valid 才许 stop，违反即判红
· gap 非单调 → 记录前一轮 gap，突增（非单调）发 recompute 建议重算
· 指标反噬 → schedule_signal/gap 只进内部台账，不进对外承诺

诚实边界
---------------------------------------------------------------
· 本模块不证明"已最优"，只证明"双证书一致"
· 阈值 0.05 为可配置经验量，不是收敛定理
· 证书内容由外部 validator 判定；本模块不代背书证书真伪

封口密语：潮起开门，潮落闭嘴。
"""
import hashlib
import json

SEAL = "潮起开门，潮落闭嘴"
SCHEMA = "GAP-MONITOR-v1"
DEFAULT_THRESHOLD = 0.05
_MONOTONE_EPS = 1e-9


class GapMonitor:
    """双轨收敛监控器。

    ub_validator / lb_validator: callable(certificate) -> bool 证书校验器
    threshold: float gap 停止阈值（默认 0.05）
    """

    def __init__(self, ub_validator, lb_validator, threshold=DEFAULT_THRESHOLD):
        self.ub_validator = ub_validator
        self.lb_validator = lb_validator
        self.threshold = threshold

    def monitor(self, ub, lb, ub_certificate, lb_certificate,
                seed=0, prev_gap=None):
        """双轨收敛监控。

        Args:
            ub: float 上界值（来自 dual_bound）
            lb: float 下界值（来自 K6 union_bound）
            ub_certificate: dict 上界证书
            lb_certificate: dict 下界证书
            seed: int 确定性种子
            prev_gap: float|None 上一轮 gap；提供且双证书齐备时，
                      gap 突增（非单调）→ 发 recompute 建议重算

        Returns:
            gap / ub_valid / lb_valid / both_valid / schedule_signal / certificate
            schedule_signal ∈ {"stop", "continue", "recompute"}
        """
        ub_valid = bool(self.ub_validator(ub_certificate))
        lb_valid = bool(self.lb_validator(lb_certificate))
        both_valid = ub_valid and lb_valid

        gap = ub - lb  # 不变量 3：UB≥LB，gap 非负

        if not both_valid:
            # 不变量 2：任一失效不许停
            signal = "continue"
        elif prev_gap is not None and gap > prev_gap + _MONOTONE_EPS:
            # 非单调突增 → 建议重算（异常检测）
            signal = "recompute"
        elif gap <= self.threshold:
            # 不变量 1：双证书齐备 + gap≤阈值 才 stop
            signal = "stop"
        else:
            signal = "continue"

        cert = {
            "seed": seed,
            "ub": ub,
            "lb": lb,
            "gap": gap,
            "ub_valid": ub_valid,
            "lb_valid": lb_valid,
            "both_valid": both_valid,
            "schedule_signal": signal,
            "threshold": self.threshold,
            "prev_gap": prev_gap,
            "schema": SCHEMA,
            "seal": SEAL,
        }
        cert["self_digest"] = hashlib.sha256(
            json.dumps(cert, sort_keys=True, ensure_ascii=False).encode("utf-8")
        ).hexdigest()[:16]

        return {
            "gap": gap,
            "ub_valid": ub_valid,
            "lb_valid": lb_valid,
            "both_valid": both_valid,
            "schedule_signal": signal,
            "certificate": cert,
        }
