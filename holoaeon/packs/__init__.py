# -*- coding: utf-8 -*-
"""HoloAeon 九大领域包注册表 + 横切扩展包（第十：认知主权；第十一：SD-Distill；第十二：全域生活；
第十三：全息纪元；第十四：代谢层；第十五：肾单位 P0 认知账本；第十六：补齐短板 UPLIFT；
第十七：四人全维度数字分身；第十八：全量技能矩阵六机制；第十九：冷热插拔赋能升级与内外融合协议；
第二十五：袖珍方剂速查 1331×1331 超级矩阵 V3.0 速查插件）。"""
from __future__ import annotations

from typing import Dict, List

from .base import DomainPack
from .business import BusinessPack
from .data import DataPack
from .gaoyi_pack import GaoyiPack
from .growth import GrowthPack
from .literature import LiteraturePack
from .optimization import OptimizationPack
from .quant import QuantPack
from .research import ResearchPack
from .sovereignty_pack import SovereigntyPack
from .metab_pack import MetabPack
from .nephron_pack import NephronPack
from .omnicore_pack import OmniCorePack
from .omnilife_pack import OmniLifePack
from .subdistill_pack import SubdistillPack
from .uplift_pack import UpliftPack
from .persona_quartet_pack import PersonaQuartetPack
from .skill_matrix_pack import SkillMatrixPack
from .fusion_upgrade_pack import FusionUpgradePack
from .tcm_rehab_pack import TCMRehabPack
from .topology_resonance_pack import TopologyResonancePack
from .quartet_director_pack import QuartetDirectorPack
from .vector_sea_pack import VectorSeaPack
from .dehallucination_pack import DeHallucinationPack
from .super_agent_pack import SuperAgentPack
from .concept_anatomy_pack import ConceptAnatomyPack
from .engineering_skills_pack import EngineeringSkillsPack
from .swarm_intel_pack import SwarmIntelPack
from .fangji_speedlook_pack import FangjiSpeedLookPack
from .fairytale_king_pack import FairytaleKingPack
from .writing import WritingPack

# 九大领域包（每次调用返回新实例，避免共享状态）
PACK_REGISTRY: Dict[str, type] = {
    WritingPack.key: WritingPack,
    LiteraturePack.key: LiteraturePack,
    ResearchPack.key: ResearchPack,
    DataPack.key: DataPack,
    GrowthPack.key: GrowthPack,
    BusinessPack.key: BusinessPack,
    QuantPack.key: QuantPack,
    OptimizationPack.key: OptimizationPack,
    GaoyiPack.key: GaoyiPack,
}

PACK_ORDER: List[str] = [
    "writing", "literature", "research", "data",
    "growth", "business", "quant", "optimization", "gaoyi",
]


def get_pack(key: str) -> DomainPack:
    if key not in PACK_REGISTRY:
        raise KeyError(f"未知领域包：{key}，可选：{PACK_ORDER}")
    return PACK_REGISTRY[key]()


def all_packs() -> List[DomainPack]:
    return [PACK_REGISTRY[k]() for k in PACK_ORDER]


