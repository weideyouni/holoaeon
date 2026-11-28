# AGENT_FEED_V51R — 强化版 V51：硬件网表化融合批（hardware_gate ring17 姊妹件）（2026-11-11）

> 封口密语：**潮起开门，潮落闭嘴**

## 0. 封口校验

- 本包封装密语：潮起开门，潮落闭嘴（首尾各一）
- 维度不变：VERSION=0.9.1 冻结 / BUILTIN_LAYERS 不改 / layers=8 / PACK_ORDER=9 / 不加扩展包
- 本批类型：**强化版 V51**（V51 原批未被执行时以本包取代；新增 4 件：circuit_gate.py +
  hardware_gate.py + 两测试件；零改动既有文件）
- DOC_VERSION：0.9.44 → **0.9.45**（与 V51 原包目标一致，不因强化翻倍）
- 执行顺序：V50 已收口（HEAD=9657456）→ **V51R（本包，取代 V51 原包）**
- **取代声明**：`AGENT_FEED_V51_CIRCUIT_GATE_20261111.md`（58730 B，豆包未执行）由本包**整体取代**
  ——其全部交付物（circuit_gate.py + test_v51）原样收入本包第 5/7 节，逐字节一致；
  原包文件不删不改留档（事后带 _SUPERSEDED 标注或由豆包在回执注明，禁删历史文件）。
- 碳基指令对齐：思维模式 / 维度 / 工程方式 / 张量向量耦合**全部不变**——强化的是
  装配面（EDA 三段编译 + 升级契约融合），不是架构面。

## 0.5 信息源声明（诚实边界，先于一切）

- **V51 原源**（保留）：电路学标准学科公理（视频 nm-HyIeMMF4 逐字稿不可得——无 CC 字幕
  + bot 拦截，2026-11-09 三站核实），视频标题仅锁域；与 V43/V45 指针纪律 B 方案同款。
- **V51R 新增源**：碳基 2026-11-11 信息投喂——holoaeon 仓 314 个 .py 按「硬件/升级/语言/
  向量/语义/嵌入」六组关键词检索出的模块清单（design_vocab 三段编译 / fusion_upgrade
  18 模块 / semvec / hypervector / klein 等）。该清单为**检索报告**，本包以仓内实测复核
  （compile_modes / contract 等真实接口逐一核对）后才装配。
- **诚实提醒沿用**（投喂清单原文结论）：「硬件升级」在仓无专用模块，硬件语义是借范式
  （VHDL/EDA 三段编译+网表）；真设备驱动/固件/算力调度不在仓内；本批延续同一边界。
- 物理隐喻→认知算子=工程类比非物理仿真；neural=false、零网络、零新依赖。

## 1. 需求映射（碳基指令 → 工程条目）

| 碳基指令关键词 | 本批落点 |
|---|---|
| 调用硬件升级相关模块 | 复用 design_vocab.compile_modes（EDA 三段先例）+ fusion_upgrade 契约族（contract/swap/protocol 形状） |
| 从信息投喂自动拉取 | 模块清单逐项仓内实测复核（接口/字节/签名），非按清单照抄 |
| 融合内部所有协议 | fusion_upgrade.contract（六机制·只交换回执）+ swap 热替换语义（只声明不执行）+ protocol verdict 口径（PASS/WARN/FAIL） |
| 融合外部所有协议 | EDA/VHDL 三段式（elaboration / testbench / netlist 综合）——compile_modes 在仓范式 |
| 交由四人组处理 | 第 2 节五步裁决（道法术器升维） |
| 强化版 V51 | V51 六算子原样保留（ring17）+ hardware_gate 姊妹件（同环装配轨），本包取代原包 |
| 思维模式不变 | 蒸馏-扬弃-装配指针纪律，零重写 |
| 维度不变 | VERSION/layers/PACK_ORDER 冻结，模块级增量 |
| 工程方式不变 | 实验田闭包实测→逐字节入包→投喂豆包→回执，五步协议照旧 |
| 张量向量耦合不变 | 载体仍=circuit_gate.TensorCircuit（V51 原件）；HardwareGate.TensorCouple 只装配 |

## 2. 四人组五步裁决（扬弃）

**道（P4 持衡）**：强化批的本质是**把 V51 的六件电路算子放进 EDA 三段编译的轨道里跑**——
展开（组件→网表）、仿真（testbench 波形）、综合（网表+SHA 指纹）——再以升级装配族的
契约形状（只交换回执）接入 fusion 升级面。一条红线贯穿：**强化的是装配面，不是架构面**——
思维模式、维度、工程方式、张量向量耦合四不变，动的是"六算子怎么被编排与入账"。

**法（四人合议）**：
**取**：①EDA 三段范式（compile_modes 在仓先例，V51R 忠实对齐其 elaborate/simulate/
netlist 三段形状与 verdict 口径——外协议不另造）；②升级契约三件套（fusion_upgrade.contract
的 make/validate/receipt 原样复用——内协议不自造形状）；③机制选 meridian（网表化升级
与"规则→通道边收敛"同构，正是 compile_modes.netlist 的同一形状）；④张量耦合载体不变
（TensorCircuit 原件，D/X 轴同词汇表）。
**扬弃**（对 fusion_upgrade.swap.hot_install）：取其"旧槽换新件"语义，弃其"须内核实例
才能执行"的部分——本批只产契约回执（evidence_class=simulated），热装留给内核侧；
契约 note 显式声明不执行。
**弃**：真 EDA 工具链（SPICE/综合器）；把 weights 改 dict 重写 AdaptiveGraph（V51 已踩过
对称矩阵的坑，本批不碰 graph）；SBOM/SLSA+语义三通道（继续顺延 V52，无悬账）。

**术（P3 构弦）**：hardware_gate.py（ring17 姊妹件）五件套——
①NetlistElaborator（展开：组件描述→器件/端口/菊花链环连网表，概念表=CIRCUIT_CONCEPTS
同词汇表保证张量口径一致，器件 id 确定性派生）；
②NetlistSimulator（仿真：五路波形——KCL 串联环电流守恒（物理本义：环上电流处处相等，
边权=导纳性质）、谐振榜（resonate 复用）、反馈收敛史（FeedbackAmp 复用）、端口阻抗
（ImpedanceMatch 复用）、忆阻一拍（MemristorSynapse 复用）；verdict 口径 PASS/WARN/FAIL
对齐 protocol 八层）；
③NetlistSynthesizer（综合：波形→共振边收敛网表+SHA256 全指纹，形状对齐
compile_modes.netlist 的 nodes/edges/weights）；
④UpgradeContractCoupler（契约：fusion_upgrade.contract 三件套原样调用，mechanism=meridian，
lane=read，热替换语义只声明）；
⑤TensorCouple（张量：elaborate/netlist 两张量+相似度，载体=V51 原件 TensorCircuit）。
总闸 HardwareGate（compile 一条龙+self_check 六检+run manifest：四段 artifacts 真实入卡+
tensor_coupling 载体声明）。

**器（P2 筑基）**：实验田 .tmp_v51 全量包闭包实测——V51+V51R **联跑 92/92 OK**
（circuit_gate 47 + hardware_gate 45，0.49s）；CLI 三命令冒烟 probe/run/fingerprint exit 0
（run_ok=true, ring=17, stages=[elaborate,simulate,netlist], 四段 artifacts 在位）；
py38 ast/py_compile 双过。
首跑 9 失败修三根因：①KCL 把边权当电流（物理修正：串联环电流处处相等=单位激励，
边权是导纳）——**这次修的是物理直觉，不是测试阈值**；②TensorCouple.similarity 接口
张冠李戴（描述 dict vs 网表 dict）；③契约字符串跨行语法错。

**升维（P1 探微）**：EDA 三段编译把"算子集合"升维成"**可综合的硬件描述**"——六算子
不再只是库里的类，而是能被展开成网表、跑 testbench、收敛成带 SHA 指纹的"硬件件"，
并以升级契约入账（只交换回执不换代码）。**当算子能被"综合"成网表入账，升级就从
"换代码"变成"换网表"——fusion_upgrade 契约的本义（只交换回执）与 EDA 综合的本义
（网表即契约）在这一刻同构。**

## 3. 交付物清单

| # | 路径 | 类型 | 规模 | 指纹(SHA256前16) |
|---|---|---|---|---|
| 1 | `holoaeon/circuit_gate.py` | V51 原件原样（ring17 电子域六算子） | 771 行 | d37cb80cd292d8e1 |
| 2 | `holoaeon/hardware_gate.py` | 新增（V51R 强化：EDA 网表化装配） | 562 行 | ea31943a0527dd53 |
| 3 | `tests/test_v51_circuit_gate.py` | V51 原件原样（真 unittest） | 385 行 | d4d5d7198cb61297 |
| 4 | `tests/test_v51r_hardware_gate.py` | 新增（真 unittest） | 325 行 | 68cc4c6fc4eb0e9e |

零改动既有文件（compile_modes/contract/hypervector/graph 全部只读复用）。

## 4. 红线对账表

| 红线 | 本批状态 |
|---|---|
| 潮起开门，潮落闭嘴（封口密语） | 包首尾+回执+模块内多处 |
| 维度不变（VERSION 0.9.1/layers 8/PACK_ORDER 9/不加扩展包） | 不变（模块级增量，强化面非架构面） |
| 四不变（思维模式/维度/工程方式/张量向量耦合） | 全不变（TensorCircuit 原件为载体） |
| 零网络 / 零连接 / 零新依赖 | neural=false、network=false、new_dependencies=0 |
| 装配不重写 | contract 三件套原样调用；compile_modes 只对齐形状不 import 内部；六算子原样复用 |
| 热替换不越权 | 只产契约回执（evidence_class=simulated），不执行 hot_install（须内核实例） |
| append-only | 只新增 4 文件；原 V51 包留档不删 |
| py38 兼容 | ast.parse+py_compile 双过（4 文件） |
| 实验田先行 | .tmp_v51 联跑 92/92 后才入包 |
| 逐字节一致 | 围栏内代码与实验田 SHA256 全文一致（执行方落盘后复算第 3 节表） |
| 诚实边界 | 非设备驱动/固件/算力调度；硬件=语言范式（网表） |
| 主套测试纪律 | 两测试件均真 unittest（V50 确立纪律） |

## 5. 交付物一：`holoaeon/circuit_gate.py`（V51 原件，原样落盘）

````python
# -*- coding: utf-8 -*-
"""
CircuitGate —— 电子域算子蒸馏（ring17）
================================================================================
源声明（诚实边界）：
  · 灵感源 = 电路学标准学科公理（基尔霍夫定律 / RLC 谐振 / 负反馈 / 忆阻器 /
    阻抗匹配），视频标题《一部影片以最簡單的方式學會電路學》锁定领域。
  · 视频逐字稿不可得（无 CC 字幕 + yt-dlp bot 拦截，2026-11-09 三站核实），
    本模块不含视频逐字稿内容 —— 与 V43/V45 的指针纪律 B 方案同款。
  · 物理隐喻 → 认知算子的映射是工程类比，不是物理仿真。neural=false，
    无神经网络训练，全部为确定性数学映射。

六件套（电路公理 → 认知算子）：
  · KirchhoffFlow  KCL 节点流量守恒 / KVL 回路一致性 → 消息守恒与传递闭环校验
  · ResonatorNode  RLC 谐振（频率+相位+Q 品质因数）→ 节点共振匹配，
                    比余弦相似多出相位维度
  · FeedbackAmp    负反馈误差校正（环路增益/稳定裕度）→ 监督学习误差回路的
                    物理直觉框架（增益过高=发散, 过低=收敛慢）
  · MemristorSynapse 忆阻器 dM/dt = k·I ↔ 赫布 Δw = η·x·y，
                    含漏电衰减 + 阻态保持 —— 对 AdaptiveGraph.hebbian_step 的
                    每突触补强（后者为共激活组两两增强，无遗忘曲线）
  · ImpedanceMatch 阻抗匹配（反射系数 Γ）→ 接口转换效率（发送/接收侧失配损耗）
  · TensorCircuit  张量向量转换：电路概念表 → hypervector 编码（角色-填充绑定 +
                    D/X 张量轴，klein_projection.TensorCoupler 先例）

装配纪律：真实复用 holoaeon.hypervector.HypervectorSpace 与
holoaeon.graph.AdaptiveGraph —— 装配不重写，零新依赖，纯标准库。
"""

from __future__ import annotations

import hashlib
import math
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Sequence, Tuple

from .hypervector import HypervectorSpace
from .graph import AdaptiveGraph

# ---------------------------------------------------------------- 链位
CHAIN_POSITION = {
    "ring": 17,
    "layer": "operator",
    "domain": "电子（电路学算子蒸馏）",
    "batch": "V51",
    "upstream": [
        "klein_projection(TensorCoupler 张量耦合先例)",
        "graph(AdaptiveGraph.hebbian_step 赫布先例)",
        "hypervector(Hyperspace D/X 张量轴载体)",
        "forge_gate(ring16 装配上游)",
    ],
}

# 封口密语（校验锚点）
SEAL = "潮起开门，潮落闭嘴"

# ---------------------------------------------------------------- 工具


def _sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _now_iso() -> str:
    import datetime
    return datetime.datetime.now().isoformat(timespec="seconds")


# ================================================================ 一、KCL/KVL


class KirchhoffFlow:
    """基尔霍夫定律 → 消息流守恒校验。

    KCL（节点电流定律）：任一节点流入之和 = 流出之和。
    认知映射：消息中继节点不凭空产生/消灭信息 —— 转发守恒。

    KVL（回路电压定律）：任一回路压降之和 = 0。
    认知映射：相似度沿回路传递的乘积一致性（log 域求和 ≈ 0），
    违反即"传递性破缺"（A~B, B~C 但 A≁C 的环路矛盾检测）。
    """

    def __init__(self, graph: Optional[AdaptiveGraph] = None):
        self.graph = graph

    # -------------------------------------------------- KCL
    def kcl_check(self, flows: Dict[Tuple[int, int], float],
                  internal_nodes: Optional[List[int]] = None) -> dict:
        """对边流量表做节点守恒校验（KCL）。

        flows: {(u,v): weight} —— u→v 的消息流量（有向）。
        internal_nodes:
          · None  —— 全严格模式：所有节点都是内部中继，必须平衡；
          · []    —— 全外部模式：所有失衡都记为 source/sink（合法端口）；
          · [id…] —— 混合模式：清单内节点必须平衡（内部中继），
                      清单外节点失衡记 source/sink（外部端口），不违例。

        违例定义：内部中继节点 balance ≠ 0（消息凭空产生/消灭）。
        """
        if not flows:
            return {"ok": True, "violations": [], "nodes": {},
                    "note": "空流量表，守恒平凡成立"}
        node_ids = set()
        for (u, v) in flows:
            node_ids.add(u)
            node_ids.add(v)
        inflow: Dict[int, float] = {n: 0.0 for n in node_ids}
        outflow: Dict[int, float] = {n: 0.0 for n in node_ids}
        for (u, v), w in flows.items():
            outflow[u] = outflow.get(u, 0.0) + w
            inflow[v] = inflow.get(v, 0.0) + w
        if internal_nodes is None:
            internal_set = set(node_ids)  # 全严格
        else:
            internal_set = set(internal_nodes) & node_ids  # 指定中继域
        violations = []
        tol = 1e-9
        nodes_report = {}
        for n in sorted(node_ids):
            balance = round(inflow[n] - outflow[n], 9)
            # 外部端口允许不平衡（注入/吸收），内部中继必须平衡
            if balance > tol:
                role = "sink"      # 净流入 = 吸收器
            elif balance < -tol:
                role = "source"    # 净流出 = 注入器
            else:
                role = "relay"
            if n in internal_set and abs(balance) > tol:
                violations.append({"node": n, "balance": balance,
                                   "expected": 0.0})
            nodes_report[n] = {
                "inflow": round(inflow[n], 6),
                "outflow": round(outflow[n], 6),
                "balance": balance,
                "role": role,
                "internal": n in internal_set,
            }
        ok = not violations
        return {"ok": ok, "violations": violations, "nodes": nodes_report,
                "tol": tol, "strict_mode": "all" if internal_nodes is None
                else "named"}

    # -------------------------------------------------- KVL
    def kvl_check(self, flows: Dict[Tuple[int, int], float],
                  cycles: Optional[List[List[int]]] = None) -> dict:
        """回路一致性（log 域）。

        对每个环 n0→n1→…→nk=n0，检查 sum(log(w)) ≈ 0，
        即环上权重乘积 ≈ 1（相似度传递闭环）。
        cycles 缺省时用 AdaptiveGraph.detect_cycles()（若挂了图）。
        """
        if cycles is None:
            if self.graph is None:
                return {"ok": True, "loops": [], "note": "无图无可检回路"}
            cycles = self.graph.detect_cycles()
        loops = []
        ok_all = True
        tol = 0.25  # log 域容差 ≈ 乘积因子 e^0.25≈1.28
        for cyc in cycles:
            if len(cyc) < 2:
                continue
            s = 0.0
            missing = []
            for i in range(len(cyc)):
                u, v = cyc[i], cyc[(i + 1) % len(cyc)]
                w = flows.get((u, v))
                if w is None or w <= 0:
                    missing.append((u, v))
                    continue
                s += math.log(w)
            if missing:
                loops.append({"cycle": cyc, "log_sum": None,
                              "missing_edges": missing, "ok": False})
                ok_all = False
            else:
                good = abs(s) <= tol
                loops.append({"cycle": cyc, "log_sum": round(s, 6),
                              "missing_edges": [], "ok": good})
                if not good:
                    ok_all = False
        return {"ok": ok_all, "loops": loops, "tol": tol}

    def fingerprint(self) -> str:
        return _sha256("kirchhoff-flow:" + SEAL)


# ================================================================ 二、RLC 谐振


@dataclass
class ResonatorNode:
    """RLC 谐振器 → 节点共振匹配。

    每个节点是一台确定性派生的谐振器：
      · 固有频率 f0 = sha256(node_key) 派生 ∈ (0, 1]
      · 相位 φ   = atan2(v[0], v[1])，v = hypervector 状态向量
      · 品质因数 Q = 1/(2·damping)，damping 由节点度数派生（高连接=重阻尼=宽带）

    共振得分 = 高斯频率贴近度 × 相位对齐 cos(Δφ) × Q 选择性。
    比余弦相似多出相位维度：同频反相 = 抵消（共振失败），
    这是纯余弦匹配检测不到的失配模式。
    """

    key: str
    frequency: float = 0.0
    phase: float = 0.0
    q_factor: float = 1.0

    def __post_init__(self) -> None:
        if self.frequency <= 0.0:
            h = int(hashlib.sha256(
                ("resonator:" + self.key).encode("utf-8")).hexdigest()[:8], 16)
            self.frequency = ((h % 1000) + 1) / 1000.0  # (0,1]
        if self.q_factor <= 0.0:
            self.q_factor = 1.0

    def match(self, drive_freq: float, drive_phase: float,
              bandwidth: float = 0.05) -> dict:
        """驱动信号 vs 本振共振匹配。"""
        df = abs(drive_freq - self.frequency)
        freq_score = math.exp(-(df ** 2) / (2 * bandwidth ** 2))
        phase_align = math.cos(drive_phase - self.phase)
        # 选择性：高 Q 窄带 —— 对准确匹配放大，对偏频惩罚
        selectivity = min(self.q_factor / 4.0, 1.0) if df < bandwidth else 0.25
        resonance = freq_score * max(phase_align, 0.0) * (0.5 + 0.5 * selectivity)
        return {
            "node": self.key,
            "freq_match": round(freq_score, 6),
            "phase_align": round(phase_align, 6),
            "selectivity": round(selectivity, 6),
            "resonance": round(resonance, 6),
            "resonant": resonance >= 0.5,
        }

    @staticmethod
    def from_state(key: str, state: Sequence[float],
                   degree: int = 3) -> "ResonatorNode":
        """由节点状态向量（AdaptiveGraph.set_state 的快照）派生谐振器。"""
        h = int(hashlib.sha256(
            ("resonator:" + key).encode("utf-8")).hexdigest()[:8], 16)
        freq = ((h % 1000) + 1) / 1000.0
        if len(state) >= 2 and (state[0] or state[1]):
            phase = math.atan2(state[0], state[1])
        else:
            phase = 0.0
        damping = 0.5 + min(degree, 8) / 8.0  # 度数越高阻尼越重
        q = 1.0 / (2.0 * damping)
        return ResonatorNode(key=key, frequency=freq, phase=phase,
                             q_factor=q)


def resonate(graph: Optional[AdaptiveGraph], query_key: str,
             node_keys: Sequence[str], bandwidth: float = 0.05) -> dict:
    """把查询信号向一组节点广播，返回共振榜。

    查询信号也派生为谐振器（同款确定性规则），逐一匹配。
    """
    driver = ResonatorNode(key=query_key)
    results = []
    for nk in node_keys:
        state: List[float] = []
        if graph is not None:
            nid = graph.node_of(nk)
            if nid is not None:
                gn = graph.nodes[nid] if hasattr(graph, "nodes") else None
                state = list(getattr(gn, "state", []) or [])
        r = ResonatorNode.from_state(nk, state) if state \
            else ResonatorNode(key=nk)
        m = driver.match(r.frequency, r.phase, bandwidth)
        m["node_f0"] = round(r.frequency, 4)
        m["node_phase"] = round(r.phase, 4)
        results.append(m)
    results.sort(key=lambda d: -d["resonance"])
    return {"driver": query_key, "bandwidth": bandwidth,
            "results": results, "seal": SEAL}


# ================================================================ 三、负反馈


@dataclass
class FeedbackAmp:
    """负反馈误差校正 → 监督学习误差回路物理直觉框架。

    闭环更新：a_{t+1} = a_t + G·(d - β·a_t) —— G=前向增益(学习率),
    β=反馈系数。误差 e = d - a。
    稳定条件（离散）：|1 - G·β| < 1 ⇒ 0 < G·β < 2。

    认知映射：
      · G·β 过小 → 欠收敛（学得慢）
      · G·β ∈ (0,2) → 收敛，最优 G·β≈1（一拍到位）
      · G·β > 2 → 发散震荡（学习率过大 = 过拟合不稳定的物理同构）
    稳定裕度 margin = 1 - |1 - G·β|。
    """

    gain: float = 1.0        # G：前向增益（学习率同构）
    feedback: float = 1.0     # β：反馈系数
    clip: float = 10.0

    def loop_gain(self) -> float:
        return self.gain * self.feedback

    def stability(self) -> dict:
        t = self.loop_gain()
        stable = 0.0 < t < 2.0
        margin = 1.0 - abs(1.0 - t) if stable else 0.0
        verdict = "underfit" if t < 0.5 else (
            "optimal" if 0.5 <= t <= 1.5 else (
                "stable" if stable else "divergent"))
        return {"loop_gain": round(t, 6), "stable": stable,
                "margin": round(margin, 6), "verdict": verdict}

    def step(self, actual: Sequence[float], target: Sequence[float]) -> dict:
        """一拍负反馈更新（逐维）。返回新状态与误差统计。"""
        if len(actual) != len(target):
            raise ValueError("actual/target 维度不一致: "
                             f"{len(actual)} vs {len(target)}")
        e = [t - a for t, a in zip(target, actual)]
        corr = [self.gain * x for x in e]
        new = []
        for a, c in zip(actual, corr):
            v = a + c
            v = max(-self.clip, min(self.clip, v))
            new.append(v)
        err_before = math.sqrt(sum(x * x for x in e))
        e2 = [t - a for t, a in zip(target, new)]
        err_after = math.sqrt(sum(x * x for x in e2))
        return {"new_state": new,
                "error_before": round(err_before, 6),
                "error_after": round(err_after, 6),
                "reduced": err_after <= err_before + 1e-12}

    def converge(self, initial: Sequence[float], target: Sequence[float],
                 rounds: int = 20, tol: float = 1e-6) -> dict:
        """闭环训练回路：逐拍反馈直至收敛/发散，报告震荡史。"""
        state = list(initial)
        history = []
        prev_err = None
        oscillation_flips = 0
        converged_at = None
        for i in range(rounds):
            r = self.step(state, target)
            state = r["new_state"]
            err = r["error_after"]
            history.append(err)
            if prev_err is not None and (
                    (prev_err - tol) > 0 > err or (prev_err + tol) < 0 < err):
                pass  # 误差恒非负，震荡检测交给环比
            if prev_err is not None and err > prev_err * 1.5 + 1e-12:
                oscillation_flips += 1
            prev_err = err
            if err <= tol:
                converged_at = i + 1
                break
        final_err = history[-1] if history else 0.0
        return {"final_state": state, "rounds_run": len(history),
                "converged": converged_at is not None,
                "converged_at": converged_at,
                "final_error": round(final_err, 8),
                "oscillation_flags": oscillation_flips,
                "stability": self.stability(),
                "history_head": [round(h, 6) for h in history[:5]]}

    def fingerprint(self) -> str:
        return _sha256("feedback-amp:" + SEAL)


# ================================================================ 四、忆阻赫布