# ------------------------------------------------------------------------------------
# 横切扩展包（第十包起）：**不进 PACK_ORDER**，故不改变 G15 的 n_agents==25 / n_skills==47
# 断言；由 G18 / G19 / G20 分别验证，也可显式 get_extra_pack(key) 取用。
# （第十七：四人全维度数字分身 persona_quartet，2026-10-31 增量旁挂。）
# （第十八：全量技能矩阵 skill_matrix，2026-11-02 增量旁挂，六机制跨线程可调。）
# （第十九：冷热插拔赋能升级 fusion_upgrade，2026-11-02 增量旁挂，内外融合协议可跑。）
# （第二十：中西医系统康复工程旗舰领域包 tcm_rehab，2026-11-03 增量旁挂，
#   领域化解耦：四技能纯标准库离线确定性，零剂量/不诊疗/碳基终裁。）
# （第二十一：拓扑共振 topology_resonance，2026-11-03 增量旁挂，
#   城邦术语×数学概念融合：1331共振·曼陀罗·莫比乌斯·克莱因·希尔伯特·卡尔曼·贝叶斯，
#   自组织相似性耗散结构，8技能/3角色/1工作流，纯标准库确定性离线。）
# （第二十二：自组织相似性全息去幻觉 dehallucination，2026-11-03 增量旁挂，
#   莱布尼茨充足理由律 × 张平语义基(Seb) × HoloAeon赫布场：6技能/3角色/1工作流，
#   8 阶段流水线，联网经回调注入缺失降级，纯标准库确定性离线。）
# （第二十三：概念解剖 concept_anatomy，2026-11-04 增量旁挂（V19），
#   Anatomy 创意蒸馏（wheresryan22/anatomy, MIT）：概念→确定性机制→结构化解剖图，
#   十步工序 + 深度审计（重叠/穿透/一致性）+ 26 Token，5技能/3角色/1工作流，
#   纯标准库确定性离线，同概念+同Token→同解剖图。）
# （第二十四：工程技能本地化 eng_skills，2026-11-04 增量旁挂（V22），
#   mattpocock/skills（MIT, 310K★）蒸馏本地化：LLM提示词→确定性Python函数，
#   8技能/4角色/2工作流，纯标准库确定性离线，同输入→同输出。）
# （第二十五：袖珍中医临床专科必备方剂速查手册 1331×1331 超级矩阵 V3.0 速查插件
#   fangji_speedlook，2026-11-29 增量旁挂，
#   上游实体 SG-MASTER-FANGJI-1331x1331-SUPER-MAS-V3.0 / RUNTIME-HOLOGRAPHIC-V3.0，
#   11³ 双轴 1331×1331，12技能/0角色/0工作流，三接入面 inproc·bus·bridge，
#   单文件双模导入（holoaeon 内深度耦合 / 拷走 standalone 直跑），
#   零剂量零处方、七道安全闸、neural=False、claim=0、碳基终裁。）
# （第二十六：童话之王创作联盟 fairytale_king，2026-12-01 增量旁挂，
#   双笔法（罗琳式×圣埃克苏佩里式）数字分身作家架构 + 世界 IP 类比张量向量待选库
#   （12 族×7=84，版权分层 public_domain/inspiration_only）+ 五人组策划流水线，
#   13 技能/0 角色/0 工作流，三接入面 inproc·bus·bridge，深度耦合 holoaeon、
#   只读加载 mirraeon（四层契约映射五人组），原创优先、正文归千问端、
#   neural=False、claim=0、碳基终裁；不进 PACK_ORDER，G15 25/47/9 不变。）
# ------------------------------------------------------------------------------------
EXTRA_PACK_REGISTRY: Dict[str, type] = {
    SovereigntyPack.key: SovereigntyPack,
    SubdistillPack.key: SubdistillPack,
    OmniLifePack.key: OmniLifePack,
    OmniCorePack.key: OmniCorePack,
    MetabPack.key: MetabPack,
    NephronPack.key: NephronPack,
    UpliftPack.key: UpliftPack,
    PersonaQuartetPack.key: PersonaQuartetPack,
    SkillMatrixPack.key: SkillMatrixPack,
    FusionUpgradePack.key: FusionUpgradePack,
    TCMRehabPack.key: TCMRehabPack,
    TopologyResonancePack.key: TopologyResonancePack,
    QuartetDirectorPack.key: QuartetDirectorPack,
    VectorSeaPack.key: VectorSeaPack,
    DeHallucinationPack.key: DeHallucinationPack,
    SuperAgentPack.key: SuperAgentPack,
    ConceptAnatomyPack.key: ConceptAnatomyPack,
    EngineeringSkillsPack.key: EngineeringSkillsPack,
    SwarmIntelPack.key: SwarmIntelPack,
    FangjiSpeedLookPack.key: FangjiSpeedLookPack,
    FairytaleKingPack.key: FairytaleKingPack,
}

EXTRA_PACK_ORDER: List[str] = ["sovereignty", "subdistill", "omnilife", "omnicore",
                                "metab", "nephron", "uplift", "persona_quartet",
                                "skill_matrix", "fusion_upgrade", "tcm_rehab",
                                "topology_resonance", "quartet_director",
                                "vector_sea", "dehallucination",
                                "super_agent", "concept_anatomy",
                                "eng_skills", "swarm_intel", "fangji_speedlook",
                                "fairytale_king"]


def get_extra_pack(key: str) -> DomainPack:
    if key not in EXTRA_PACK_REGISTRY:
        raise KeyError(f"未知扩展包：{key}，可选：{EXTRA_PACK_ORDER}")
    return EXTRA_PACK_REGISTRY[key]()


def all_extra_packs() -> List[DomainPack]:
    return [EXTRA_PACK_REGISTRY[k]() for k in EXTRA_PACK_ORDER]