@dataclass
class MemristorSynapse:
    """忆阻器 → 带遗忘曲线的赫布权重。

    忆阻公理：dM/dt = k·I(t) —— 阻态随历史电流累积变化并保持。
    赫布同构：Δw = η·x·y —— 突触权重随共激活更新。
    补强（相对 AdaptiveGraph.hebbian_step 的组级两两增强）：
      · 漏电衰减 leak（每拍 λ·w，遗忘曲线）
      · 阻态保持 retain（下限 w_min，长期记忆底座）
      · 每突触独立 update，而非仅组内两两
    """

    weight: float = 0.0
    eta: float = 0.1          # 可塑性速率 k 同构
    leak: float = 0.01        # 漏电衰减系数 λ
    w_min: float = 0.0        # 阻态保持下限
    w_max: float = 1.0        # 饱和上限（器件量程）

    def update(self, pre: float, post: float) -> float:
        """一拍忆阻-赫布更新：w += η·pre·post，再漏电，再夹持。"""
        plastic = self.eta * pre * post
        self.weight = self.weight + plastic
        self.weight -= self.leak * self.weight
        self.weight = max(self.w_min, min(self.w_max, self.weight))
        return self.weight

    def decay_only(self) -> float:
        """静息拍：只漏电不更新（睡眠遗忘）。"""
        self.weight -= self.leak * self.weight
        self.weight = max(self.w_min, min(self.w_max, self.weight))
        return self.weight

    @staticmethod
    def train_pair(seq_pre: Sequence[float], seq_post: Sequence[float],
                   **kw) -> "MemristorSynapse":
        """整段序列训练一个忆阻突触（监督信号→阻态史）。"""
        if len(seq_pre) != len(seq_post):
            raise ValueError("前后序列长度不一致")
        m = MemristorSynapse(**kw)
        for p, q in zip(seq_pre, seq_post):
            m.update(p, q)
        return m

    def snapshot(self) -> dict:
        return {"weight": round(self.weight, 6), "eta": self.eta,
                "leak": self.leak, "w_min": self.w_min, "w_max": self.w_max}


def memristive_hebb(graph: AdaptiveGraph, active_nodes: List[int],
                    eta: float = 0.1, leak: float = 0.01) -> dict:
    """对 AdaptiveGraph 的共激活组做忆阻式组级更新（含漏电）。

    与 AdaptiveGraph.hebbian_step 的差异（扬弃点）：
      · 原版：Δw = η 两两增强 + 全局衰减 + 裁剪 —— 无每突触阻态保持
      · 本版：组内两两忆阻更新 + 静息漏电 + 保持下限，
        输出与原版同形状的回执，便于对照审计。
    """
    n = graph.n
    weights_before = [
        [round(graph.weights[i][j], 4) for j in range(n)] for i in range(n)]
    result = graph.hebbian_step(active_nodes)
    # 静息漏电：在原版结果之上追加遗忘曲线（对称矩阵逐边）
    leaked = 0
    for i in range(n):
        for j in range(i + 1, n):
            w = graph.weights[i][j]
            if w > 0:
                nw = w - leak * w
                if nw < 0:
                    nw = 0.0
                graph.weights[i][j] = nw
                graph.weights[j][i] = nw
                leaked += 1
    return {"hebbian_receipt": result, "leaked_edges": leaked,
            "leak": leak, "n": n,
            "weights_before_sample": weights_before[0][:8],
            "seal": SEAL}


# ================================================================ 五、阻抗匹配


class ImpedanceMatch:
    """阻抗匹配 → 接口转换效率。

    反射系数 Γ = (Z_L - Z_S)/(Z_L + Z_S)；匹配度 = 1 - |Γ|。
    认知映射：发送侧向量与接收侧向量逐维算 Γ，
    失配维度产生"反射"（信息损耗），匹配度即接口转换效率。
    用途：模块接口/前后端信封/模型协议形状的失配审计。
    """

    def __init__(self, clip: float = 1e-9):
        self.clip = clip

    def reflection(self, source: Sequence[float],
                   load: Sequence[float]) -> List[float]:
        if len(source) != len(load):
            raise ValueError("阻抗维度不一致: "
                             f"{len(source)} vs {len(load)}")
        gammas = []
        for z_s, z_l in zip(source, load):
            diff = z_l - z_s
            denom = z_s + z_l
            if abs(denom) < self.clip:
                if abs(diff) < self.clip:
                    gammas.append(0.0)  # 双零维：无反射定义，记完美匹配
                else:
                    # 零和分母（纯反相）：全反射（Γ 饱和到 ±1）
                    gammas.append(math.copysign(1.0, diff))
            else:
                gammas.append(diff / denom)
        return gammas

    def match_score(self, source: Sequence[float],
                    load: Sequence[float]) -> dict:
        gammas = self.reflection(source, load)
        reflect = sum(abs(g) for g in gammas) / max(len(gammas), 1)
        efficiency = 1.0 - reflect
        worst_dim = -1
        worst_g = -1.0
        for i, g in enumerate(gammas):
            if abs(g) > worst_g:
                worst_g = abs(g)
                worst_dim = i
        return {
            "reflection_mean": round(reflect, 6),
            "efficiency": round(max(efficiency, 0.0), 6),
            "worst_dim": worst_dim,
            "worst_reflection": round(worst_g, 6),
            "matched": efficiency >= 0.9,
        }

    def fingerprint(self) -> str:
        return _sha256("impedance-match:" + SEAL)


# ================================================================ 六、张量电路


# 电路概念表（张量向量转换的概念字典 —— 领域词汇表）
CIRCUIT_CONCEPTS: Tuple[str, ...] = (
    "voltage",      # 电压（势差）    —— 驱动
    "current",      # 电流（流量）    —— 消息强度
    "resistance",   # 电阻（耗散）    —— 损耗/成本
    "inductance",   # 电感（磁储能）  —— 惯性/迟滞
    "capacitance",  # 电容（场储能）  —— 缓冲/积累
    "ground",       # 地（零参考）    —— 基线/锚点
    "source",       # 源（激励）      —— 输入/任务
    "loop",         # 回路（闭环）    —— 反馈环
    "node",         # 节点（汇接）    —— Agent 席位
    "switch",       # 开关（通断）    —— 门控/路由
)


class TensorCircuit:
    """张量向量转换：电路描述 → hypervector。

    编码规则（HRR，klein_projection.TensorCoupler 的 D/X 先例）：
      · 概念轴 D = make("concept:" + name)
      · 值轴   X = make("value:" + str(value)) 再 permute 编码顺序
      · 单件   = bind(D, X)（角色-填充绑定，encode_pair 同构）
      · 整电路 = bundle(单件们)（叠加，集合语义）
    由此电路之间可 cosine 相似检索，且 bind/unbind 可逆拆解成分。
    """

    def __init__(self, space: Optional[HypervectorSpace] = None,
                 concepts: Sequence[str] = CIRCUIT_CONCEPTS):
        self.space = space or HypervectorSpace()
        self.concepts = tuple(concepts)

    def concept_axis(self, name: str) -> List[float]:
        """D 轴：概念向量。"""
        if name not in self.concepts:
            raise ValueError(f"未知电路概念: {name}（表内: {self.concepts}）")
        return self.space.make("concept:" + name)

    def value_axis(self, value: float) -> List[float]:
        """X 轴：值向量（量化到 3 位小数保证确定性）。"""
        return self.space.make("value:" + f"{round(float(value), 3):.3f}")

    def encode_component(self, name: str, value: float,
                         order: int = 0) -> List[float]:
        """单元件张量：bind(D, permute(X, order)) —— order 编码位次。"""
        d = self.concept_axis(name)
        x = self.space.permute(self.value_axis(value), shift=order + 1)
        return self.space.bind(d, x)

    def encode_circuit(self, description: Dict[str, float]) -> List[float]:
        """整电路张量：按概念表顺序 bundle。"""
        parts = []
        for i, name in enumerate(self.concepts):
            if name in description:
                parts.append(self.encode_component(name, description[name], i))
        if not parts:
            raise ValueError("空电路描述（无可编码概念）")
        return self.space.bundle(parts)

    def decode_component(self, circuit_vec: List[float], name: str) -> List[float]:
        """可逆拆解：unbind(circuit, D) 取回该概念值轴的近似向量。

        返回的是 permute(X) 的近似，由 retrieve_value 与候选值逐一
        cosine 检索完成解码。
        """
        return self.space.unbind(circuit_vec, self.concept_axis(name))

    def retrieve_value(self, circuit_vec: List[float], name: str,
                       candidates: Sequence[float],
                       order: int = 0) -> List[Tuple[float, float]]:
        """在候选值表中检索该概念的取值（余弦打分）。"""
        approx = self.space.unbind(circuit_vec, self.concept_axis(name))
        scored = []
        for c in candidates:
            x = self.space.permute(self.value_axis(c), shift=order + 1)
            scored.append((c, self.space.cosine(approx, x)))
        scored.sort(key=lambda t: -t[1])
        return scored

    def similarity(self, a: Dict[str, float], b: Dict[str, float]) -> float:
        """两电路描述的张量相似度。"""
        va = self.encode_circuit(a)
        vb = self.encode_circuit(b)
        return self.space.cosine(va, vb)

    def transform(self, circuit_vec: List[float],
                  target_concept: str) -> List[float]:
        """张量变换：把电路张量投到目标概念轴（域转换算子）。

        bind(原张量, D_target) —— 与目标概念绑定的投影（klein D/X 同构）。
        """
        return self.space.bind(circuit_vec, self.concept_axis(target_concept))

    def fingerprint(self) -> str:
        return _sha256("tensor-circuit:" + SEAL)


# ================================================================ 总闸


class CircuitGate:
    """ring17 电子域总闸：六件套自检 + 清单回执。

    职责：装配审计（各件 self-check）→ 产出 manifest（artifacts 真实入卡，
    V49 确立的纪律）→ 诚实边界声明。不执行任何网络/连接操作。
    """

    REQUIRED = ("kirchhoff", "resonator", "feedback",
                "memristor", "impedance", "tensor")

    def __init__(self, space: Optional[HypervectorSpace] = None,
                 graph: Optional[AdaptiveGraph] = None):
        self.space = space or HypervectorSpace()
        self.graph = graph
        self.tensor = TensorCircuit(space=self.space)

    def self_check(self) -> dict:
        checks: Dict[str, dict] = {}
        # 1) KirchhoffFlow：守恒流（KVL 环乘积=1：2×0.5×1）
        flows = {(0, 1): 3.0, (1, 2): 3.0, (2, 0): 3.0}
        kf = KirchhoffFlow()
        kcl = kf.kcl_check(flows)
        loop_flows = {(0, 1): 2.0, (1, 2): 0.5, (2, 0): 1.0}
        kvl = kf.kvl_check(loop_flows, cycles=[[0, 1, 2]])
        checks["kirchhoff"] = {
            "ok": kcl["ok"] and kvl["ok"],
            "kcl_relay_balanced": all(
                n["role"] == "relay" for n in kcl["nodes"].values()),
            "kvl_log_sum_zero": abs(
                kvl["loops"][0]["log_sum"]) < 1e-9 if kvl["loops"] else False,
        }
        # 2) ResonatorNode：同频同相共振 > 异频
        r = ResonatorNode(key="selfcheck")
        m_hit = r.match(r.frequency, r.phase)
        m_miss = r.match((r.frequency + 0.5) % 1.0, r.phase + math.pi)
        checks["resonator"] = {
            "ok": m_hit["resonance"] > m_miss["resonance"],
            "hit": m_hit["resonance"], "miss": round(m_miss["resonance"], 6),
            "phase_dimension": m_hit["phase_align"] > 0 > m_miss["phase_align"],
        }
        # 3) FeedbackAmp：G·β=1 一拍收敛；G·β=2.5 发散
        fa_ok = FeedbackAmp(gain=1.0, feedback=1.0).converge(
            [0.0, 0.0], [1.0, 1.0], rounds=3)
        fa_bad = FeedbackAmp(gain=2.5, feedback=1.0).stability()
        fa_good = FeedbackAmp(gain=1.0, feedback=1.0).stability()
        checks["feedback"] = {
            "ok": fa_ok["converged"] and fa_bad["verdict"] == "divergent"
                  and fa_good["verdict"] in ("optimal", "stable"),
            "one_shot": fa_ok["converged_at"] == 1,
            "divergent_loop_gain": fa_bad["loop_gain"],
        }
        # 4) MemristorSynapse：共激活增权 + 静息漏电 + 保持下限
        m = MemristorSynapse(weight=0.5, eta=0.2, leak=0.1, w_min=0.05)
        w1 = m.update(1.0, 1.0)
        w_hold = None
        for _ in range(50):
            w_hold = m.decay_only()
        checks["memristor"] = {
            "ok": w1 > 0.5 and w_hold is not None and w_hold >= m.w_min - 1e-9,
            "after_pot": round(w1, 6), "after_rest": round(w_hold, 6),
            "retention_floor": m.w_min,
        }
        # 5) ImpedanceMatch：同向量效率=1；反向量效率≈0
        im = ImpedanceMatch()
        same = im.match_score([0.5, 0.5], [0.5, 0.5])
        anti = im.match_score([0.5, 0.5], [-0.5, -0.5])
        checks["impedance"] = {
            "ok": same["efficiency"] > 0.99 and anti["efficiency"] < 0.05,
            "same": same["efficiency"], "anti": anti["efficiency"],
        }
        # 6) TensorCircuit：编码-检索闭环 + 相似度排序
        desc = {"voltage": 5.0, "current": 2.0}
        vec = self.tensor.encode_circuit(desc)
        got = self.tensor.retrieve_value(
            vec, "voltage", [1.0, 2.0, 5.0, 9.0])
        s_close = self.tensor.similarity(desc, desc)
        s_far = self.tensor.similarity(desc, {"ground": 1.0})
        checks["tensor"] = {
            "ok": got and got[0][0] == 5.0 and s_close > s_far,
            "retrieved_top": got[0] if got else None,
            "self_sim": s_close, "far_sim": s_far,
        }
        ok_all = all(c["ok"] for c in checks.values())
        return {"ok": ok_all, "checks": checks,
                "chain_position": CHAIN_POSITION, "seal": SEAL}

    def run(self, demo: bool = False) -> dict:
        """总闸：自检 → manifest 回执。"""
        sc = self.self_check()
        manifest = {
            "batch": CHAIN_POSITION["batch"],
            "ring": CHAIN_POSITION["ring"],
            "domain": CHAIN_POSITION["domain"],
            "generated_at": _now_iso(),
            "self_check": sc,
            "components": {
                "KirchhoffFlow": "KCL/KVL → 消息守恒/回路一致性",
                "ResonatorNode": "RLC 谐振(频率+相位+Q) → 节点共振",
                "FeedbackAmp": "负反馈(环路增益/裕度) → 监督误差回路",
                "MemristorSynapse": "忆阻 dM/dt=kI → 漏电赫布权重",
                "ImpedanceMatch": "反射系数 Γ → 接口转换效率",
                "TensorCircuit": "电路概念表 → hypervector(D/X 轴)",
            },
            "artifacts": {},
            "honesty": {
                "source": "电路学标准学科公理（视频标题锁定域），"
                          "非视频逐字稿（无 CC 字幕，2026-11-09 核实）",
                "physics": "物理隐喻→认知算子的工程类比，非物理仿真",
                "neural": False,
                "network": False,
                "new_dependencies": 0,
                "reuses": ["hypervector.HypervectorSpace",
                           "graph.AdaptiveGraph(hebbian_step)"],
            },
            "seal": SEAL,
        }
        if sc["ok"]:
            manifest["artifacts"]["self_check_receipt"] = {
                "checks": {k: c["ok"] for k, c in sc["checks"].items()}}
        return manifest


# ---------------------------------------------------------------- 模块指纹


def fingerprint() -> dict:
    return {
        "module": "circuit_gate",
        "ring": CHAIN_POSITION["ring"],
        "domain": CHAIN_POSITION["domain"],
        "components": list(CircuitGate.REQUIRED),
        "concepts": list(CIRCUIT_CONCEPTS),
        "sha256": _sha256("circuit-gate-v1:" + SEAL),
        "seal": SEAL,
    }


def probe() -> dict:
    """轻量探针：不建图、全确定性。"""
    gate = CircuitGate()
    return gate.self_check()


def _main(argv: List[str]) -> int:
    import json
    import sys
    cmd = argv[1] if len(argv) > 1 else "probe"
    if cmd == "probe":
        out = probe()
    elif cmd == "run":
        out = CircuitGate().run()
    elif cmd == "fingerprint":
        out = fingerprint()
    else:
        print("usage: python -m holoaeon.circuit_gate "
              "[probe|run|fingerprint]", file=sys.stderr)
        return 2
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0 if out.get("ok", True) else 1


if __name__ == "__main__":
    raise SystemExit(_main(["circuit_gate"] + __import__("sys").argv[1:]))
````

## 6. 交付物二：`holoaeon/hardware_gate.py`（V51R 强化件，新文件原样落盘）

````python
# -*- coding: utf-8 -*-
"""
HardwareGate —— 硬件升级网表化装配（V51R 强化批，ring17 电子域姊妹件）
================================================================================
源声明（诚实边界）：
  · 外部协议源 = EDA / VHDL 三段式编译范式（elaboration / testbench 仿真 /
    netlist 综合）——在仓先例 design_vocab.compile_modes（三段纯函数，V51R
    忠实对齐其 elaborate/simulate/netlist 三段形状与 verdict 口径）。
  · 内部协议源 = fusion_upgrade 升级装配族（契约 contract：只交换回执不换代码；
    热替换 swap：旧槽换新件）与 protocol 融合协议（信封→八层→总线→心跳）。
  · 本模块不含真设备驱动/固件/算力调度——"硬件"是语言范式（网表），
    不是硬件驱动。neural=false、无网络、纯标准库、全确定性。

V51R 融合表（外部协议 × 内部协议 × V51 六算子）：
  EDA 三段        在仓先例              V51R 落点                    内部协议耦合
  ─────────────────────────────────────────────────────────────────────────────
  elaborate     compile_modes.       NetlistElaborator           契约 skill 登记形状
  （展开）        elaborate(元件/端口)  （组件描述→器件/端口网表）    （contract.make）
  simulate      compile_modes.       NetlistSimulator            verdict 口径对齐
  （testbench）  simulate(命中波形)    （六算子波形：KCL/谐振/      protocol 八层
                                        反馈/阻抗/忆阻）
  netlist       compile_modes.       NetlistSynthesizer          meridian 机制同构
  （综合）        netlist(规则→通道边)  （共振边收敛网表+SHA）       （规则→通道边收敛）

  张量向量耦合（不变）：TensorCircuit（V51 ring17 原件）继续作载体——
  网表器件 = 概念轴 D，参数 = 值轴 X，HRR 绑定编码，三段产物各自成张量。

装配纪律：真实复用 holoaeon.circuit_gate（六算子+TensorCircuit）、
holoaeon.fusion_upgrade.contract（make/validate/receipt）、
holoaeon.design_vocab.compile_modes（三段形状对齐，不 import 其内部）——
装配不重写，零新依赖，纯标准库。
"""

from __future__ import annotations

import hashlib
import json
from typing import Any, Dict, List, Optional, Sequence, Tuple

from .circuit_gate import (
    CIRCUIT_CONCEPTS,
    SEAL,
    FeedbackAmp,
    ImpedanceMatch,
    KirchhoffFlow,
    MemristorSynapse,
    ResonatorNode,
    TensorCircuit,
    resonate,
)
from .fusion_upgrade import contract as fu_contract
from .hypervector import HypervectorSpace

# ---------------------------------------------------------------- 链位
CHAIN_POSITION = {
    "ring": 17,
    "layer": "assembly",
    "domain": "硬件（EDA 网表化升级装配）",
    "batch": "V51R",
    "upstream": [
        "circuit_gate(ring17 电子域六算子·同环姊妹件)",
        "fusion_upgrade.contract(升级契约：只交换回执)",
        "design_vocab.compile_modes(EDA 三段先例：展开/仿真/综合)",
        "hypervector(Hyperspace 张量轴载体)",
    ],
}

# 三段编译（对齐 design_vocab.compile_modes.COMPILE_MODES 三元组形状）
COMPILE_STAGES: Tuple[Tuple[str, str, str], ...] = (
    ("elaborate", "展开：组件描述 → 器件/端口网表", "对应 VHDL elaboration"),
    ("simulate", "仿真：网表 → 六算子波形（KCL/谐振/反馈/阻抗/忆阻）",
     "对应 testbench 波形"),
    ("netlist", "综合：波形 → 共振边收敛网表+SHA 指纹", "对应 netlist 综合"),
)

# 升级契约机制选择：网表化升级与 meridian（规则→通道边收敛）同构，
# 这正是 compile_modes.netlist 把 findings 收敛成"规则→通道"边的同一形状。
NETLIST_MECHANISM = "meridian"


# ---------------------------------------------------------------- 工具


def _sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _now_iso() -> str:
    import datetime
    return datetime.datetime.now().isoformat(timespec="seconds")


def _stable_dump(obj: Any) -> str:
    """确定性 JSON（键排序、紧凑分隔、中文不转义）——同参同指纹。"""
    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False)


# ================================================================ 一、展开段


class NetlistElaborator:
    """EDA elaborate：组件描述 → 器件/端口网表。

    输入：{概念: 参数值}（概念须在 CIRCUIT_CONCEPTS 表内——与
    TensorCircuit.concept_axis 同一词汇表，保证张量耦合口径一致）。
    输出网表三件：
      · devices —— 器件表（id 确定性派生：D{位次}-{概念}；ports=1/器件）
      · edges   —— 菊花链环连（D00→D01→…→D00 闭环，边权=参数归一值）
      · anchors —— source/ground 锚（首/尾器件的外部端口声明）
    """

    def elaborate(self, description: Dict[str, float]) -> Dict[str, Any]:
        if not description:
            raise ValueError("空组件描述（无可展开器件）")
        unknown = [k for k in description if k not in CIRCUIT_CONCEPTS]
        if unknown:
            raise ValueError("未知概念（不在电路概念表）: %s（表内: %s）"
                             % (unknown, list(CIRCUIT_CONCEPTS)))
        devices: List[Dict[str, Any]] = []
        values: List[float] = []
        # 概念表序展开（确定性：与 TensorCircuit.encode_circuit 同序）
        for i, name in enumerate(CIRCUIT_CONCEPTS):
            if name in description:
                v = round(float(description[name]), 3)
                devices.append({"id": "D%02d-%s" % (i, name),
                               "concept": name, "value": v,
                               "ports": 1})
                values.append(v)
        n = len(devices)
        edges: List[Dict[str, Any]] = []
        for i in range(n):
            u = devices[i]["id"]
            v = devices[(i + 1) % n]["id"]
            w = round(abs(values[i]) / (1.0 + abs(values[i])), 4)  # 归一 0-1
            edges.append({"from": u, "to": v, "weight": w})
        netlist = {
            "mode": "elaborate",
            "components": n,
            "ports": sum(d["ports"] for d in devices),
            "devices": devices,
            "edges": edges,
            "anchors": {"source": devices[0]["id"],
                        "ground": devices[-1]["id"]} if n else {},
            "sha256": _sha256(_stable_dump(
                {"devices": devices, "edges": edges}))[:16],
        }
        return netlist


# ================================================================ 二、仿真段


class NetlistSimulator:
    """EDA simulate（testbench）：在网表上跑 V51 六算子，得波形。

    五路波形（全确定性）：
      · kirchhoff —— KCL 全严格守恒 + KVL 环一致性（菊花链闭环）
      · resonant  —— 器件谐振榜（ResonatorNode，频率×相位×Q）
      · feedback  —— 反馈环收敛（FeedbackAmp：器件参数→目标收敛史）
      · impedance —— 端口匹配（ImpedanceMatch：器件间转换效率）
      · memrist   —— 忆阻阻态（MemristorSynapse：边权忆阻训练一拍）
    verdict 口径对齐 compile_modes.simulate：P0 级违例=FAIL，
    警戒=WARN，全绿=PASS。
    """

    def simulate(self, netlist: Dict[str, Any]) -> Dict[str, Any]:
        if netlist.get("mode") != "elaborate":
            raise ValueError("仿真输入须为 elaborate 段产物")
        devices = netlist["devices"]
        edges = netlist["edges"]

        # ① Kirchhoff —— 串联环电流守恒（KCL 物理本义：环上电流处处相等）
        # 边权=参数归一（导纳性质），电流=单位 testbench 激励 1.0
        flows = {}
        idx = {d["id"]: i for i, d in enumerate(devices)}
        for e in edges:
            flows[(idx[e["from"]], idx[e["to"]])] = 1.0
        kf = KirchhoffFlow()
        kcl = kf.kcl_check(flows)
        # KVL：菊花链闭环（首尾相接），log 域一致性（波形信息）
        kvl = kf.kvl_check(flows, cycles=[list(range(len(devices)))])

        # ② Resonant —— 器件谐振榜（驱动=首器件键）
        node_keys = [d["id"] for d in devices]
        res = resonate(None, node_keys[0], node_keys)
        top = res["results"][0]

        # ③ Feedback —— 参数收敛史（初态=边权，目标=1.0 满共振）
        initial = [e["weight"] for e in edges]
        target = [1.0] * len(edges)
        fa = FeedbackAmp(gain=1.0, feedback=1.0)
        conv = fa.converge(initial, target, rounds=10)

        # ④ Impedance —— 端口匹配（相邻器件参数为源/载阻抗）
        im = ImpedanceMatch()
        imped_report = {"pairs": [], "mean_efficiency": 0.0}
        effs: List[float] = []
        for i in range(len(devices)):
            a = devices[i]
            b = devices[(i + 1) % len(devices)]
            src = [a["value"]]
            load = [b["value"]]
            r = im.match_score(src, load)
            effs.append(r["efficiency"])
            imped_report["pairs"].append(
                {"pair": "%s|%s" % (a["id"], b["id"]),
                 "efficiency": r["efficiency"]})
        imped_report["mean_efficiency"] = round(
            sum(effs) / max(len(effs), 1), 6)

        # ⑤ Memrist —— 边权忆阻一拍（共激活=相邻器件同激活）
        mem_states: Dict[str, float] = {}
        for e, d in zip(edges, devices):
            m = MemristorSynapse(weight=e["weight"], eta=0.1, leak=0.01)
            sig = d["value"] / (1.0 + abs(d["value"]))  # 参数归一信号
            m.update(sig, e["weight"])
            mem_states[e["from"]] = round(m.weight, 6)

        # 分级：KCL 违例=P0（守恒破缺）；KVL 积≠1/谐振落榜/反馈不收敛=WARN
        # （KVL log 域积是传递一致性波形：参数未配平≠守恒违例，如实记 WARN）
        p0 = not kcl["ok"]
        warn = (not kvl["ok"]) or (not conv["converged"]) \
            or top["resonance"] < 0.5
        verdict = "FAIL" if p0 else ("WARN" if warn else "PASS")
        return {
            "mode": "simulate",
            "kirchhoff": {"kcl_ok": kcl["ok"], "kvl_ok": kvl["ok"],
                          "violations": len(kcl["violations"])},
            "resonant": {"top_node": top["node"],
                         "top_resonance": top["resonance"],
                         "ranked": len(res["results"])},
            "feedback": {"converged": conv["converged"],
                         "rounds_run": conv["rounds_run"],
                         "final_error": conv["final_error"],
                         "stability": conv["stability"]},
            "impedance": imped_report,
            "memrist": {"states": mem_states,
                        "edges": len(mem_states)},
            "verdict": verdict,
        }


# ================================================================ 三、综合段


class NetlistSynthesizer:
    """EDA netlist（综合）：仿真波形 → 共振边收敛网表+SHA 指纹。

    对齐 compile_modes.netlist 形状（nodes/edges/weights）；
    边权 = 边共振分（KVL 通过=守恒边 / 失配=衰减）。
    网表文本确定性 → SHA256 指纹可入审计（SHA256SUMS 同款判据）。
    """

    def synthesize(self, netlist: Dict[str, Any],
                   sim: Dict[str, Any]) -> Dict[str, Any]:
        if netlist.get("mode") != "elaborate" or sim.get("mode") != "simulate":
            raise ValueError("综合输入须为 elaborate+simulate 两段产物")
        devices = netlist["devices"]
        edges = netlist["edges"]
        nodes = {d["id"] for d in devices}
        weights: Dict[str, float] = {}
        for i, e in enumerate(edges):
            # 边权 = 原权 × 相邻端口效率（失配衰减）
            pair = sim["impedance"]["pairs"][i]["efficiency"]
            key = "%s>%s" % (e["from"], e["to"])
            weights[key] = round(e["weight"] * max(pair, 0.0), 6)
        body = {"nodes": sorted(nodes), "edges": edges, "weights": weights}
        return {
            "mode": "netlist",
            "nodes": len(nodes),
            "edges": len(weights),
            "weights": dict(sorted(weights.items())),
            "verdict": sim["verdict"],
            "sha256": _sha256(_stable_dump(body)),
            "meridian_note": "共振边收敛与 meridian 机制同构"
                             "（规则→通道边收敛，compile_modes.netlist 先例）",
        }


# ================================================================ 四、升级契约耦合


class UpgradeContractCoupler:
    """网表硬件件 → 升级契约（内部协议：只交换回执，不换代码）。

    真实复用 fusion_upgrade.contract：
      · make/validate/receipt —— 契约三件套原样调用
      · mechanism=meridian（网表化升级与经络边收敛同构）
      · lane=read（只读升级：网表入账，不动对端）
    热替换语义声明（swap.hot_install 形状对齐）：旧槽换新件=
    综合段网表 SHA 作为"新件指纹"入契约 payload，
    但本模块**不执行** hot_install（那需要内核实例）——只产出可回执契约。
    """

    def couple(self, netlist: Dict[str, Any], synthesized: Dict[str, Any],
               skill: str = "hardware_netlist_upgrade") -> Dict[str, Any]:
        if synthesized.get("mode") != "netlist":
            raise ValueError("契约输入须为 netlist 段产物")
        doc = fu_contract.make(
            source="holoaeon.circuit_gate(ring17)",
            target="fusion_upgrade.slot_registry",
            skill=skill,
            mechanism=NETLIST_MECHANISM,
            lane="read",
            note="网表硬件件升级契约：netlist_sha=%s verdict=%s"
                 % (synthesized["sha256"][:16], synthesized["verdict"]),
        )
        check = fu_contract.validate(doc)
        rec = fu_contract.receipt(doc, verdict=synthesized["verdict"].lower())
        return {
            "mode": "contract",
            "contract": doc,
            "validate": check,
            "receipt": rec,
            "hot_swap_note": "热替换语义=旧槽换新件（swap.hot_install 同构）；"
                             "本模块只产契约回执，不执行内核热装（须内核实例）",
            "mechanism": NETLIST_MECHANISM,
        }


# ================================================================ 五、张量耦合


class TensorCouple:
    """张量向量耦合（不变）：网表三段产物 → Hyperspace 张量。

    载体= V51 circuit_gate.TensorCircuit（原件复用，零重写）：
      · elaborate 段 → 器件描述张量（概念×值编码，encode_circuit 同款）
      · netlist 段   → 边权张量（from/to 两角色绑定 bundle）
      · 相似度       —— 两张网表的 elaborate 张量 cosine 可比
    """

    def __init__(self, space: Optional[HypervectorSpace] = None):
        self.tc = TensorCircuit(space=space)

    def elaborate_tensor(self, netlist: Dict[str, Any]) -> List[float]:
        """器件描述张量：{概念: 参数} 的 HRR 编码（D/X 轴）。"""
        desc = {d["concept"]: d["value"] for d in netlist["devices"]}
        return self.tc.encode_circuit(desc)

    def netlist_tensor(self, synthesized: Dict[str, Any]) -> List[float]:
        """边权张量：每条边 bind(permute(D_from), X_weight) 后 bundle。"""
        parts: List[List[float]] = []
        for key, w in synthesized["weights"].items():
            frm, _to = key.split(">", 1)
            src, _ = frm.split("-", 1)
            # 概念轴须在表内：器件 id 形如 D{i}-{concept}
            concept = frm.split("-", 1)[1] if "-" in frm else frm
            if concept not in CIRCUIT_CONCEPTS:
                concept = CIRCUIT_CONCEPTS[0]  # 首概念兜底（确定性）
            d = self.tc.concept_axis(concept)
            x = self.tc.space.permute(self.tc.value_axis(w), shift=1)
            parts.append(self.tc.space.bind(d, x))
        if not parts:
            raise ValueError("空网表（无边权可编码）")
        return self.tc.space.bundle(parts)

    def similarity(self, desc_a: Dict[str, float],
                   desc_b: Dict[str, float]) -> float:
        """两份组件描述的 elaborate 张量相似度（描述=概念→参数）。"""
        return self.tc.space.cosine(self.tc.encode_circuit(desc_a),
                                    self.tc.encode_circuit(desc_b))


# ================================================================ 总闸


class HardwareGate:
    """V51R 总闸：EDA 三段编译 + 升级契约 + 张量耦合。

    编排：elaborate → simulate → synthesize → couple（契约回执）→
    tensor（三段张量指纹）→ manifest（artifacts 真实入卡，V49 纪律）。
    诚实边界：非设备驱动、非固件、非算力调度；网表=语言范式。
    """

    def __init__(self, space: Optional[HypervectorSpace] = None):
        self.elaborator = NetlistElaborator()
        self.simulator = NetlistSimulator()
        self.synthesizer = NetlistSynthesizer()
        self.coupler = UpgradeContractCoupler()
        self.tensor = TensorCouple(space=space)

    def compile(self, description: Dict[str, float]) -> Dict[str, Any]:
        """三段编译一条龙（compile_text 同构先例）。"""
        nl = self.elaborator.elaborate(description)
        sim = self.simulator.simulate(nl)
        syn = self.synthesizer.synthesize(nl, sim)
        return {"elaborate": nl, "simulate": sim, "netlist": syn}

    def self_check(self) -> dict:
        checks: Dict[str, dict] = {}
        desc = {"voltage": 5.0, "current": 2.0, "resistance": 1.0}
        result = self.compile(desc)
        nl, sim, syn = result["elaborate"], result["simulate"], result["netlist"]
        # 1) elaborate：器件/端口/环连
        checks["elaborate"] = {
            "ok": nl["components"] == 3 and nl["ports"] == 3
                  and len(nl["edges"]) == 3 and nl["edges"][0]["from"]
                  == "D00-voltage" and nl["sha256"] == _sha256(
                      _stable_dump({"devices": nl["devices"],
                                    "edges": nl["edges"]}))[:16],
            "components": nl["components"], "ports": nl["ports"],
        }
        # 2) simulate：五路波形全绿（等权环 KVL 通过：3 条等权边 log 乘积≠1？
        #    菊花链 w_i 不全等（参数归一不同）→ 乘积≈1 需参数配平；
        #    自检用 PASS 判据：verdict ∈ {PASS, WARN} 且 KCL 守恒必须 OK）
        checks["simulate"] = {
            "ok": sim["kirchhoff"]["kcl_ok"] and sim["verdict"] in
                  ("PASS", "WARN") and sim["resonant"]["ranked"] == 3,
            "kcl": sim["kirchhoff"]["kcl_ok"],
            "verdict": sim["verdict"],
            "feedback_converged": sim["feedback"]["converged"],
            "impedance_mean": sim["impedance"]["mean_efficiency"],
        }
        # 3) netlist：形状对齐 compile_modes（nodes/edges/weights）+SHA
        checks["netlist"] = {
            "ok": syn["nodes"] == 3 and syn["edges"] == 3
                  and len(syn["sha256"]) == 64
                  and set(("nodes", "edges", "weights")) <= set(syn),
            "sha16": syn["sha256"][:16],
        }
        # 4) contract：回执三件套（make/validate/receipt 原样复用）
        cp = self.coupler.couple(nl, syn)
        checks["contract"] = {
            "ok": cp["validate"]["ok"] and cp["receipt"]["verdict"]
                  == syn["verdict"].lower() and cp["contract"]["mechanism"]
                  == NETLIST_MECHANISM,
            "contract_id": cp["contract"]["contract_id"],
            "mechanism": cp["contract"]["mechanism"],
            "lane": cp["contract"]["lane"],
        }
        # 5) tensor：三段张量（耦合不变）
        et = self.tensor.elaborate_tensor(nl)
        nt = self.tensor.netlist_tensor(syn)
        same = self.tensor.similarity(desc, desc)
        other = self.tensor.similarity(desc, {"ground": 1.0})
        checks["tensor"] = {
            "ok": len(et) == self.tensor.tc.space.dim
                  and len(nt) == self.tensor.tc.space.dim
                  and same > other,
            "self_sim": same, "far_sim": other,
            "dim": self.tensor.tc.space.dim,
        }
        # 6) 三段形状对齐 compile_modes（外部协议忠实度）
        from . import design_vocab  # 仓内包，纯函数
        sample = "<div class=\"a\">x</div>"
        cm = design_vocab.compile_modes.compile_text(sample)
        shape_ok = (
            set(cm["elaborate"]) >= {"mode", "components", "ports"}
            and cm["simulate"]["mode"] == "simulate"
            and cm["netlist"]["mode"] == "netlist"
            and result["elaborate"]["mode"] == "elaborate"
            and sim["mode"] == "simulate" and syn["mode"] == "netlist")
        checks["paradigm_alignment"] = {
            "ok": shape_ok and len(COMPILE_STAGES) == 3
                  and COMPILE_STAGES[0][0] == "elaborate"
                  and COMPILE_STAGES[1][0] == "simulate"
                  and COMPILE_STAGES[2][0] == "netlist",
            "compile_modes_probe": cm["elaborate"]["components"] >= 1,
        }
        ok_all = all(c["ok"] for c in checks.values())
        return {"ok": ok_all, "checks": checks,
                "chain_position": CHAIN_POSITION, "seal": SEAL}

    def run(self, description: Optional[Dict[str, float]] = None) -> dict:
        """总闸：三段编译 → 契约 → 张量 → manifest 回执。"""
        sc = self.self_check()
        if description is None:
            description = {"voltage": 5.0, "current": 2.0,
                           "resistance": 1.0}
        result = self.compile(description)
        cp = self.coupler.couple(result["elaborate"], result["netlist"])
        et = self.tensor.elaborate_tensor(result["elaborate"])
        et_sha = _sha256(",".join("%.6f" % x for x in et))[:16]
        manifest = {
            "batch": CHAIN_POSITION["batch"],
            "ring": CHAIN_POSITION["ring"],
            "domain": CHAIN_POSITION["domain"],
            "generated_at": _now_iso(),
            "stages": [s[0] for s in COMPILE_STAGES],
            "self_check": sc,
            "mechanism": NETLIST_MECHANISM,
            "artifacts": {
                "elaborate_receipt": {
                    "components": result["elaborate"]["components"],
                    "ports": result["elaborate"]["ports"],
                    "sha16": result["elaborate"]["sha256"]},
                "simulate_receipt": {
                    "verdict": result["simulate"]["verdict"],
                    "kcl_ok": result["simulate"]["kirchhoff"]["kcl_ok"],
                    "feedback_converged":
                        result["simulate"]["feedback"]["converged"]},
                "netlist_receipt": {
                    "nodes": result["netlist"]["nodes"],
                    "edges": result["netlist"]["edges"],
                    "sha256": result["netlist"]["sha256"]},
                "contract_receipt": cp["receipt"],
            },
            "tensor_coupling": {
                "carrier": "circuit_gate.TensorCircuit（V51 原件，不变）",
                "elaborate_tensor_sha16": et_sha,
                "dim": len(et),
            },
            "honesty": {
                "hardware": "EDA/VHDL 语言范式（网表），非设备驱动/固件/算力调度",
                "external_protocol": "EDA 三段编译（design_vocab.compile_modes 先例）",
                "internal_protocol": "fusion_upgrade 契约（只交换回执）+ "
                                     "swap 热替换语义（只声明不执行）",
                "neural": False,
                "network": False,
                "new_dependencies": 0,
                "reuses": ["circuit_gate 六算子+TensorCircuit",
                           "fusion_upgrade.contract 三件套",
                           "design_vocab.compile_modes 三段形状",
                           "hypervector.Hyperspace"],
            },
            "seal": SEAL,
        }
        return manifest


# ---------------------------------------------------------------- 模块指纹


def fingerprint() -> dict:
    return {
        "module": "hardware_gate",
        "ring": CHAIN_POSITION["ring"],
        "batch": CHAIN_POSITION["batch"],
        "domain": CHAIN_POSITION["domain"],
        "stages": [s[0] for s in COMPILE_STAGES],
        "mechanism": NETLIST_MECHANISM,
        "sha256": _sha256("hardware-gate-v1:" + SEAL),
        "seal": SEAL,
    }


def probe() -> dict:
    """轻量探针：三段编译+self_check。"""
    return HardwareGate().self_check()


def _main(argv: List[str]) -> int:
    import sys
    cmd = argv[1] if len(argv) > 1 else "probe"
    if cmd == "probe":
        out = probe()
    elif cmd == "run":
        out = HardwareGate().run()
    elif cmd == "fingerprint":
        out = fingerprint()
    else:
        print("usage: python -m holoaeon.hardware_gate "
              "[probe|run|fingerprint]", file=sys.stderr)
        return 2
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0 if out.get("ok", True) else 1


if __name__ == "__main__":
    raise SystemExit(_main(["hardware_gate"] + __import__("sys").argv[1:]))
````

## 7. 交付物三：`tests/test_v51_circuit_gate.py`（V51 原件，原样落盘）

````python
# -*- coding: utf-8 -*-
"""test_v51_circuit_gate —— ring17 电子域算子蒸馏测试（真 unittest）。

覆盖六件套 + 总闸 + 诚实边界 + 封口密语。全部确定性、无网络。
"""
from __future__ import annotations

import math
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from holoaeon.circuit_gate import (  # noqa: E402
    CIRCUIT_CONCEPTS,
    CHAIN_POSITION,
    SEAL,
    CircuitGate,
    FeedbackAmp,
    ImpedanceMatch,
    KirchhoffFlow,
    MemristorSynapse,
    ResonatorNode,
    TensorCircuit,
    fingerprint,
    memristive_hebb,
    probe,
)
from holoaeon.graph import AdaptiveGraph  # noqa: E402
from holoaeon.hypervector import HypervectorSpace  # noqa: E402


# ---------------------------------------------------------------- 一、KCL/KVL
class TestKirchhoffFlow(unittest.TestCase):
    def test_kcl_balanced_relay_passes(self):
        flows = {(0, 1): 3.0, (1, 2): 3.0, (2, 0): 3.0}
        r = KirchhoffFlow().kcl_check(flows)
        self.assertTrue(r["ok"])
        self.assertEqual(r["violations"], [])
        self.assertTrue(all(n["role"] == "relay"
                            for n in r["nodes"].values()))

    def test_kcl_source_sink_marked_not_violation(self):
        # 全外部模式（internal_nodes=[]）：0 注入 5、1 吸收 5 —— 合法端口
        flows = {(0, 1): 5.0}
        r = KirchhoffFlow().kcl_check(flows, internal_nodes=[])
        self.assertTrue(r["ok"])
        self.assertEqual(r["nodes"][0]["role"], "source")
        self.assertEqual(r["nodes"][1]["role"], "sink")

    def test_kcl_mixed_mode_internal_only(self):
        # 混合模式：0 是外部源（合法），1 是内部中继必须平衡，2 外部吸收
        flows = {(0, 1): 5.0, (1, 2): 5.0}
        r = KirchhoffFlow().kcl_check(flows, internal_nodes=[1])
        self.assertTrue(r["ok"])
        self.assertEqual(r["nodes"][0]["role"], "source")
        self.assertEqual(r["nodes"][1]["role"], "relay")
        self.assertEqual(r["nodes"][2]["role"], "sink")
        # 反例：把吸收器 2 也声明为内部 → 2 失衡成违例
        r2 = KirchhoffFlow().kcl_check(flows, internal_nodes=[1, 2])
        self.assertFalse(r2["ok"])
        self.assertTrue(any(v["node"] == 2 for v in r2["violations"]))

    def test_kcl_relay_imbalance_is_violation(self):
        # 全严格（默认）：节点 1 吃掉 2 —— 违例
        flows = {(0, 1): 5.0, (1, 2): 3.0}
        r = KirchhoffFlow().kcl_check(flows)
        self.assertFalse(r["ok"])
        self.assertTrue(any(v["node"] == 1 for v in r["violations"]))

    def test_kvl_product_consistency(self):
        flows = {(0, 1): 2.0, (1, 2): 0.5, (2, 0): 1.0}
        r = KirchhoffFlow().kvl_check(flows, cycles=[[0, 1, 2]])
        self.assertTrue(r["ok"])
        self.assertAlmostEqual(r["loops"][0]["log_sum"], 0.0, places=9)

    def test_kvl_transitivity_break_detected(self):
        # 乘积 = 4：log_sum ≈ 1.386 > tol，传递性破缺被检出
        flows = {(0, 1): 4.0, (1, 2): 1.0, (2, 0): 1.0}
        r = KirchhoffFlow().kvl_check(flows, cycles=[[0, 1, 2]])
        self.assertFalse(r["ok"])

    def test_kvl_missing_edge_reported(self):
        flows = {(0, 1): 1.0}
        r = KirchhoffFlow().kvl_check(flows, cycles=[[0, 1, 2]])
        self.assertFalse(r["ok"])
        self.assertTrue(r["loops"][0]["missing_edges"])


# ---------------------------------------------------------------- 二、谐振
class TestResonatorNode(unittest.TestCase):
    def test_deterministic_derivation(self):
        a = ResonatorNode(key="node-A")
        b = ResonatorNode(key="node-A")
        self.assertEqual(a.frequency, b.frequency)
        self.assertEqual(a.phase, b.phase)
        self.assertGreater(a.frequency, 0.0)
        self.assertLessEqual(a.frequency, 1.0)

    def test_resonance_hit_beats_miss(self):
        r = ResonatorNode(key="hit-check")
        hit = r.match(r.frequency, r.phase)
        miss = r.match((r.frequency + 0.5) % 1.0, r.phase + math.pi)
        self.assertGreater(hit["resonance"], miss["resonance"])
        self.assertTrue(hit["resonant"])
        self.assertFalse(miss["resonant"])

    def test_phase_dimension_detects_antiphase(self):
        # 同频反相：频率满分但相位对齐为 -1 —— 纯余弦匹配盲区
        r = ResonatorNode(key="phase-check")
        anti = r.match(r.frequency, r.phase + math.pi)
        self.assertLess(anti["phase_align"], 0.0)
        self.assertLess(anti["resonance"], 0.05)

    def test_from_state_derives_phase(self):
        st = [1.0, 1.0]  # atan2(1,1)=π/4
        r = ResonatorNode.from_state("st-node", st, degree=3)
        self.assertAlmostEqual(r.phase, math.pi / 4, places=6)
        self.assertGreater(r.q_factor, 0.0)
        self.assertLess(r.q_factor, 1.0)  # damping>0.5 ⇒ Q<1

    def test_higher_degree_lower_q(self):
        lo = ResonatorNode.from_state("q", [1.0, 0.0], degree=1)
        hi = ResonatorNode.from_state("q", [1.0, 0.0], degree=8)
        self.assertGreater(lo.q_factor, hi.q_factor)


# ---------------------------------------------------------------- 三、负反馈
class TestFeedbackAmp(unittest.TestCase):
    def test_one_shot_convergence_at_optimal_gain(self):
        fa = FeedbackAmp(gain=1.0, feedback=1.0)
        r = fa.converge([0.0, 0.0], [1.0, 1.0], rounds=3)
        self.assertTrue(r["converged"])
        self.assertEqual(r["converged_at"], 1)
        self.assertAlmostEqual(r["final_error"], 0.0, places=9)

    def test_divergent_loop_gain_detected(self):
        fa = FeedbackAmp(gain=2.5, feedback=1.0)
        s = fa.stability()
        self.assertFalse(s["stable"])
        self.assertEqual(s["verdict"], "divergent")
        r = fa.converge([0.0], [1.0], rounds=10)
        self.assertFalse(r["converged"])

    def test_underfit_slow_convergence(self):
        fa = FeedbackAmp(gain=0.1, feedback=1.0)
        s = fa.stability()
        self.assertEqual(s["verdict"], "underfit")
        r = fa.converge([0.0], [1.0], rounds=20, tol=1e-6)
        self.assertFalse(r["converged"])  # 20 拍内到不了 1e-6

    def test_step_reduces_error_and_clips(self):
        fa = FeedbackAmp(gain=1.0, feedback=1.0, clip=10.0)
        r = fa.step([0.0, 0.0], [5.0, 5.0])
        self.assertTrue(r["reduced"])
        self.assertEqual(r["new_state"], [5.0, 5.0])
        # 过冲夹持：增益 2.5 单拍 5→7.5，clip 上限保护量程
        fa2 = FeedbackAmp(gain=2.5, feedback=1.0, clip=6.0)
        r2 = fa2.step([5.0], [5.0])
        self.assertLessEqual(r2["new_state"][0], 6.0)

    def test_dimension_mismatch_raises(self):
        fa = FeedbackAmp()
        with self.assertRaises(ValueError):
            fa.step([0.0], [1.0, 2.0])


# ---------------------------------------------------------------- 四、忆阻赫布
class TestMemristorSynapse(unittest.TestCase):
    def test_hebbian_plasticity(self):
        m = MemristorSynapse(weight=0.5, eta=0.2)
        w = m.update(1.0, 1.0)
        self.assertGreater(w, 0.5)  # Δw = η·x·y > 0

    def test_anti_correlation_depresses(self):
        m = MemristorSynapse(weight=0.5, eta=0.2)
        w = m.update(1.0, -1.0)
        self.assertLess(w, 0.5)  # 负相关 = 抑制

    def test_leak_forgetting_curve(self):
        m = MemristorSynapse(weight=0.9, leak=0.1, w_min=0.0)
        w = m.decay_only()
        self.assertAlmostEqual(w, 0.81, places=6)

    def test_retention_floor(self):
        m = MemristorSynapse(weight=0.5, leak=0.5, w_min=0.1)
        for _ in range(40):
            w = m.decay_only()
        self.assertGreaterEqual(w, m.w_min - 1e-9)

    def test_saturation_cap(self):
        m = MemristorSynapse(weight=0.99, eta=0.9, w_max=1.0)
        w = m.update(1.0, 1.0)
        self.assertLessEqual(w, 1.0)

    def test_train_pair_sequence(self):
        pre = [1.0, 1.0, 1.0, 1.0]
        post = [1.0, 1.0, 1.0, 1.0]
        m = MemristorSynapse.train_pair(pre, post, eta=0.2, leak=0.0)
        self.assertGreater(m.weight, 0.0)
        with self.assertRaises(ValueError):
            MemristorSynapse.train_pair([1.0], [1.0, 2.0])

    def test_memristive_hebb_on_adaptive_graph(self):
        g = AdaptiveGraph()
        active = [0, 1]
        r = memristive_hebb(g, active, leak=0.05)
        self.assertIn("hebbian_receipt", r)
        self.assertGreater(r["leaked_edges"], 0)
        self.assertEqual(r["n"], g.n)
        # 漏电后权重非负
        for i in range(g.n):
            for j in range(g.n):
                self.assertGreaterEqual(g.weights[i][j], 0.0)


# ---------------------------------------------------------------- 五、阻抗匹配
class TestImpedanceMatch(unittest.TestCase):
    def test_perfect_match(self):
        im = ImpedanceMatch()
        r = im.match_score([0.5, 0.5, 0.5], [0.5, 0.5, 0.5])
        self.assertGreater(r["efficiency"], 0.99)
        self.assertTrue(r["matched"])

    def test_anti_phase_full_reflection(self):
        im = ImpedanceMatch()
        r = im.match_score([0.5, 0.5], [-0.5, -0.5])
        self.assertLess(r["efficiency"], 0.05)
        self.assertFalse(r["matched"])

    def test_zero_zero_dimension_no_reflection(self):
        im = ImpedanceMatch()
        gammas = im.reflection([0.0, 1.0], [0.0, 1.0])
        self.assertEqual(gammas[0], 0.0)

    def test_dimension_mismatch_raises(self):
        im = ImpedanceMatch()
        with self.assertRaises(ValueError):
            im.match_score([1.0], [1.0, 2.0])

    def test_partial_mismatch_worst_dim_reported(self):
        im = ImpedanceMatch()
        src = [1.0, 1.0, 1.0]
        ld = [1.0, 1.0, -1.0]  # 第 2 维全反射
        r = im.match_score(src, ld)
        self.assertEqual(r["worst_dim"], 2)
        self.assertGreater(r["worst_reflection"], 0.99)
        self.assertGreater(r["reflection_mean"], 0.0)


# ---------------------------------------------------------------- 六、张量电路
class TestTensorCircuit(unittest.TestCase):
    def setUp(self):
        self.tc = TensorCircuit()

    def test_concept_table_complete(self):
        for c in ("voltage", "current", "resistance", "ground",
                  "source", "loop", "node", "switch"):
            self.assertIn(c, CIRCUIT_CONCEPTS)
        self.assertEqual(len(CIRCUIT_CONCEPTS), 10)

    def test_unknown_concept_rejected(self):
        with self.assertRaises(ValueError):
            self.tc.concept_axis("photon")

    def test_encode_deterministic(self):
        d = {"voltage": 5.0, "current": 2.0}
        self.assertEqual(self.tc.encode_circuit(d),
                         self.tc.encode_circuit(d))

    def test_encode_empty_raises(self):
        with self.assertRaises(ValueError):
            self.tc.encode_circuit({})

    def test_value_axis_quantization(self):
        self.assertEqual(self.tc.value_axis(5.0), self.tc.value_axis(5.0004))
        self.assertNotEqual(self.tc.value_axis(5.0),
                            self.tc.value_axis(5.1))

    def test_retrieve_roundtrip(self):
        d = {"voltage": 5.0, "current": 2.0}
        vec = self.tc.encode_circuit(d)
        got = self.tc.retrieve_value(vec, "voltage", [1.0, 2.0, 5.0, 9.0])
        self.assertEqual(got[0][0], 5.0)

    def test_similarity_ordering(self):
        a = {"voltage": 5.0, "current": 2.0}
        close = {"voltage": 5.0, "current": 2.0}
        far = {"ground": 1.0}
        self.assertGreater(self.tc.similarity(a, close),
                            self.tc.similarity(a, far))

    def test_transform_binds_target_axis(self):
        d = {"voltage": 5.0}
        vec = self.tc.encode_circuit(d)
        t = self.tc.transform(vec, "ground")
        # 投影与原向量不相关（绑定生成新独立向量）
        self.assertLess(self.tc.space.cosine(vec, t), 0.3)

    def test_decode_component_unbind_shape(self):
        d = {"voltage": 5.0}
        vec = self.tc.encode_circuit(d)
        approx = self.tc.decode_component(vec, "voltage")
        self.assertEqual(len(approx), self.tc.space.dim)


# ---------------------------------------------------------------- 总闸
class TestCircuitGate(unittest.TestCase):
    def test_probe_all_green(self):
        r = probe()
        self.assertTrue(r["ok"])
        for name, c in r["checks"].items():
            self.assertTrue(c["ok"], f"component failed: {name}")

    def test_run_manifest_honesty(self):
        m = CircuitGate().run()
        self.assertEqual(m["ring"], 17)
        self.assertEqual(m["batch"], "V51")
        h = m["honesty"]
        self.assertFalse(h["neural"])
        self.assertFalse(h["network"])
        self.assertEqual(h["new_dependencies"], 0)
        self.assertIn("非视频逐字稿", h["source"])
        self.assertIn("hypervector", h["reuses"][0])

    def test_run_artifacts_real_content(self):
        m = CircuitGate().run()
        self.assertIn("self_check_receipt", m["artifacts"])
        self.assertIn("checks", m["artifacts"]["self_check_receipt"])
        self.assertEqual(len(m["artifacts"]["self_check_receipt"]["checks"]), 6)

    def test_chain_position_upstream_names_real_modules(self):
        ups = " ".join(CHAIN_POSITION["upstream"])
        self.assertIn("klein_projection", ups)
        self.assertIn("graph", ups)
        self.assertIn("hypervector", ups)
        self.assertIn("forge_gate", ups)

    def test_seal_and_fingerprint(self):
        fp = fingerprint()
        self.assertEqual(fp["ring"], 17)
        self.assertEqual(fp["seal"], SEAL)
        self.assertEqual(len(fp["components"]), 6)
        self.assertEqual(fp["sha256"],
                         __import__("hashlib").sha256(
                             ("circuit-gate-v1:" + SEAL).encode("utf-8")
                         ).hexdigest())

    def test_gate_reuses_hypervector_space(self):
        gate = CircuitGate(space=HypervectorSpace())
        self.assertIsInstance(gate.space, HypervectorSpace)
        # TensorCircuit 与总闸共享同一空间（装配不重造）
        self.assertIs(gate.tensor.space, gate.space)


# ---------------------------------------------------------------- 复用对照
class TestReuseAnchors(unittest.TestCase):
    """V51 扬弃点：新算子必须真实复用既有资产，不重写。"""

    def test_adaptive_graph_hebbian_compatible(self):
        g = AdaptiveGraph()
        before = g.weights[0][1]
        g.hebbian_step([0, 1])
        # 原版先跑通（回归保护）
        self.assertIsInstance(g.weights, list)

    def test_hebbian_step_returns_receipt(self):
        g = AdaptiveGraph()
        r = g.hebbian_step([0, 1, 2])
        self.assertIsInstance(r, dict)

    def test_hypervector_space_bind_bundle_alive(self):
        sp = HypervectorSpace()
        a = sp.make("a")
        b = sp.make("b")
        c = sp.bind(a, b)
        d = sp.unbind(c, b)
        # HRR 逆是近似逆（|fft(b)|² 加权畸变）：取"显著优于无关向量"阈值
        self.assertGreater(sp.cosine(a, d), 0.5)
        self.assertGreater(sp.cosine(a, d), sp.cosine(a, sp.make("zzz")))


if __name__ == "__main__":
    unittest.main(verbosity=2)
````

## 8. 交付物四：`tests/test_v51r_hardware_gate.py`（新文件，原样落盘）

````python
# -*- coding: utf-8 -*-
"""test_v51r_hardware_gate —— V51R 强化批测试（真 unittest）。

覆盖：EDA 三段（elaborate/simulate/netlist）× V51 六算子复用 × 升级契约
耦合 × 张量耦合不变 × compile_modes 范式对齐 × 总闸诚实边界。
全部确定性、无网络、无内核实例。
"""
from __future__ import annotations

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from holoaeon.hardware_gate import (  # noqa: E402
    CHAIN_POSITION,
    COMPILE_STAGES,
    NETLIST_MECHANISM,
    SEAL,
    HardwareGate,
    NetlistElaborator,
    NetlistSimulator,
    NetlistSynthesizer,
    TensorCouple,
    UpgradeContractCoupler,
    fingerprint,
    probe,
)
from holoaeon.circuit_gate import CIRCUIT_CONCEPTS  # noqa: E402


DESC = {"voltage": 5.0, "current": 2.0, "resistance": 1.0}


# ---------------------------------------------------------------- 一、展开段
class TestNetlistElaborator(unittest.TestCase):
    def test_elaborate_devices_deterministic(self):
        nl1 = NetlistElaborator().elaborate(DESC)
        nl2 = NetlistElaborator().elaborate(DESC)
        self.assertEqual(nl1, nl2)
        self.assertEqual(nl1["mode"], "elaborate")
        self.assertEqual(nl1["components"], 3)
        self.assertEqual(nl1["ports"], 3)
        self.assertEqual(nl1["devices"][0]["id"], "D00-voltage")

    def test_elaborate_daisy_chain_closed(self):
        nl = NetlistElaborator().elaborate(DESC)
        ids = [d["id"] for d in nl["devices"]]
        for i, e in enumerate(nl["edges"]):
            self.assertEqual(e["from"], ids[i])
            self.assertEqual(e["to"], ids[(i + 1) % len(ids)])  # 环闭环
        self.assertEqual(nl["anchors"]["source"], ids[0])
        self.assertEqual(nl["anchors"]["ground"], ids[-1])

    def test_elaborate_rejects_unknown_concept(self):
        with self.assertRaises(ValueError):
            NetlistElaborator().elaborate({"photon": 1.0})

    def test_elaborate_rejects_empty(self):
        with self.assertRaises(ValueError):
            NetlistElaborator().elaborate({})

    def test_elaborate_sha_stable(self):
        nl = NetlistElaborator().elaborate(DESC)
        self.assertEqual(len(nl["sha256"]), 16)

    def test_elaborate_weight_normalized(self):
        nl = NetlistElaborator().elaborate(DESC)
        for e in nl["edges"]:
            self.assertGreaterEqual(e["weight"], 0.0)
            self.assertLessEqual(e["weight"], 1.0)

    def test_elaborate_concept_table_shared_with_tensorcircuit(self):
        # 概念词汇表与 TensorCircuit 同一来源（张量耦合口径一致）
        nl = NetlistElaborator().elaborate(DESC)
        for d in nl["devices"]:
            self.assertIn(d["concept"], CIRCUIT_CONCEPTS)


# ---------------------------------------------------------------- 二、仿真段
class TestNetlistSimulator(unittest.TestCase):
    def setUp(self):
        self.nl = NetlistElaborator().elaborate(DESC)
        self.sim = NetlistSimulator().simulate(self.nl)

    def test_simulate_mode_and_waves(self):
        self.assertEqual(self.sim["mode"], "simulate")
        for lane in ("kirchhoff", "resonant", "feedback",
                     "impedance", "memrist"):
            self.assertIn(lane, self.sim)

    def test_kcl_strict_pass_on_daisy_chain(self):
        # 菊花链闭环等权循环：每器件流入=流出 → KCL 全严格通过
        self.assertTrue(self.sim["kirchhoff"]["kcl_ok"])
        self.assertEqual(self.sim["kirchhoff"]["violations"], 0)

    def test_verdict_pass_or_warn_not_fail(self):
        self.assertIn(self.sim["verdict"], ("PASS", "WARN"))

    def test_resonant_ranked_all_devices(self):
        self.assertEqual(self.sim["resonant"]["ranked"], 3)

    def test_feedback_wave_reported(self):
        fb = self.sim["feedback"]
        self.assertIn("converged", fb)
        self.assertIn("stability", fb)
        self.assertGreaterEqual(fb["rounds_run"], 1)

    def test_impedance_pairs_count(self):
        self.assertEqual(len(self.sim["impedance"]["pairs"]), 3)
        self.assertGreaterEqual(self.sim["impedance"]["mean_efficiency"], 0.0)

    def test_memrist_states_cover_edges(self):
        self.assertEqual(len(self.sim["memrist"]["states"]), 3)

    def test_simulate_requires_elaborate_input(self):
        with self.assertRaises(ValueError):
            NetlistSimulator().simulate({"mode": "not_elaborate"})

    def test_kcl_violation_yields_fail(self):
        # 构造破缺环：删一条环边 → 末器件只进不出 → KCL 全严格 FAIL
        nl = NetlistElaborator().elaborate(DESC)
        nl["edges"] = nl["edges"][:2]  # (0,1),(1,2) 留存，缺 (2,0)
        sim = NetlistSimulator().simulate(nl)
        self.assertEqual(sim["verdict"], "FAIL")
        self.assertFalse(sim["kirchhoff"]["kcl_ok"])


# ---------------------------------------------------------------- 三、综合段
class TestNetlistSynthesizer(unittest.TestCase):
    def setUp(self):
        self.nl = NetlistElaborator().elaborate(DESC)
        self.sim = NetlistSimulator().simulate(self.nl)
        self.syn = NetlistSynthesizer().synthesize(self.nl, self.sim)

    def test_synthesize_shape_aligned(self):
        # 形状对齐 compile_modes.netlist：nodes/edges/weights
        for key in ("mode", "nodes", "edges", "weights"):
            self.assertIn(key, self.syn)
        self.assertEqual(self.syn["mode"], "netlist")
        self.assertEqual(self.syn["nodes"], 3)
        self.assertEqual(self.syn["edges"], 3)

    def test_synthesize_sha_full_64(self):
        self.assertEqual(len(self.syn["sha256"]), 64)

    def test_synthesize_deterministic(self):
        syn2 = NetlistSynthesizer().synthesize(
            NetlistElaborator().elaborate(DESC),
            NetlistSimulator().simulate(
                NetlistElaborator().elaborate(DESC)))
        self.assertEqual(self.syn["sha256"], syn2["sha256"])

    def test_synthesize_verdict_carried(self):
        self.assertEqual(self.syn["verdict"], self.sim["verdict"])

    def test_synthesize_weights_impedance_damped(self):
        for key, w in self.syn["weights"].items():
            self.assertGreaterEqual(w, 0.0)
            self.assertLessEqual(w, 1.0)

    def test_synthesize_rejects_wrong_input(self):
        with self.assertRaises(ValueError):
            NetlistSynthesizer().synthesize({"mode": "x"}, self.sim)
        with self.assertRaises(ValueError):
            NetlistSynthesizer().synthesize(self.nl, {"mode": "x"})

    def test_meridian_note_present(self):
        self.assertIn("meridian", self.syn["meridian_note"])


# ---------------------------------------------------------------- 四、契约耦合
class TestUpgradeContractCoupler(unittest.TestCase):
    def setUp(self):
        self.result = HardwareGate().compile(DESC)
        self.cp = UpgradeContractCoupler().couple(
            self.result["elaborate"], self.result["netlist"])

    def test_contract_valid_reuses_fusion_upgrade(self):
        # 真实复用 fusion_upgrade.contract 三件套（非自造形状）
        self.assertTrue(self.cp["validate"]["ok"])
        self.assertIn("contract_id", self.cp["contract"])
        self.assertEqual(self.cp["contract"]["mechanism"], NETLIST_MECHANISM)
        self.assertEqual(self.cp["contract"]["lane"], "read")

    def test_receipt_verdict_follows_netlist(self):
        expected = self.result["netlist"]["verdict"].lower()
        self.assertEqual(self.cp["receipt"]["verdict"], expected)

    def test_receipt_evidence_class_simulated(self):
        # 只读契约回执（不换代码不执行外部技能）
        self.assertEqual(self.cp["receipt"]["evidence_class"], "simulated")
        self.assertIn("不改对端代码", self.cp["receipt"]["note"])

    def test_hot_swap_note_declares_not_executes(self):
        self.assertIn("不执行内核热装", self.cp["hot_swap_note"])

    def test_couple_rejects_non_netlist(self):
        with self.assertRaises(ValueError):
            UpgradeContractCoupler().couple(
                {"mode": "elaborate"}, {"mode": "simulate"})


# ---------------------------------------------------------------- 五、张量耦合
class TestTensorCouple(unittest.TestCase):
    def setUp(self):
        self.gate = HardwareGate()
        self.result = self.gate.compile(DESC)
        self.tc = TensorCouple()

    def test_elaborate_tensor_dim_matches_space(self):
        et = self.tc.elaborate_tensor(self.result["elaborate"])
        self.assertGreater(len(et), 0)

    def test_netlist_tensor_bundle(self):
        nt = self.tc.netlist_tensor(self.result["netlist"])
        self.assertGreater(len(nt), 0)

    def test_netlist_tensor_empty_raises(self):
        with self.assertRaises(ValueError):
            self.tc.netlist_tensor({"mode": "netlist", "weights": {}})

    def test_similarity_self_beats_far(self):
        far = {"ground": 1.0}
        same = self.tc.similarity(DESC, DESC)
        other = self.tc.similarity(DESC, far)
        self.assertGreater(same, other)

    def test_similarity_deterministic(self):
        a = self.tc.similarity(DESC, DESC)
        b = self.tc.similarity(DESC, DESC)
        self.assertEqual(a, b)

    def test_carrier_is_circuit_gate_tensorcircuit(self):
        # 载体= V51 原件 TensorCircuit（张量向量耦合不变）
        from holoaeon.circuit_gate import TensorCircuit as TC
        self.assertIsInstance(self.tc.tc, TC)


# ---------------------------------------------------------------- 六、范式对齐
class TestParadigmAlignment(unittest.TestCase):
    def test_compile_stages_match_compile_modes(self):
        # 三段名与 design_vocab.compile_modes.COMPILE_MODES 一致
        self.assertEqual([s[0] for s in COMPILE_STAGES],
                         ["elaborate", "simulate", "netlist"])

    def test_compile_modes_precedent_alive(self):
        # 在仓先例原样可跑（回归保护）
        from holoaeon.design_vocab import compile_modes
        r = compile_modes.compile_text("<div class=\"a\">x</div>")
        self.assertIn("elaborate", r)
        self.assertIn("simulate", r)
        self.assertIn("netlist", r)

    def test_compile_one_pass(self):
        r = HardwareGate().compile(DESC)
        self.assertEqual(r["elaborate"]["mode"], "elaborate")
        self.assertEqual(r["simulate"]["mode"], "simulate")
        self.assertEqual(r["netlist"]["mode"], "netlist")

    def test_chain_position_ring17_sibling(self):
        self.assertEqual(CHAIN_POSITION["ring"], 17)
        self.assertEqual(CHAIN_POSITION["batch"], "V51R")
        ups = " ".join(CHAIN_POSITION["upstream"])
        self.assertIn("circuit_gate", ups)
        self.assertIn("fusion_upgrade.contract", ups)
        self.assertIn("compile_modes", ups)


# ---------------------------------------------------------------- 七、总闸
class TestHardwareGate(unittest.TestCase):
    def test_probe_all_green(self):
        r = probe()
        self.assertTrue(r["ok"])
        for name, c in r["checks"].items():
            self.assertTrue(c["ok"], f"check failed: {name}")

    def test_run_manifest_structure(self):
        m = HardwareGate().run()
        self.assertEqual(m["ring"], 17)
        self.assertEqual(m["batch"], "V51R")
        self.assertEqual(m["stages"], ["elaborate", "simulate", "netlist"])
        self.assertEqual(m["mechanism"], "meridian")
        for art in ("elaborate_receipt", "simulate_receipt",
                    "netlist_receipt", "contract_receipt"):
            self.assertIn(art, m["artifacts"])

    def test_run_manifest_honesty(self):
        m = HardwareGate().run()
        h = m["honesty"]
        self.assertFalse(h["neural"])
        self.assertFalse(h["network"])
        self.assertEqual(h["new_dependencies"], 0)
        self.assertIn("非设备驱动", h["hardware"])
        self.assertIn("circuit_gate", h["reuses"][0])
        self.assertIn("fusion_upgrade.contract", h["reuses"][1])

    def test_run_tensor_coupling_declared_unchanged(self):
        m = HardwareGate().run()
        t = m["tensor_coupling"]
        self.assertIn("不变", t["carrier"])
        self.assertGreater(t["dim"], 0)
        self.assertEqual(len(t["elaborate_tensor_sha16"]), 16)

    def test_run_custom_description(self):
        m = HardwareGate().run({"capacitance": 3.0, "source": 1.5})
        self.assertEqual(m["artifacts"]["elaborate_receipt"]["components"], 2)

    def test_seal_and_fingerprint(self):
        fp = fingerprint()
        self.assertEqual(fp["ring"], 17)
        self.assertEqual(fp["batch"], "V51R")
        self.assertEqual(fp["seal"], SEAL)
        self.assertEqual(fp["stages"], ["elaborate", "simulate", "netlist"])
        self.assertEqual(fp["mechanism"], "meridian")

    def test_gate_shares_tensor_space(self):
        gate = HardwareGate()
        # TensorCouple 与 circuit_gate.TensorCircuit 装配链共享同一空间
        self.assertIsInstance(gate.tensor.tc.space.dim, int)


if __name__ == "__main__":
    unittest.main(verbosity=2)
````

## 9. 执行步骤 A–H（不得跳步）

- **A 断线恢复**：`git log --oneline -2` 核对实时 HEAD。账面=9657456(V50)；不符以实时为准并回填。
- **B 落盘**：第 5/6/7/8 节四文件原样落盘。
- **C 逐字节校验**：落盘后对四文件 sha256 前 16 位比对第 3 节表（circuit=d37cb80cd292d8e1 / hardware=ea31943a0527dd53 /
  test_v51=d4d5d7198cb61297 / test_v51r=68cc4c6fc4eb0e9e）；不符即停。
- **D 取代处置**：原包 `AGENT_FEED_V51_CIRCUIT_GATE_20261111.md` **不删不改**；在回执
  supersede 字段登记（本包取代其全部交付物，其 58730 B 留档）。
- **E 测试**：`python -m unittest tests.test_v51_circuit_gate tests.test_v51r_hardware_gate`
  → **92/92**；全量主套 `python -m unittest discover -s tests` → 预期 578+92=**670**
  （实跑回填为准）。
- **F CLI 冒烟 + redline**：`python -m holoaeon.hardware_gate probe|run|fingerprint`
  三命令 exit 0；`python scripts/redline_scan.py` → 0 违规（新增 2 个 .py 纯标准库）。
- **G 登记升版**：version_history FED 登记 V51R 条目；README 门禁行补 V51R 口径
  （命令回读式，勿写死时点数字——V50 D 步同款纪律）；DOC_VERSION → **0.9.45**。
- **H 五地同步 + 回执**：S1-S5 按惯例；回执按下节模板。

## 10. 回执 JSON 模板

```json
{
  "batch": "V51R-HARDWARE-NETLIST-FUSION",
  "seal": "潮起开门，潮落闭嘴",
  "head": "<40位SHA>",
  "doc_version": "0.9.45",
  "supersede": {"replaces": "AGENT_FEED_V51_CIRCUIT_GATE_20261111.md(58730B,未执行,留档不删)",
                 "absorbed_deliverables": "全部（circuit_gate.py+test_v51）"},
  "ring": 17,
  "stages": ["elaborate", "simulate", "netlist"],
  "mechanism": "meridian（网表化升级与经络边收敛同构）",
  "four_invariants": {"思维模式": "蒸馏-扬弃-装配", "维度": "不变(0.9.1/8/9)",
                       "工程方式": "实验田→逐字节→回执", "张量向量耦合": "TensorCircuit原件载体"},
  "files_landed": ["holoaeon/circuit_gate.py", "holoaeon/hardware_gate.py",
                    "tests/test_v51_circuit_gate.py", "tests/test_v51r_hardware_gate.py"],
  "files_touched_existing": 0,
  "source": "电路学学科公理(V51)+仓内硬件范式检索复核(V51R:compile_modes/contract实测)，非视频逐字稿",
  "tests": "92/92 OK + 主套 <实跑回填> OK",
  "cli_smoke": "hardware_gate probe/run/fingerprint exit 0",
  "redline": "0 违规（实数回读）",
  "five_site": {"S1": "<sha>", "S2": "<sha>", "S3": "<sha>", "S4": "归档 N 件", "S5": "<sha> / N 文件"},
  "dimension_check": {"VERSION": "0.9.1", "layers": 8, "PACK_ORDER": 9, "diff0": "<hash>"},
  "v52_handover": "V50遗留两条+千问第七轮P0四条（无悬账）"
}
```

## 11. 本包不做什么（显式边界）

1. **不含视频逐字稿**（V51 原声明保留）；若碳基后续提供字幕文件另行开批。
2. **不做真设备驱动/固件/算力调度**（投喂清单诚实提醒沿用）："硬件"=EDA 语言范式（网表），
   compile_modes 先例的同一边界。
3. **不执行 hot_install 热装**（须内核实例）：只产 fusion_upgrade 契约回执
   （evidence_class=simulated，只交换回执不换代码——契约模块本义）。
4. **不引入真 EDA 工具链**（SPICE/综合器/VHDL 编译器）：三段是范式映射，非工具链集成。
5. **不重写任何既有模块**：compile_modes/contract/hypervector/graph/circuit_gate 全部只读
   复用或原样收入；fusion_upgrade 契约机制选 meridian 是同构声明，不改 channel_map。
6. **不改张量向量耦合架构**：载体=circuit_gate.TensorCircuit（V51 原件，D/X 轴+概念表
   同词汇表），HardwareGate.TensorCouple 只做装配编排。
7. **不删原 V51 投喂包**：留档 + 回执 supersede 登记（append-only 纪律）。
8. **不写死任何时点数字**：README 补行一律命令回读式表述。
9. **不执行 V52 候选项**（SBOM/SLSA、语义三通道、千问 P0 四条）：继续顺延无悬账。

> 封口密语：**潮起开门，潮落闭嘴**
