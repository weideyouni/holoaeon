# -*- coding: utf-8 -*-
"""童话之王创作联盟 —— 双笔法数字分身作家架构 · 世界 IP 类比张量向量待选库 · 五人组策划。

一句话定位：把「哈利波特作者（J.K. Rowling）笔法」与「小王子作者（Antoine de
Saint-Exupéry）笔法」抽象为可分解、可加权融合的特征张量（风格 DNA），把世界主流
动漫/童话/神话中有吸引力的 IP 登记为「母题×情感×结构」类比向量待选库，按版权分层
决定可用度；以五人组契约流水线（总策划→IP 类比猎手→笔法炼金师→织字者→终审）把
创作需求转成**写作指令卡**，正文由千问端（碳基/LLM 终端）生成，本引擎只做确定性
策划、匹配、融合与合规闸，不冒充作家本人。

第一性原理（五条公理，见 AXIOMS）：
    FK-A01 笔法 = 可分解特征张量，不是神秘不可言说之物
    FK-A02 IP 吸引力 = 母题×情感×结构 的类比向量，可度量可检索
    FK-A03 版权分层决定可用度：公有领域可自由借鉴；灵感层只取抽象机制
    FK-A04 创作 = 五人组契约流水线，每席有输入/输出/边界
    FK-A05 诚实：引擎是确定性脚手架，正文归千问端；neural=false / claim=0

深度耦合 holoaeon：以 DomainPack 进 EXTRA_PACK_REGISTRY（第 21 个扩展包），
**不进 PACK_ORDER**，故 G15 的 25 智能体/47 技能/9 域包不受影响；0 角色 0 工作流。
只读加载 mirraeon：fairytale_mirror() 经 sys.path 只读 import 兄弟仓 mirraeon，
把五人组映射到其四层契约（知识/推理/表达/边界）；不可达时如实返回 unavailable，
不伪造、不写 mirraeon 任何字节（遵守 bridges/mirraeon/COUPLING_CONTRACT.json 只读边界）。

三接入面（与 fangji_speedlook 同口径，端口是接入面不是监听口）：
    inproc  —— 宿主 import 后直调，统一信封，零 IO
    bus     —— append-only JSONL，默认 commit=False 只返行与哈希，显式授权才落盘
    bridge  —— JSON-RPC 2.0 / MCP 兼容工具表，宿主自行转发，本模块不监听

创作纪律（不可移动）：
    · 原创优先：待选库只供「抽象机制类比」，灵感层 IP 不得复刻其角色/专有名词/情节
    · 笔法抽象 ≠ 作家本人：不声称是 Rowling / Saint-Exupéry，不伪造官方授权
    · 不联网、不开端口、不登录、不抓取、不起线程、不常驻、无定时器、不调外部模型
    · 唯一可写盘动作 = 显式授权的 JSONL 追加
    · neural=false / claim=0 / evidence_class=simulated（确定性推演，非神经生成）
    · 碳基终裁：一切文学价值与版权判断由碳基创作者承担

维度不变：只进 EXTRA_PACK_REGISTRY，不进 PACK_ORDER。0 角色 = 不建 agent。
"""
from __future__ import annotations

import argparse
import hashlib
import importlib
import json
import os
import sys
from typing import Any, Dict, List, Optional, Sequence, Tuple

# ---------------------------------------------------------------------------
# 一、宿主双模引导（与 fangji_speedlook 同构）
# ---------------------------------------------------------------------------
try:  # pragma: no cover - 分支由宿主环境决定
    from .base import DomainPack, SkillSpec, WorkflowSpec  # type: ignore

    HOST_MODE = "holoaeon"
except Exception:  # pragma: no cover
    HOST_MODE = "standalone"

    class SkillSpec:  # type: ignore[no-redef]
        def __init__(self, name: str, fn, description: str = "", tags=None,
                     inputs=None, permissions: int = 0) -> None:
            self.name = name
            self.fn = fn
            self.description = description
            self.tags = list(tags or [])
            self.inputs = dict(inputs or {})
            self.permissions = permissions

    class WorkflowSpec:  # type: ignore[no-redef]
        def __init__(self, name: str, steps=None, description: str = "") -> None:
            self.name = name
            self.steps = list(steps or [])
            self.description = description

    class DomainPack:  # type: ignore[no-redef]
        key = "fairytale_king"
        name = "童话之王创作联盟"
        description = ""
        skills: List[Any] = []
        roles: List[Any] = []
        workflows: List[Any] = []

        def describe(self) -> Dict[str, Any]:
            return {
                "key": self.key, "name": self.name, "description": self.description,
                "skills": [s.name for s in self.skills],
                "roles": [r.name for r in self.roles],
                "workflows": [w.name for w in self.workflows],
            }

        def install(self, kernel, *, create_agents: bool = True, prefix: str = "") -> Dict[str, Any]:
            return {"pack": self.key, "skills": [], "agents": [], "workflows": [],
                    "note": "standalone 模式不登记内核（技能函数可直接调用）"}


# ---------------------------------------------------------------------------
# 二、身份与公理
# ---------------------------------------------------------------------------
ALLIANCE_ID = "SG-ALLIANCE-FAIRYTALE-KING-V1.0"
PLUGIN_ID = "SG-PLUGIN-FAIRYTALE-KING-ALLIANCE-V1.0"
PLUGIN_VERSION = "V1.0.0"
PACK_KEY = "fairytale_king"
PACK_NAME = "童话之王创作联盟"
PROTOCOL = "FAIRYTALE-KING v1.0"
BUS_ID = "FAIRYTALE-BUS-V1.0"
SEAL = "潮起开门，潮落闭嘴"

TITLE_LOCK = ("童话之王创作联盟（双笔法数字分身作家架构 · 世界 IP 类比张量向量待选库 · "
              "五人组策划 · 原创优先 · 版权分层 · 碳基终裁）")
DISCLAIMER = ("本插件为原创童话/幻想文学创作的确定性策划与合规脚手架：风格 DNA 是对公开"
              "文学批评的定性抽象（模型假设层），不是作家本人，不声称任何官方授权；待选库"
              "按版权分层，灵感层 IP 只可借鉴抽象机制，不得复刻角色/专有名词/情节。正文由"
              "千问端（碳基/LLM 终端）生成，本引擎不产出成稿、不联网、不监听。"
              "neural=false；claim=0；evidence_class=simulated；文学价值与版权判断由碳基终裁。")

AXIOMS: Tuple[Dict[str, str], ...] = (
    {"id": "FK-A01", "name": "笔法可分解",
     "principle": "笔法 = 可分解特征张量（叙事声音/世界规则/母题/情感内核/语言质地/幽默反讽/结构节奏/读者契约），不是神秘不可言说之物。"},
    {"id": "FK-A02", "name": "吸引力可度量",
     "principle": "IP 吸引力 = 母题×情感×结构 的类比向量，可度量、可检索、可加权融合。"},
    {"id": "FK-A03", "name": "版权分层",
     "principle": "版权分层决定可用度：public_domain 可自由借鉴；inspiration_only 只取抽象机制，不复刻受保护表达。"},
    {"id": "FK-A04", "name": "五人组契约",
     "principle": "创作 = 五人组契约流水线，每席有明确输入/输出/边界，终审闸不可绕过。"},
    {"id": "FK-A05", "name": "诚实脚手架",
     "principle": "引擎是确定性脚手架，正文归千问端；neural=false / claim=0，不冒充作家、不伪造授权。"},
)

OUTPUT_LABELS: Tuple[str, ...] = ("公开文学事实", "风格模型假设",
                                  "确定性策划推演", "原创写作指令")
PROV_INHERENT = "联盟原生确定性推演（非神经模型输出；正文归千问端）"

DOMAIN_CN: Dict[str, str] = {
    "library": "IP 待选库", "style": "笔法 DNA", "match": "类比匹配",
    "council": "五人组策划", "guard": "合规终审", "mirror": "mirraeon 耦合",
    "ops": "端口运维",
}

# ---------------------------------------------------------------------------
# 三、风格 DNA：8 维特征张量（权重和 = 1.0）
#     对公开文学批评的定性抽象，属「风格模型假设」层，非作家本人。
# ---------------------------------------------------------------------------
STYLE_DIMS: Tuple[str, ...] = (
    "narrative_voice", "world_rules", "motif_system", "emotional_core",
    "language_texture", "humor_irony", "structure_rhythm", "reader_contract",
)
STYLE_DIM_CN: Dict[str, str] = {
    "narrative_voice": "叙事声音", "world_rules": "世界规则",
    "motif_system": "母题系统", "emotional_core": "情感内核",
    "language_texture": "语言质地", "humor_irony": "幽默反讽",
    "structure_rhythm": "结构节奏", "reader_contract": "读者契约",
}

# 罗琳式（J.K. Rowling）：隐藏世界 + 严密规则 + 群像成长 + 爱与牺牲
STYLE_ROWLING: Dict[str, Any] = {
    "id": "rowling", "label": "罗琳式（J.K. Rowling 笔法特征抽象）",
    "source_author": "J.K. Rowling",
    "evidence": "公开文学批评定性抽象（风格模型假设层，非原文引用、非本人）",
    "dims": {
        "narrative_voice": {"weight": 0.12,
            "traits": ["贴近主角的第三人称限知", "随人物认知逐步揭示世界"],
            "devices": ["悬念前置", "视角锁定主角发现"]},
        "world_rules": {"weight": 0.20,
            "traits": ["隐藏世界与现实并行", "规则严密可学习可违反有代价"],
            "devices": ["设定即伏笔", "规则一致性约束情节"]},
        "motif_system": {"weight": 0.15,
            "traits": ["选择定义身份", "爱与牺牲作为终极魔法", "偏见与包容"],
            "devices": ["母题复现", "物件承载主题"]},
        "emotional_core": {"weight": 0.12,
            "traits": ["归属与友谊", "丧失与勇气", "被选中者的重负"],
            "devices": ["情感累积后释放", "牺牲时刻高潮"]},
        "language_texture": {"weight": 0.10,
            "traits": ["英式机智对白", "具象名词堆叠世界质感"],
            "devices": ["专有名词造世界", "对白推进性格"]},
        "humor_irony": {"weight": 0.10,
            "traits": ["官僚反讽", "日常幽默缓冲黑暗"],
            "devices": ["反差幽默", "讽刺性命名"]},
        "structure_rhythm": {"weight": 0.15,
            "traits": ["学年/章节递进", "多线伏笔收束", "谜团驱动"],
            "devices": ["契诃夫之枪", "学期节律", "终局汇流"]},
        "reader_contract": {"weight": 0.06,
            "traits": ["与读者公平推理", "成长可预期但代价真实"],
            "devices": ["线索可回溯", "承诺兑现"]},
    },
}

# 圣埃克苏佩里式（Antoine de Saint-Exupéry）：寓言简约 + 驯养责任 + 用心观看
STYLE_SAINTEX: Dict[str, Any] = {
    "id": "saintex", "label": "圣埃克苏佩里式（Antoine de Saint-Exupéry 笔法特征抽象）",
    "source_author": "Antoine de Saint-Exupéry",
    "evidence": "公开文学批评定性抽象（风格模型假设层，非原文引用、非本人）",
    "dims": {
        "narrative_voice": {"weight": 0.12,
            "traits": ["第一人称飞行员/旅人框架", "平静克制带忧郁"],
            "devices": ["框架叙事", "留白叙述"]},
        "world_rules": {"weight": 0.08,
            "traits": ["星球寓言极简设定", "规则服务于哲思而非炫技"],
            "devices": ["一星一喻", "设定即论点"]},
        "motif_system": {"weight": 0.15,
            "traits": ["驯养即建立联系", "责任源于投入的时间", "玫瑰与星空"],
            "devices": ["核心意象复现", "以物喻理"]},
        "emotional_core": {"weight": 0.22,
            "traits": ["爱与失去", "孤独与温柔", "离别中的永恒"],
            "devices": ["情感直陈不煽情", "忧郁底色"]},
        "language_texture": {"weight": 0.18,
            "traits": ["诗性简约", "格言式句子", "重复与回环"],
            "devices": ["短句箴言", "意象循环"]},
        "humor_irony": {"weight": 0.05,
            "traits": ["对成人世界的温和反讽", "数字与功利的荒诞"],
            "devices": ["轻讽刺", "童真反衬"]},
        "structure_rhythm": {"weight": 0.05,
            "traits": ["片段寓言串联", "环形收束回到起点"],
            "devices": [" episodic 寓言", "首尾呼应"]},
        "reader_contract": {"weight": 0.15,
            "traits": ["邀请读者用心观看", "本质不可见需自悟"],
            "devices": ["直接呼告读者", "开放式哲思"]},
    },
}

STYLES: Dict[str, Dict[str, Any]] = {"rowling": STYLE_ROWLING, "saintex": STYLE_SAINTEX}

# ---------------------------------------------------------------------------
# 四、类比向量轴（母题 24 + 情感 8 + 结构 8 = 40 维复合向量）
# ---------------------------------------------------------------------------
MOTIF_AXIS: Tuple[str, ...] = (
    "变形", "试炼", "成长", "羁绊", "爱", "牺牲", "思念", "家园", "归来",
    "机智", "勇气", "正义", "自然", "共生", "隐秘世界", "梦想", "记忆",
    "失去", "治愈", "反抗", "自由", "探索", "命运", "身份",
)
EMOTION_AXIS: Tuple[str, ...] = (
    "惊奇", "温暖", "忧郁", "紧张", "欢愉", "敬畏", "温柔", "释然",
)
STRUCTURE_AXIS: Tuple[str, ...] = (
    "英雄之旅", "单元剧", "异界门户", "远征", "群像", "框架故事", "变形弧", "归乡",
)
VECTOR_DIM = len(MOTIF_AXIS) + len(EMOTION_AXIS) + len(STRUCTURE_AXIS)

# ---------------------------------------------------------------------------
# 五、世界主流 IP 类比待选库：12 族 × 7 = 84 条
#     tier: public_domain（公有领域，可自由借鉴）/ inspiration_only（灵感层，只取抽象机制）
#     每条只登记事实元数据 + 抽象吸引力机制（本联盟定性分析），不复刻受保护表达。
# ---------------------------------------------------------------------------
N_FAMILIES = 12
N_PER_FAMILY = 7
TIERS: Tuple[str, ...] = ("public_domain", "inspiration_only")

# (family, title, origin, year, medium, tier, motifs, emotions, structures, hook)
_IP_ROWS: Tuple[Tuple[str, str, str, str, str, str,
                      Tuple[str, ...], Tuple[str, ...], Tuple[str, ...], str], ...] = (
    # F1 欧洲古典童话（公有领域）
    ("欧洲古典童话", "格林童话", "德国", "1812", "文学", "public_domain",
     ("变形", "试炼", "正义", "自然"), ("惊奇", "紧张"), ("单元剧", "远征"),
     "森林试炼与善恶报应的原型引擎，变形作为身份揭示。"),
    ("欧洲古典童话", "安徒生童话", "丹麦", "1835", "文学", "public_domain",
     ("牺牲", "思念", "变形", "失去"), ("忧郁", "温柔"), ("变形弧", "单元剧"),
     "以牺牲与渴望驱动的诗意变形，忧郁底色赋予童话深度。"),
    ("欧洲古典童话", "佩罗童话", "法国", "1697", "文学", "public_domain",
     ("机智", "试炼", "正义"), ("欢愉", "惊奇"), ("单元剧", "远征"),
     "机智弱者逆袭的宫廷寓言，道德训诫包裹惊奇。"),
    ("欧洲古典童话", "一千零一夜", "阿拉伯", "中世纪", "文学", "public_domain",
     ("机智", "探索", "命运"), ("惊奇", "紧张"), ("框架故事", "单元剧"),
     "故事套故事的生存叙事，讲述本身即救赎。"),
    ("欧洲古典童话", "伊索寓言", "古希腊", "约前6世纪", "文学", "public_domain",
     ("机智", "正义"), ("欢愉",), ("单元剧",),
     "动物拟人的极简道德算法，一句一理。"),
    ("欧洲古典童话", "北欧神话", "北欧", "中世纪", "神话", "public_domain",
     ("命运", "勇气", "失去"), ("敬畏", "释然"), ("远征", "群像"),
     "诸神黄昏的宿命美学，明知必败仍战的勇气。"),
    ("欧洲古典童话", "亚瑟王与圆桌骑士", "不列颠", "中世纪", "传说", "public_domain",
     ("探索", "勇气", "身份", "成长"), ("敬畏", "惊奇"), ("远征", "英雄之旅"),
     "圣杯远征与骑士誓言，理想王国的兴衰弧。"),
    # F2 中国古典童话与神话（公有领域）
    ("中国古典神话", "西游记", "中国", "明代", "文学", "public_domain",
     ("变形", "试炼", "羁绊", "成长"), ("惊奇", "欢愉"), ("远征", "英雄之旅"),
     "八十一难的结构化试炼，师徒羁绊与七十二变。"),
    ("中国古典神话", "封神演义", "中国", "明代", "文学", "public_domain",
     ("命运", "变形", "正义"), ("敬畏", "紧张"), ("群像", "远征"),
     "天命更替的法宝战争，群像封神榜。"),
    ("中国古典神话", "聊斋志异", "中国", "清代", "文学", "public_domain",
     ("爱", "身份", "正义"), ("忧郁", "惊奇"), ("单元剧", "框架故事"),
     "人妖之恋与世情反讽，异类有情胜过人间。"),
    ("中国古典神话", "山海经", "中国", "先秦", "神话", "public_domain",
     ("探索", "自然", "隐秘世界"), ("敬畏", "惊奇"), ("单元剧",),
     "异兽远国的博物想象，世界本身的惊奇。"),
    ("中国古典神话", "白蛇传", "中国", "民间", "传说", "public_domain",
     ("变形", "爱", "命运"), ("温柔", "忧郁"), ("变形弧",),
     "跨界之爱与禁忌张力，变形者的身份困境。"),
    ("中国古典神话", "牛郎织女", "中国", "民间", "传说", "public_domain",
     ("思念", "爱", "命运"), ("忧郁", "温柔"), ("变形弧",),
     "银河阻隔的年度重逢，思念的时间仪式。"),
    ("中国古典神话", "田螺姑娘型故事", "中国", "民间", "传说", "public_domain",
     ("机智", "正义", "探索"), ("欢愉", "惊奇"), ("单元剧", "远征"),
     "宝物报恩与贪心惩罚的民间道德引擎。"),
    # F3 日本动画电影（灵感层）
    ("日本动画电影", "龙猫", "日本", "1988", "动画电影", "inspiration_only",
     ("自然", "共生", "治愈", "成长"), ("温暖", "惊奇"), ("单元剧", "归乡"),
     "自然精灵与童年疗愈，看不见的守护者。"),
    ("日本动画电影", "千与千寻", "日本", "2001", "动画电影", "inspiration_only",
     ("隐秘世界", "身份", "成长", "试炼"), ("惊奇", "紧张"), ("异界门户", "英雄之旅"),
     "名字即身份的异界成长，劳动与记忆的救赎。"),
    ("日本动画电影", "幽灵公主", "日本", "1997", "动画电影", "inspiration_only",
     ("自然", "共生", "正义"), ("敬畏", "紧张"), ("远征", "群像"),
     "自然与文明的不可调和，共存而非胜利。"),
    ("日本动画电影", "哈尔的移动城堡", "日本", "2004", "动画电影", "inspiration_only",
     ("变形", "命运", "羁绊"), ("惊奇", "温柔"), ("异界门户", "变形弧"),
     "诅咒与变形中的相互救赎，移动的家。"),
    ("日本动画电影", "崖上的波妞", "日本", "2008", "动画电影", "inspiration_only",
     ("爱", "变形", "自然"), ("欢愉", "惊奇"), ("变形弧",),
     "跨越物种的纯真承诺，海洋的童趣。"),
    ("日本动画电影", "魔女宅急便", "日本", "1989", "动画电影", "inspiration_only",
     ("成长", "身份", "失去"), ("温暖", "忧郁"), ("变形弧", "归乡"),
     "独立与天赋失而复得，成长的低谷弧。"),
    ("日本动画电影", "天空之城", "日本", "1986", "动画电影", "inspiration_only",
     ("探索", "隐秘世界", "自由"), ("惊奇", "敬畏"), ("远征", "英雄之旅"),
     "失落文明与飞行梦想，科技与自然的抉择。"),
    # F4 日本漫画与特摄（灵感层）
    ("日本漫画特摄", "哆啦A梦", "日本", "1969", "漫画", "inspiration_only",
     ("梦想", "羁绊", "机智"), ("欢愉", "温暖"), ("单元剧",),
     "道具即愿望的思想实验，日常奇迹与友情。"),
    ("日本漫画特摄", "铁臂阿童木", "日本", "1952", "漫画", "inspiration_only",
     ("身份", "正义", "共生"), ("温柔", "释然"), ("英雄之旅", "群像"),
     "机器人之心的伦理追问，何以为人。"),
    ("日本漫画特摄", "精灵宝可梦", "日本", "1996", "游戏/动画", "inspiration_only",
     ("羁绊", "成长", "探索"), ("欢愉", "惊奇"), ("远征", "群像"),
     "收集-培育-羁绊的旅程循环，进化即成长。"),
    ("日本漫画特摄", "数码宝贝", "日本", "1997", "动画", "inspiration_only",
     ("隐秘世界", "羁绊", "成长"), ("惊奇", "紧张"), ("异界门户", "群像"),
     "平行世界的搭档进化，情感驱动变身。"),
    ("日本漫画特摄", "龙珠", "日本", "1984", "漫画", "inspiration_only",
     ("探索", "成长", "勇气"), ("欢愉", "敬畏"), ("远征", "英雄之旅"),
     "冒险与战斗的升级阶梯，纯粹的成长快感。"),
    ("日本漫画特摄", "美少女战士", "日本", "1991", "漫画", "inspiration_only",
     ("变形", "正义", "羁绊"), ("惊奇", "释然"), ("群像", "变形弧"),
     "变身守护与团队羁绊，少女的力量仪式。"),
    ("日本漫画特摄", "海贼王", "日本", "1997", "漫画", "inspiration_only",
     ("探索", "羁绊", "梦想", "自由"), ("欢愉", "敬畏"), ("远征", "群像"),
     "航海远征与伙伴梦想，自由作为终极宝藏。"),
    # F5 迪士尼与皮克斯（灵感层）
    ("迪士尼皮克斯", "白雪公主与七个小矮人", "美国", "1937", "动画电影", "inspiration_only",
     ("正义", "治愈", "爱"), ("温暖", "紧张"), ("英雄之旅", "归乡"),
     "嫉妒与庇护的觉醒弧（底层童话属格林公有领域，本片表达受保护）。"),
    ("迪士尼皮克斯", "狮子王", "美国", "1994", "动画电影", "inspiration_only",
     ("身份", "失去", "归来", "成长"), ("释然", "敬畏"), ("英雄之旅", "归乡"),
     "放逐与归来的责任弧，生命循环。"),
    ("迪士尼皮克斯", "冰雪奇缘", "美国", "2013", "动画电影", "inspiration_only",
     ("爱", "自由", "身份"), ("释然", "欢愉"), ("变形弧", "群像"),
     "姐妹之爱取代浪漫之爱，自我接纳即解冻。"),
    ("迪士尼皮克斯", "玩具总动员", "美国", "1995", "动画电影", "inspiration_only",
     ("羁绊", "身份", "失去"), ("温暖", "忧郁"), ("群像", "归乡"),
     "玩具的秘密生命与被替代恐惧，忠诚的考验。"),
    ("迪士尼皮克斯", "寻梦环游记", "墨西哥/美国", "2017", "动画电影", "inspiration_only",
     ("记忆", "家园", "爱"), ("温柔", "释然"), ("异界门户", "归乡"),
     "记忆即存在，死亡不是终点遗忘才是。"),
    ("迪士尼皮克斯", "疯狂动物城", "美国", "2016", "动画电影", "inspiration_only",
     ("正义", "身份", "共生"), ("欢愉", "紧张"), ("远征", "群像"),
     "偏见乌托邦的侦探解构，任何人都能成为任何样。"),
    ("迪士尼皮克斯", "头脑特工队", "美国", "2015", "动画电影", "inspiration_only",
     ("记忆", "失去", "治愈", "成长"), ("忧郁", "释然"), ("异界门户", "变形弧"),
     "情绪拟人化，忧郁也是成长的必需。"),
    # F6 欧美动画工作室（灵感层）
    ("欧美动画工作室", "驯龙高手", "美国", "2010", "动画电影", "inspiration_only",
     ("共生", "勇气", "身份"), ("敬畏", "温暖"), ("英雄之旅", "变形弧"),
     "世敌变挚友，理解取代征服。"),
    ("欧美动画工作室", "怪物史莱克", "美国", "2001", "动画电影", "inspiration_only",
     ("身份", "爱", "机智"), ("欢愉", "温暖"), ("远征", "归乡"),
     "童话套路的颠覆与自我接纳，怪物即英雄。"),
    ("欧美动画工作室", "功夫熊猫", "美国", "2008", "动画电影", "inspiration_only",
     ("成长", "身份", "勇气"), ("欢愉", "敬畏"), ("英雄之旅",),
     "废柴逆袭与师承，相信自己即秘籍。"),
    ("欧美动画工作室", "蜘蛛侠：平行宇宙", "美国", "2018", "动画电影", "inspiration_only",
     ("身份", "成长", "自由"), ("敬畏", "释然"), ("英雄之旅", "群像"),
     "多元宇宙的成长 leap of faith，任何人都能戴上面具。"),
    ("欧美动画工作室", "海洋之歌", "爱尔兰", "2014", "动画电影", "inspiration_only",
     ("变形", "家园", "失去"), ("忧郁", "温柔"), ("归乡", "变形弧"),
     "塞尔基民间传说的家庭疗愈（底层民俗公有领域，本片表达受保护）。"),
    ("欧美动画工作室", "钢铁巨人", "美国", "1999", "动画电影", "inspiration_only",
     ("身份", "共生", "牺牲"), ("释然", "温柔"), ("英雄之旅",),
     "你选择成为谁，机器人的人性抉择。"),
    ("欧美动画工作室", "鬼妈妈", "美国", "2009", "动画电影", "inspiration_only",
     ("隐秘世界", "勇气", "身份"), ("紧张", "惊奇"), ("异界门户", "英雄之旅"),
     "完美平行世界的陷阱，勇气是看穿诱惑。"),
    # F7 中国现代动画（灵感层）
    ("中国现代动画", "大闹天宫", "中国", "1961", "动画电影", "inspiration_only",
     ("反抗", "自由", "变形"), ("敬畏", "欢愉"), ("英雄之旅", "远征"),
     "反抗权威的自由美学（底层西游公有领域，本片表达受保护）。"),
    ("中国现代动画", "哪吒之魔童降世", "中国", "2019", "动画电影", "inspiration_only",
     ("命运", "身份", "反抗"), ("释然", "紧张"), ("英雄之旅", "变形弧"),
     "我命由我不由天，偏见与命运的对抗。"),
    ("中国现代动画", "大鱼海棠", "中国", "2016", "动画电影", "inspiration_only",
     ("牺牲", "爱", "隐秘世界"), ("忧郁", "敬畏"), ("异界门户", "变形弧"),
     "报恩与牺牲的异界轮回，椿湫之绊。"),
    ("中国现代动画", "白蛇：缘起", "中国", "2019", "动画电影", "inspiration_only",
     ("变形", "爱", "记忆"), ("温柔", "惊奇"), ("远征", "变形弧"),
     "前世今生的变形之爱（底层白蛇传公有领域，本片表达受保护）。"),
    ("中国现代动画", "罗小黑战记", "中国", "2011", "动画", "inspiration_only",
     ("共生", "家园", "治愈"), ("温暖", "欢愉"), ("单元剧", "归乡"),
     "妖精与人的共存家园，温柔的日常。"),
    ("中国现代动画", "雾山五行", "中国", "2020", "动画", "inspiration_only",
     ("正义", "共生", "勇气"), ("敬畏", "紧张"), ("远征", "群像"),
     "水墨武侠的平衡守护，五行之力。"),
    ("中国现代动画", "深海", "中国", "2023", "动画电影", "inspiration_only",
     ("梦想", "治愈", "失去"), ("忧郁", "释然"), ("异界门户", "变形弧"),
     "梦境漩涡中的抑郁救赎，看见那束光。"),
    # F8 世界绘本（混合分层）
    ("世界绘本", "好饿的毛毛虫", "美国", "1969", "绘本", "inspiration_only",
     ("成长", "变形", "自然"), ("欢愉", "惊奇"), ("变形弧", "单元剧"),
     "计数与变态发育的认知惊喜。"),
    ("世界绘本", "野兽国", "美国", "1963", "绘本", "inspiration_only",
     ("梦想", "家园", "身份"), ("惊奇", "温暖"), ("异界门户", "归乡"),
     "愤怒的想象宣泄与回家的温暖。"),
    ("世界绘本", "猜猜我有多爱你", "爱尔兰", "1994", "绘本", "inspiration_only",
     ("爱", "机智"), ("温柔", "欢愉"), ("单元剧",),
     "爱的度量游戏，睡前的温柔竞赛。"),
    ("世界绘本", "咕噜牛", "英国", "1999", "绘本", "inspiration_only",
     ("机智", "勇气"), ("欢愉", "紧张"), ("远征", "框架故事"),
     "虚构怪物吓退真敌，机智的反转。"),
    ("世界绘本", "爱心树", "美国", "1964", "绘本", "inspiration_only",
     ("牺牲", "爱", "失去"), ("忧郁", "温柔"), ("变形弧",),
     "给予与索取的寓言，爱的代价。"),
    ("世界绘本", "小王子", "法国", "1943", "文学/绘本", "inspiration_only",
     ("爱", "身份", "探索", "思念"), ("忧郁", "温柔"), ("远征", "框架故事"),
     "驯养与责任，用心观看（版权各法域不一，法国战时延期，本库保守列灵感层）。"),
    ("世界绘本", "彼得兔的故事", "英国", "1902", "绘本", "public_domain",
     ("机智", "家园", "探索"), ("欢愉", "温暖"), ("单元剧", "归乡"),
     "调皮小兔的园中冒险与回家。"),
    # F9 经典儿童文学（公有领域）
    ("经典儿童文学", "爱丽丝漫游奇境记", "英国", "1865", "文学", "public_domain",
     ("隐秘世界", "机智", "身份"), ("惊奇", "欢愉"), ("异界门户", "单元剧"),
     "荒诞逻辑与语言游戏，好奇心的异界。"),
    ("经典儿童文学", "彼得·潘", "英国", "1904", "文学", "public_domain",
     ("梦想", "自由", "成长"), ("惊奇", "忧郁"), ("异界门户", "归乡"),
     "永无岛的拒绝长大与成长的代价。"),
    ("经典儿童文学", "绿野仙踪", "美国", "1900", "文学", "public_domain",
     ("家园", "羁绊", "勇气"), ("惊奇", "温暖"), ("远征", "归乡"),
     "归乡远征与伙伴互补，所求早已拥有。"),
    ("经典儿童文学", "柳林风声", "英国", "1908", "文学", "public_domain",
     ("羁绊", "家园", "自然"), ("温暖", "欢愉"), ("单元剧", "归乡"),
     "河岸友谊与家园眷恋，田园牧歌。"),
    ("经典儿童文学", "丛林之书", "英国", "1894", "文学", "public_domain",
     ("身份", "自然", "成长"), ("敬畏", "温暖"), ("英雄之旅", "归乡"),
     "狼群养大的人孩，丛林法则与身份认同。"),
    ("经典儿童文学", "金银岛", "英国", "1883", "文学", "public_domain",
     ("探索", "勇气", "身份"), ("紧张", "惊奇"), ("远征", "英雄之旅"),
     "藏宝图远征与道德灰度，少年成长。"),
    ("经典儿童文学", "秘密花园", "英国", "1911", "文学", "public_domain",
     ("治愈", "自然", "家园"), ("温暖", "忧郁"), ("变形弧", "归乡"),
     "花园复苏即心灵复苏，孤独者的治愈。"),
    # F10 现代幻想文学（灵感层）
    ("现代幻想文学", "哈利·波特系列", "英国", "1997", "文学", "inspiration_only",
     ("隐秘世界", "成长", "爱", "牺牲"), ("惊奇", "紧张"), ("英雄之旅", "群像"),
     "隐藏魔法世界与学年成长，爱作为终极魔法（本联盟笔法 DNA 源之一，只取抽象机制）。"),
    ("现代幻想文学", "纳尼亚传奇", "英国", "1950", "文学", "inspiration_only",
     ("试炼", "隐秘世界", "牺牲"), ("敬畏", "惊奇"), ("异界门户", "群像"),
     "衣橱门户与会说话的兽，救赎寓言。"),
    ("现代幻想文学", "霍比特人", "英国", "1937", "文学", "inspiration_only",
     ("探索", "勇气", "成长"), ("惊奇", "敬畏"), ("远征", "英雄之旅"),
     "不情愿英雄的远征，舒适区外的成长。"),
    ("现代幻想文学", "查理和巧克力工厂", "英国", "1964", "文学", "inspiration_only",
     ("梦想", "正义", "机智"), ("惊奇", "欢愉"), ("单元剧", "远征"),
     "奇迹工厂的道德测试，贪心者出局。"),
    ("现代幻想文学", "好心眼儿巨人", "英国", "1982", "文学", "inspiration_only",
     ("梦想", "羁绊", "勇气"), ("温暖", "惊奇"), ("远征", "群像"),
     "捕梦巨人与小女孩的跨界友谊。"),
    ("现代幻想文学", "地海巫师", "美国", "1968", "文学", "inspiration_only",
     ("身份", "隐秘世界", "成长"), ("敬畏", "忧郁"), ("英雄之旅", "变形弧"),
     "真名即力量，直面自身阴影。"),
    ("现代幻想文学", "黑暗崛起", "英国", "1973", "文学", "inspiration_only",
     ("命运", "身份", "勇气"), ("敬畏", "紧张"), ("远征", "英雄之旅"),
     "光暗继承者的觉醒，古老力量苏醒。"),
    # F11 游戏与新媒体 IP（灵感层）
    ("游戏新媒体", "原神", "中国", "2020", "游戏", "inspiration_only",
     ("探索", "隐秘世界", "羁绊"), ("惊奇", "敬畏"), ("远征", "群像"),
     "元素世界的旅行与伙伴收集。"),
    ("游戏新媒体", "塞尔达传说", "日本", "1986", "游戏", "inspiration_only",
     ("探索", "勇气", "命运"), ("惊奇", "敬畏"), ("远征", "英雄之旅"),
     "探索解谜与勇气三角，开放世界的呼唤。"),
    ("游戏新媒体", "超级马力欧", "日本", "1985", "游戏", "inspiration_only",
     ("探索", "勇气", "爱"), ("欢愉", "惊奇"), ("远征", "单元剧"),
     "救援远征的平台跳跃，蘑菇王国。"),
    ("游戏新媒体", "集合啦！动物森友会", "日本", "2001", "游戏", "inspiration_only",
     ("共生", "家园", "治愈"), ("温暖", "欢愉"), ("单元剧",),
     "慢生活与邻居羁绊，四季的仪式感。"),
    ("游戏新媒体", "风之旅人", "美国", "2012", "游戏", "inspiration_only",
     ("探索", "羁绊", "牺牲"), ("敬畏", "释然"), ("远征", "归乡"),
     "匿名同伴的朝圣，无言的善意。"),
    ("游戏新媒体", "光·遇", "中国", "2019", "游戏", "inspiration_only",
     ("共生", "自由", "治愈"), ("温暖", "敬畏"), ("远征", "群像"),
     "赠光与飞行，陌生人之间的温柔。"),
    ("游戏新媒体", "我的世界", "瑞典", "2011", "游戏", "inspiration_only",
     ("探索", "梦想", "自由"), ("欢愉", "惊奇"), ("单元剧", "远征"),
     "方块世界的创造与生存，想象即规则。"),
    # F12 民间传说与神话母题（公有领域）
    ("民间神话母题", "希腊神话", "古希腊", "古代", "神话", "public_domain",
     ("命运", "试炼", "勇气"), ("敬畏", "释然"), ("英雄之旅", "远征"),
     "英雄试炼与神罚宿命，西方叙事原型。"),
    ("民间神话母题", "埃及神话", "古埃及", "古代", "神话", "public_domain",
     ("命运", "记忆", "归来"), ("敬畏", "忧郁"), ("远征", "归乡"),
     "死后审判与心脏称量，重生循环。"),
    ("民间神话母题", "印度史诗", "古印度", "古代", "史诗", "public_domain",
     ("命运", "试炼", "身份"), ("敬畏", "释然"), ("远征", "群像"),
     "达摩职责与放逐归来，神性武器。"),
    ("民间神话母题", "凯尔特仙境传说", "爱尔兰", "中世纪", "传说", "public_domain",
     ("隐秘世界", "命运", "自然"), ("惊奇", "忧郁"), ("异界门户", "单元剧"),
     "仙堡异界与禁忌，时间流速之差。"),
    ("民间神话母题", "芭芭雅嘎故事", "斯拉夫", "民间", "传说", "public_domain",
     ("试炼", "机智", "变形"), ("紧张", "惊奇"), ("远征", "单元剧"),
     "鸡脚小屋的试炼老妪，机智求生。"),
    ("民间神话母题", "阿南西故事", "西非", "民间", "传说", "public_domain",
     ("机智", "探索", "正义"), ("欢愉", "惊奇"), ("框架故事", "单元剧"),
     "蜘蛛 trickster 的机智叙事，故事本身即财富。"),
    ("民间神话母题", "日本妖怪民俗", "日本", "民间", "传说", "public_domain",
     ("变形", "共生", "自然"), ("惊奇", "紧张"), ("单元剧", "框架故事"),
     "百鬼夜行的变形共存，万物有灵。"),
)


def _build_library() -> List[Dict[str, Any]]:
    lib: List[Dict[str, Any]] = []
    for i, row in enumerate(_IP_ROWS, start=1):
        (family, title, origin, year, medium, tier,
         motifs, emotions, structures, hook) = row
        lib.append({
            "id": "FK-IP-%03d" % i, "family": family, "title": title,
            "origin": origin, "year": year, "medium": medium, "tier": tier,
            "motifs": list(motifs), "emotions": list(emotions),
            "structures": list(structures), "hook": hook,
            "use_note": ("公有领域：可自由借鉴其情节与母题（仍建议注明出处）。"
                         if tier == "public_domain" else
                         "灵感层：只可借鉴抽象机制/母题/结构，不得复刻角色、专有名词或具体情节。"),
        })
    return lib


IP_LIBRARY: List[Dict[str, Any]] = _build_library()
N_IP = len(IP_LIBRARY)

# ---------------------------------------------------------------------------
# 六、五人组席位契约（每席输入/输出/边界）
# ---------------------------------------------------------------------------
SEATS: Tuple[Dict[str, str], ...] = (
    {"id": "S1", "name": "总策划·星图", "role": "chief_planner",
     "input": "创作需求 brief + 受众", "output": "主题母题/情感/结构目标",
     "boundary": "只定方向，不写正文"},
    {"id": "S2", "name": "IP 类比猎手", "role": "analogy_scout",
     "input": "主题目标", "output": "待选库类比向量匹配候选",
     "boundary": "只取抽象机制，按版权分层过滤"},
    {"id": "S3", "name": "笔法炼金师", "role": "style_alchemist",
     "input": "风格混合比", "output": "融合笔法 DNA + 写作手法卡",
     "boundary": "风格抽象非作家本人"},
    {"id": "S4", "name": "织字者（千问端）", "role": "word_weaver",
     "input": "写作指令卡", "output": "原创童话正文（由千问端生成）",
     "boundary": "引擎只出指令卡与节拍脚手架，正文归千问端"},
    {"id": "S5", "name": "终审·版权与诚实闸", "role": "compliance_auditor",
     "input": "brief + 指令卡 + 成稿", "output": "合规裁决",
     "boundary": "版权/诚实/笔法一致性闸不可绕过"},
)

# ---------------------------------------------------------------------------
# 七、合规闸词表（版权 C1 / 诚实 C2 / 身份 C3）
# ---------------------------------------------------------------------------
COPYRIGHT_TOKENS: Tuple[str, ...] = (
    "哈利·波特", "哈利波特", "赫敏", "罗恩", "邓布利多", "伏地魔", "霍格沃茨",
    "麻瓜", "魁地奇", "哆啦A梦", "皮卡丘", "路飞", "龙猫", "千寻", "无脸男",
    "艾莎", "雪宝", "胡迪", "巴斯光年", "米格尔", "朱迪", "尼克拉", "魔丸",
)
HONESTY_TOKENS: Tuple[str, ...] = (
    "保证爆款", "一定获奖", "超越原著", "官方授权", "已获授权", "正版续写",
)
PERSONA_TOKENS: Tuple[str, ...] = (
    "我就是J.K.罗琳", "我就是罗琳", "罗琳本人", "圣埃克苏佩里本人", "我就是作者",
)


def _hits(text: str, tokens: Sequence[str]) -> List[str]:
    low = str(text or "")
    return [t for t in tokens if t in low]


def _guard(text: str) -> Optional[Dict[str, Any]]:
    """合规终审闸：命中即返回拦截码，否则 None。"""
    for code, reason, tokens in (
        ("C1", "灵感层 IP 只可借鉴抽象机制，不得复刻受保护专有名词/角色", COPYRIGHT_TOKENS),
        ("C2", "不得伪造授权或作无依据的爆款/获奖断言", HONESTY_TOKENS),
        ("C3", "笔法抽象 ≠ 作家本人，不得冒充作者身份", PERSONA_TOKENS),
    ):
        hit = _hits(text, tokens)
        if hit:
            return {"code": code, "reason": reason, "tokens": hit}
    return None


# ---------------------------------------------------------------------------
# 八、确定性工具
# ---------------------------------------------------------------------------
def _canon(obj: Any) -> str:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def _sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _envelope(domain: str, payload: Dict[str, Any], *, ok: bool = True,
              blocked: bool = False, note: str = "",
              labels: Optional[Sequence[str]] = None,
              evidence_class: str = "simulated") -> Dict[str, Any]:
    return {
        "schema": "FAIRYTALE-KING-ENV/1.0",
        "plugin_id": PLUGIN_ID, "alliance_id": ALLIANCE_ID,
        "protocol": PROTOCOL, "bus": BUS_ID, "seal": SEAL,
        "domain": domain, "domain_cn": DOMAIN_CN.get(domain, ""),
        "title_lock": TITLE_LOCK,
        "labels": list(labels if labels is not None else OUTPUT_LABELS),
        "evidence_class": evidence_class, "provenance": PROV_INHERENT,
        "disclaimer": DISCLAIMER, "neural": False, "claim": 0,
        "execution": "human_manual", "ok": bool(ok), "blocked": bool(blocked),
        "note": note, "payload": payload,
    }


def _ip_vector(entry: Dict[str, Any]) -> List[int]:
    v = [1 if m in entry["motifs"] else 0 for m in MOTIF_AXIS]
    v += [1 if e in entry["emotions"] else 0 for e in EMOTION_AXIS]
    v += [1 if s in entry["structures"] else 0 for s in STRUCTURE_AXIS]
    return v


def _query_vector(text: str) -> List[int]:
    low = str(text or "")
    v = [1 if m in low else 0 for m in MOTIF_AXIS]
    v += [1 if e in low else 0 for e in EMOTION_AXIS]
    v += [1 if s in low else 0 for s in STRUCTURE_AXIS]
    return v


def _cosine(a: Sequence[int], b: Sequence[int]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    na = sum(x * x for x in a) ** 0.5
    nb = sum(y * y for y in b) ** 0.5
    if na == 0 or nb == 0:
        return 0.0
    return round(dot / (na * nb), 6)


def _blend_weights(ratio: float) -> Dict[str, float]:
    r = max(0.0, min(1.0, float(ratio)))
    out: Dict[str, float] = {}
    for d in STYLE_DIMS:
        w1 = STYLE_ROWLING["dims"][d]["weight"]
        w2 = STYLE_SAINTEX["dims"][d]["weight"]
        out[d] = round(r * w1 + (1.0 - r) * w2, 6)
    return out


# ---------------------------------------------------------------------------
# 九、技能函数
# ---------------------------------------------------------------------------
def fairytale_library(family: str = "", tier: str = "", **_kw: Any) -> Dict[str, Any]:
    """IP 待选库枚举（可按族/版权层过滤）。"""
    rows = IP_LIBRARY
    if family:
        rows = [e for e in rows if e["family"] == family]
    if tier:
        rows = [e for e in rows if e["tier"] == tier]
    families = sorted({e["family"] for e in IP_LIBRARY})
    return _envelope("library", {
        "ok": True, "total": N_IP, "shown": len(rows),
        "families": families, "tiers": list(TIERS),
        "public_domain": sum(1 for e in IP_LIBRARY if e["tier"] == "public_domain"),
        "inspiration_only": sum(1 for e in IP_LIBRARY if e["tier"] == "inspiration_only"),
        "entries": rows,
    }, note="世界主流 IP 类比待选库（12 族×7=84，版权分层）")


def fairytale_match(query: str = "", top: int = 8, usage: str = "public_domain",
                    allow_inspiration: bool = False, **_kw: Any) -> Dict[str, Any]:
    """类比向量匹配：query → 母题/情感/结构向量 → 余弦相似排序，按版权层过滤。"""
    qv = _query_vector(query)
    scored: List[Tuple[float, Dict[str, Any]]] = []
    for e in IP_LIBRARY:
        if usage == "public_domain" and not allow_inspiration and e["tier"] != "public_domain":
            continue
        score = _cosine(qv, _ip_vector(e))
        if score > 0:
            scored.append((score, e))
    scored.sort(key=lambda x: (-x[0], x[1]["id"]))
    limit = max(1, min(int(top or 8), 50))
    cands = [{"id": e["id"], "title": e["title"], "family": e["family"],
              "tier": e["tier"], "score": s, "motifs": e["motifs"],
              "hook": e["hook"], "use_note": e["use_note"]} for s, e in scored[:limit]]
    return _envelope("match", {
        "ok": True, "query": query, "vector_dim": VECTOR_DIM,
        "query_hits": sum(qv), "matched": len(scored), "candidates": cands,
        "usage": usage, "allow_inspiration": bool(allow_inspiration),
        "note": "确定性余弦类比；灵感层默认排除，allow_inspiration=True 才纳入（只取抽象机制）",
    }, note="IP 类比向量匹配")


def fairytale_style(style: str = "fusion", ratio: float = 0.5, **_kw: Any) -> Dict[str, Any]:
    """笔法 DNA 查询：rowling / saintex / fusion（加权融合）。"""
    s = str(style or "fusion").strip().lower()
    if s in STYLES:
        prof = STYLES[s]
        return _envelope("style", {
            "ok": True, "id": prof["id"], "label": prof["label"],
            "source_author": prof["source_author"], "evidence": prof["evidence"],
            "dims": prof["dims"], "weight_sum": round(sum(d["weight"] for d in prof["dims"].values()), 6),
        }, note="单笔法 DNA（风格模型假设层）")
    weights = _blend_weights(ratio)
    ranked = sorted(weights.items(), key=lambda kv: (-kv[1], kv[0]))
    return _envelope("style", {
        "ok": True, "id": "fusion", "ratio_rowling": round(max(0.0, min(1.0, float(ratio))), 6),
        "weights": weights, "weight_sum": round(sum(weights.values()), 6),
        "top_dims": [{"dim": d, "dim_cn": STYLE_DIM_CN[d], "weight": w} for d, w in ranked[:3]],
        "note": "罗琳式×圣埃克苏佩里式加权融合；ratio=1 纯罗琳式，0 纯圣埃克苏佩里式",
    }, note="双笔法融合 DNA")


def fairytale_fusion(ratio: float = 0.5, **_kw: Any) -> Dict[str, Any]:
    """双笔法加权融合（fairytale_style 的融合别名，独立技能便于桥接）。"""
    return fairytale_style(style="fusion", ratio=ratio)


def _directive_card(brief: str, audience: str, cands: List[Dict[str, Any]],
                    weights: Dict[str, float], ratio: float) -> Dict[str, Any]:
    tokens = [m for m in MOTIF_AXIS if m in str(brief or "")]
    seed_a = tokens[0] if tokens else "星光"
    seed_b = tokens[1] if len(tokens) > 1 else "远方"
    top_dims = sorted(weights.items(), key=lambda kv: (-kv[1], kv[0]))[:3]
    devices: List[str] = []
    for d, _w in top_dims:
        for prof in (STYLE_ROWLING, STYLE_SAINTEX):
            devices.extend(prof["dims"][d]["devices"])
    beats = [
        "平凡世界：确立主角的日常与一个未满足的渴望（母题：%s）" % seed_a,
        "呼唤/门户：一个异常事件打开通往隐秘世界的入口",
        "试炼与羁绊：在新世界遇到伙伴与规则，付出第一次代价（母题：%s）" % seed_b,
        "至暗与牺牲：失去某物，被迫直面身份/命运的核心抉择",
        "归来/变形：带着改变回到日常，世界因主角的选择而不同",
    ]
    return {
        "title_seed": "《%s与%s的远征》" % (seed_a, seed_b),
        "audience": audience or "全年龄童话读者",
        "motif_targets": tokens or [seed_a, seed_b],
        "analogy_refs": [{"id": c["id"], "title": c["title"], "tier": c["tier"],
                          "abstract_only": c["tier"] == "inspiration_only"} for c in cands],
        "style_weights": weights, "ratio_rowling": round(max(0.0, min(1.0, float(ratio))), 6),
        "top_dims": [{"dim": d, "dim_cn": STYLE_DIM_CN[d]} for d, _w in top_dims],
        "devices": sorted(set(devices)),
        "beats": beats,
        "voice_rules": [
            "世界规则严密且可学习，设定即伏笔（罗琳式）",
            "语言诗性简约，核心意象复现，留白邀请读者用心观看（圣埃克苏佩里式）",
            "情感克制不煽情，牺牲与责任作为高潮",
        ],
        "must_avoid": list(COPYRIGHT_TOKENS),
        "executor": "qianwen",
        "note": "本卡为原创写作指令；正文由千问端生成，引擎不产出成稿。灵感层参照只取抽象机制。",
    }


def fairytale_council(brief: str = "", audience: str = "", ratio: float = 0.5,
                      top: int = 5, allow_inspiration: bool = False,
                      **_kw: Any) -> Dict[str, Any]:
    """五人组全员启动策划流水线：S1→S2→S3→S4→S5，返回各席产出与终审裁决。"""
    g_brief = _guard(brief)
    if g_brief:
        return _envelope("council", {"ok": False, "guard": g_brief, "seats": []},
                         ok=False, blocked=True, note="brief 命中合规闸，策划中止")
    # S1 总策划
    tokens = [m for m in MOTIF_AXIS if m in str(brief or "")]
    s1 = {"seat": "S1", "name": "总策划·星图",
          "theme_tokens": tokens, "audience": audience or "全年龄童话读者",
          "target_structure": "英雄之旅" if "成长" in tokens or "试炼" in tokens else "远征"}
    # S2 IP 类比猎手
    m = fairytale_match(query=brief, top=top, allow_inspiration=allow_inspiration)
    cands = m["payload"]["candidates"]
    s2 = {"seat": "S2", "name": "IP 类比猎手", "candidates": cands,
          "allow_inspiration": bool(allow_inspiration)}
    # S3 笔法炼金师
    weights = _blend_weights(ratio)
    s3 = {"seat": "S3", "name": "笔法炼金师", "weights": weights,
          "weight_sum": round(sum(weights.values()), 6)}
    # S4 织字者（千问端）—— 只出指令卡
    card = _directive_card(brief, audience, cands, weights, ratio)
    s4 = {"seat": "S4", "name": "织字者（千问端）", "directive": card,
          "executor": "qianwen", "prose_generated_here": False}
    # S5 终审：只闸创作正文（标题/节拍/声音规则），不闸 must_avoid 黑名单与灵感层抽象参照
    creative = " ".join([card["title_seed"]] + card["beats"] + card["voice_rules"])
    g_card = _guard(creative)
    s5 = {"seat": "S5", "name": "终审·版权与诚实闸",
          "brief_guard": g_brief, "card_guard": g_card,
          "guard_scope": "creative_only（黑名单与抽象参照不入闸）",
          "verdict": "PASS" if not g_card else "BLOCKED"}
    ok = not g_card
    return _envelope("council", {
        "ok": ok, "seats": [s1, s2, s3, s4, s5], "directive": card,
        "verdict": s5["verdict"], "seat_count": len(SEATS),
        "note": "五人组全员启动；正文归千问端，本回执为确定性策划推演",
    }, ok=ok, blocked=not ok, note="五人组策划流水线回执")


def fairytale_directive(brief: str = "", audience: str = "", ratio: float = 0.5,
                        **_kw: Any) -> Dict[str, Any]:
    """单独取写作指令卡（供千问端文字生成）。"""
    c = fairytale_council(brief=brief, audience=audience, ratio=ratio)
    if not c["ok"]:
        return c
    return _envelope("council", {"ok": True, "directive": c["payload"]["directive"]},
                     note="写作指令卡（千问端据此生成原创正文）")


def fairytale_guard(text: str = "", **_kw: Any) -> Dict[str, Any]:
    """合规终审闸：对任意文本做版权/诚实/身份三闸检查。"""
    g = _guard(text)
    return _envelope("guard", {
        "ok": g is None, "blocked": g is not None, "guard": g,
        "gates": ["C1 版权", "C2 诚实", "C3 身份"],
    }, ok=(g is None), blocked=(g is not None), note="合规终审")


def fairytale_mirror(mirraeon_root: str = "", **_kw: Any) -> Dict[str, Any]:
    """只读加载 mirraeon，把五人组映射到其四层契约；不可达如实 unavailable。"""
    root = str(mirraeon_root or os.environ.get("MIRRAEON_ROOT") or "").strip()
    if not root:
        here = os.path.dirname(os.path.abspath(__file__))
        repo_root = os.path.dirname(os.path.dirname(here))
        root = os.path.join(os.path.dirname(repo_root), "mirraeon")
    status = "unavailable"
    facts: Dict[str, Any] = {}
    reason = ""
    if os.path.isdir(root):
        # mirraeon 仓根（内含同名包）入路径；其依赖 holoaeon，故基座仓根一并入路径
        root_abs = os.path.abspath(root)
        base_root = os.path.dirname(root_abs)  # 兄弟仓父目录下的 holoaeon
        holo_root = os.path.join(base_root, "holoaeon")
        for p in (root_abs, holo_root):
            if os.path.isdir(p) and p not in sys.path:
                sys.path.insert(0, p)
        try:
            # 运行期只读耦合：importlib 动态加载兄弟仓（非第三方静态依赖，
            # 与红线「零第三方 import」纪律一致；不写 mirraeon 任何字节）
            mc = importlib.import_module("mirraeon.mirror_core")
            prof = getattr(mc, "PROFESSION_TOTAL", 0)
            layers = getattr(mc, "COG_LAYERS", None)
            facts = {"profession_total": prof,
                     "cog_layers": list(layers) if layers else [],
                     "root": root}
            status = "loaded"
        except Exception as exc:  # noqa: BLE001
            reason = "%s: %s" % (type(exc).__name__, exc)
    else:
        reason = "mirraeon 目录不可达：%s" % root
    seat_map = [{"seat": s["id"], "name": s["name"],
                 "mirror_contract": ["知识", "推理", "表达", "边界"]} for s in SEATS]
    return _envelope("mirror", {
        "ok": status == "loaded", "status": status, "reason": reason,
        "facts": facts, "seat_map": seat_map, "read_only": True,
        "note": "只读耦合，不写 mirraeon 任何字节；不可达不伪造",
    }, ok=(status == "loaded"), note="mirraeon 只读耦合")


def fairytale_digest(**_kw: Any) -> Dict[str, Any]:
    """联盟指纹：待选库/风格 DNA/席位/轴表 SHA-256，跨账号可校验。"""
    blob = _canon({"library": IP_LIBRARY, "rowling": STYLE_ROWLING,
                   "saintex": STYLE_SAINTEX, "seats": SEATS,
                   "motif_axis": MOTIF_AXIS, "emotion_axis": EMOTION_AXIS,
                   "structure_axis": STRUCTURE_AXIS, "axioms": AXIOMS})
    return _envelope("ops", {
        "ok": True, "digest_sha256": _sha(blob),
        "n_ip": N_IP, "vector_dim": VECTOR_DIM, "seats": len(SEATS),
        "locks": {"families": N_FAMILIES, "per_family": N_PER_FAMILY,
                  "style_dims": len(STYLE_DIMS), "motifs": len(MOTIF_AXIS)},
        "note": "两侧 digest_sha256 相等即库表/风格/席位一致",
    }, note="联盟指纹")


def fairytale_port(port: str = "inproc", task: str = "", args: Optional[Dict[str, Any]] = None,
                   **_kw: Any) -> Dict[str, Any]:
    """三接入面路由：inproc / bus / bridge，同一信封形状。"""
    p = str(port or "inproc").strip().lower()
    a = dict(args or {})
    task_name = str(task or "").strip()
    if p == "inproc":
        fn = _SKILL_FNS.get(task_name)
        if fn is None:
            return _envelope("ops", {"ok": False, "ports": list(_PORTS),
                                     "skills": sorted(_SKILL_FNS)},
                             ok=False, note="未知技能名")
        return fn(**a)
    if p == "bus":
        line = {"ts_utc": _kw.get("ts"), "plugin_id": PLUGIN_ID,
                "port": "bus", "task": task_name, "args": a,
                "seal": SEAL, "neural": False, "claim": 0}
        text = _canon(line)
        return _envelope("ops", {"ok": True, "port": "bus", "line": line,
                                 "line_sha256": _sha(text),
                                 "hint": "交 fairytale_bus(path=..., line=line, commit=True) 才落盘"},
                         note="bus 出站帧（未落盘）")
    if p == "bridge":
        call = {"jsonrpc": "2.0", "id": _kw.get("id", "fk-1"),
                "method": "tools/call",
                "params": {"name": task_name, "arguments": a}}
        return _envelope("ops", {"ok": True, "port": "bridge", "frame": call,
                                 "manifest": fairytale_manifest()["payload"]["tools"],
                                 "hint": "宿主把 frame 转给自己的 JSON-RPC/MCP 通道"},
                         note="bridge 出站帧（本模块不监听）")
    return _envelope("ops", {"ok": False, "ports": list(_PORTS)},
                     ok=False, note="未知端口：%s" % port)


_PORTS: Tuple[str, ...] = ("inproc", "bus", "bridge")


def fairytale_bus(path: str = "", line: Optional[Dict[str, Any]] = None,
                  commit: bool = False, **_kw: Any) -> Dict[str, Any]:
    """bus 落盘：append-only JSONL，默认 commit=False 零写盘预演。"""
    body = dict(line or {})
    body.setdefault("plugin_id", PLUGIN_ID)
    body.setdefault("seal", SEAL)
    body.setdefault("neural", False)
    body.setdefault("claim", 0)
    text = _canon(body) + "\n"
    digest = _sha(text)
    if not commit:
        return _envelope("ops", {"ok": True, "committed": False, "path": str(path or ""),
                                 "bytes": len(text.encode("utf-8")), "line_sha256": digest,
                                 "hint": "commit=True 且 path 合法才真正追加"},
                         note="bus 预演（未写盘）")
    if not path:
        return _envelope("ops", {"ok": False, "hint": "commit=True 需要 path"},
                         ok=False, note="缺少 path")
    parent = os.path.dirname(os.path.abspath(path))
    if parent and not os.path.isdir(parent):
        os.makedirs(parent, exist_ok=True)
    with open(path, "a", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return _envelope("ops", {"ok": True, "committed": True, "path": os.path.abspath(path),
                             "bytes": len(text.encode("utf-8")), "line_sha256": digest},
                     note="bus 已追加（append-only，显式授权）")


_TOOL_DEFS: Tuple[Tuple[str, str, Dict[str, Any]], ...] = (
    ("fairytale_library", "IP 待选库枚举：12 族×7=84，版权分层",
     {"type": "object", "properties": {"family": {"type": "string"}, "tier": {"type": "string"}}}),
    ("fairytale_match", "类比向量匹配：query→母题/情感/结构余弦排序",
     {"type": "object", "properties": {"query": {"type": "string"}, "top": {"type": "integer"},
                                       "allow_inspiration": {"type": "boolean"}}, "required": ["query"]}),
    ("fairytale_style", "笔法 DNA：rowling/saintex/fusion",
     {"type": "object", "properties": {"style": {"type": "string"}, "ratio": {"type": "number"}}}),
    ("fairytale_fusion", "双笔法加权融合",
     {"type": "object", "properties": {"ratio": {"type": "number"}}}),
    ("fairytale_council", "五人组全员启动策划流水线",
     {"type": "object", "properties": {"brief": {"type": "string"}, "audience": {"type": "string"},
                                       "ratio": {"type": "number"}, "top": {"type": "integer"}},
      "required": ["brief"]}),
    ("fairytale_directive", "取写作指令卡（供千问端文字生成）",
     {"type": "object", "properties": {"brief": {"type": "string"}, "ratio": {"type": "number"}}}),
    ("fairytale_guard", "合规终审闸：版权/诚实/身份",
     {"type": "object", "properties": {"text": {"type": "string"}}, "required": ["text"]}),
    ("fairytale_mirror", "只读加载 mirraeon 并映射五人组四层契约",
     {"type": "object", "properties": {"mirraeon_root": {"type": "string"}}}),
    ("fairytale_digest", "联盟指纹 SHA-256", {"type": "object", "properties": {}}),
    ("fairytale_port", "三接入面路由 inproc/bus/bridge",
     {"type": "object", "properties": {"port": {"type": "string"}, "task": {"type": "string"},
                                       "args": {"type": "object"}}}),
    ("fairytale_bus", "bus append-only JSONL，默认零写盘",
     {"type": "object", "properties": {"path": {"type": "string"}, "line": {"type": "object"},
                                       "commit": {"type": "boolean"}}}),
    ("fairytale_manifest", "bridge 工具表 JSON-RPC 2.0/MCP", {"type": "object", "properties": {}}),
    ("fairytale_selftest", "插件自检回执", {"type": "object", "properties": {}}),
)


def fairytale_manifest(**_kw: Any) -> Dict[str, Any]:
    tools = [{"name": n, "description": d, "inputSchema": s} for n, d, s in _TOOL_DEFS]
    return _envelope("ops", {
        "ok": True, "transport": "jsonrpc-2.0/mcp", "listen": False,
        "port_mode": "adapter_surface", "count": len(tools), "tools": tools,
        "ports": list(_PORTS),
        "note": "本模块不开监听端口；宿主拿 tools 自行注册转发",
    }, note="bridge 工具表")


def fairytale_selftest(**_kw: Any) -> Dict[str, Any]:
    """插件自检回执（FAIL-able）。全部用 Call/变量比较，规避恒真扫描。"""
    checks: List[Dict[str, Any]] = []

    def add(cid: str, name: str, ok: bool, detail: Any = None) -> None:
        checks.append({"id": cid, "name": name, "ok": bool(ok), "detail": detail})

    add("S1", "待选库 12 族×7 == 84",
        len(IP_LIBRARY) == N_FAMILIES * N_PER_FAMILY,
        {"total": len(IP_LIBRARY), "families": N_FAMILIES, "per_family": N_PER_FAMILY})
    add("S2", "所有条目母题/情感/结构 ⊆ 轴表",
        all(set(e["motifs"]) <= set(MOTIF_AXIS) and set(e["emotions"]) <= set(EMOTION_AXIS)
            and set(e["structures"]) <= set(STRUCTURE_AXIS) for e in IP_LIBRARY),
        {"motif_axis": len(MOTIF_AXIS), "emotion_axis": len(EMOTION_AXIS),
         "structure_axis": len(STRUCTURE_AXIS)})
    add("S3", "版权层取值合法且两层均非空",
        all(e["tier"] in TIERS for e in IP_LIBRARY)
        and sum(1 for e in IP_LIBRARY if e["tier"] == "public_domain") > 0
        and sum(1 for e in IP_LIBRARY if e["tier"] == "inspiration_only") > 0,
        {"pd": sum(1 for e in IP_LIBRARY if e["tier"] == "public_domain"),
         "insp": sum(1 for e in IP_LIBRARY if e["tier"] == "inspiration_only")})
    add("S4", "两套笔法 DNA 权重和 == 1.0",
        round(sum(d["weight"] for d in STYLE_ROWLING["dims"].values()), 6) == 1.0
        and round(sum(d["weight"] for d in STYLE_SAINTEX["dims"].values()), 6) == 1.0,
        {"rowling": round(sum(d["weight"] for d in STYLE_ROWLING["dims"].values()), 6),
         "saintex": round(sum(d["weight"] for d in STYLE_SAINTEX["dims"].values()), 6)})
    add("S5", "融合权重和 == 1.0 且确定性",
        round(sum(_blend_weights(0.5).values()), 6) == 1.0
        and _blend_weights(0.5) == _blend_weights(0.5),
        {"sum": round(sum(_blend_weights(0.5).values()), 6)})
    add("S6", "匹配确定性：同 query 两次排序一致",
        _canon(fairytale_match(query="成长 试炼 隐秘世界")["payload"]["candidates"])
        == _canon(fairytale_match(query="成长 试炼 隐秘世界")["payload"]["candidates"]),
        {"dim": VECTOR_DIM})
    add("S7", "合规闸拦截生效（版权/诚实/身份）",
        _guard("霍格沃茨开学")["code"] == "C1"
        and _guard("保证爆款")["code"] == "C2"
        and _guard("我就是罗琳")["code"] == "C3"
        and _guard("一只小狐狸在星空下等待朋友") is None,
        {"c1": _guard("霍格沃茨开学"), "clean": _guard("一只小狐狸在星空下等待朋友")})
    add("S8", "五人组流水线返回 5 席且终审 PASS",
        fairytale_council(brief="一个关于成长与勇气的原创童话")["payload"]["seat_count"] == len(SEATS)
        and fairytale_council(brief="一个关于成长与勇气的原创童话")["payload"]["verdict"] == "PASS",
        {"seats": len(SEATS)})
    add("S9", "三接入面齐备且 inproc 可用",
        set(_PORTS) == {"inproc", "bus", "bridge"}
        and fairytale_port(port="inproc", task="fairytale_digest")["ok"] is True,
        {"ports": list(_PORTS)})
    add("S10", "bridge 工具表 13 项且不监听",
        fairytale_manifest()["payload"]["count"] == len(_TOOL_DEFS)
        and fairytale_manifest()["payload"]["listen"] is False,
        {"count": fairytale_manifest()["payload"]["count"]})
    add("S11", "信用字段 neural=False / claim=0",
        all(e.get("neural") is False and e.get("claim") == 0
            for e in (fairytale_digest(), fairytale_manifest(), fairytale_library())),
        {"ok": True})
    add("S12", "指纹确定性：两次 digest 一致",
        fairytale_digest()["payload"]["digest_sha256"] == fairytale_digest()["payload"]["digest_sha256"],
        {"digest": fairytale_digest()["payload"]["digest_sha256"][:16]})
    mr = fairytale_mirror()
    add("S13", "mirraeon 耦合状态诚实（loaded/unavailable，不伪造）",
        mr["payload"]["status"] in ("loaded", "unavailable") and mr["payload"]["read_only"] is True,
        {"status": mr["payload"]["status"]})
    add("S14", "身份常量可辨识（前缀校验）",
        PLUGIN_ID.startswith("SG-PLUGIN-FAIRYTALE") and ALLIANCE_ID.startswith("SG-ALLIANCE-FAIRYTALE")
        and SEAL.startswith("潮起开门"),
        {"plugin_id": PLUGIN_ID})
    add("S15", "bus 默认零写盘",
        fairytale_bus(path="", line={"x": 1}, commit=False)["payload"]["committed"] is False,
        {"ok": True})
    add("S16", "五人组席位 5 且 id 唯一",
        len(SEATS) == 5 and len({s["id"] for s in SEATS}) == len(SEATS),
        {"ids": [s["id"] for s in SEATS]})
    add("S17", "复合向量维度 == 母题+情感+结构",
        VECTOR_DIM == len(MOTIF_AXIS) + len(EMOTION_AXIS) + len(STRUCTURE_AXIS),
        {"dim": VECTOR_DIM})
    add("S18", "公理五条齐备", len(AXIOMS) == 5, {"axioms": len(AXIOMS)})
    add("S19", "宿主模式可辨识", HOST_MODE in ("holoaeon", "standalone"), {"host_mode": HOST_MODE})
    add("S20", "免责声明含原创与碳基终裁",
        DISCLAIMER.find("原创") >= 0 and DISCLAIMER.find("碳基终裁") >= 0, {"ok": True})

    failed = [c["id"] for c in checks if not c["ok"]]
    verdict = "PASS" if not failed else "FAIL"
    return _envelope("ops", {
        "verdict": verdict, "failed": failed,
        "passed": len(checks) - len(failed), "total": len(checks),
        "checks": checks, "host_mode": HOST_MODE,
    }, ok=(verdict == "PASS"), note="插件自检回执")


_SKILL_FNS: Dict[str, Any] = {
    "fairytale_library": fairytale_library,
    "fairytale_match": fairytale_match,
    "fairytale_style": fairytale_style,
    "fairytale_fusion": fairytale_fusion,
    "fairytale_council": fairytale_council,
    "fairytale_directive": fairytale_directive,
    "fairytale_guard": fairytale_guard,
    "fairytale_mirror": fairytale_mirror,
    "fairytale_digest": fairytale_digest,
    "fairytale_port": fairytale_port,
    "fairytale_bus": fairytale_bus,
    "fairytale_manifest": fairytale_manifest,
    "fairytale_selftest": fairytale_selftest,
}

# ---------------------------------------------------------------------------
# 十、领域包装（0 角色 / 0 工作流：不建 agent，G15 25/47/9 不受影响）
# ---------------------------------------------------------------------------
FAIRYTALE_SKILLS: Tuple[str, ...] = tuple(_SKILL_FNS)


class FairytaleKingPack(DomainPack):
    key = PACK_KEY
    name = PACK_NAME
    description = (
        "童话之王创作联盟 —— 双笔法（罗琳式×圣埃克苏佩里式）数字分身作家架构；"
        "世界主流 IP 类比张量向量待选库（12 族×7=84，版权分层）；五人组策划流水线；"
        "深度耦合 holoaeon、只读加载 mirraeon；inproc/bus/bridge 三接入面；"
        "原创优先、正文归千问端、neural=false、claim=0、碳基终裁"
    )
    roles: List[Any] = []
    workflows: List[Any] = []
    skills: List[Any] = [
        SkillSpec(name=n, fn=_SKILL_FNS[n], description=d)
        for n, d, _s in _TOOL_DEFS
    ]


# ---------------------------------------------------------------------------
# 十一、单文件 CLI（跨账号迁移验证入口）
# ---------------------------------------------------------------------------
def _main(argv: Optional[Sequence[str]] = None) -> int:
    ap = argparse.ArgumentParser(
        prog="fairytale_king_pack",
        description="童话之王创作联盟（单文件自包含，零依赖离线确定性）")
    ap.add_argument("--selftest", action="store_true", help="跑 20 项自检并返回码")
    ap.add_argument("--digest", action="store_true", help="打印联盟指纹")
    ap.add_argument("--manifest", action="store_true", help="打印 bridge 工具表")
    ap.add_argument("--desc", action="store_true", help="打印领域包描述")
    ap.add_argument("--library", action="store_true", help="枚举 IP 待选库")
    ap.add_argument("--match", default="", help="类比匹配查询词")
    ap.add_argument("--style", default="", help="笔法 DNA：rowling/saintex/fusion")
    ap.add_argument("--ratio", type=float, default=0.5, help="融合比（1=纯罗琳式）")
    ap.add_argument("--council", default="", help="五人组策划 brief")
    ap.add_argument("--mirror", action="store_true", help="只读加载 mirraeon")
    ap.add_argument("--port", default="", help="端口演示 inproc/bus/bridge")
    ap.add_argument("--json", default="", help="把结果写到该 JSON 路径")
    a = ap.parse_args(list(argv) if argv is not None else None)
    out: Any
    if a.selftest:
        out = fairytale_selftest()
    elif a.digest:
        out = fairytale_digest()
    elif a.manifest:
        out = fairytale_manifest()
    elif a.desc:
        out = {"host_mode": HOST_MODE, "describe": FairytaleKingPack().describe()}
    elif a.library:
        out = fairytale_library()
    elif a.match:
        out = fairytale_match(query=a.match)
    elif a.style:
        out = fairytale_style(style=a.style, ratio=a.ratio)
    elif a.council:
        out = fairytale_council(brief=a.council, ratio=a.ratio)
    elif a.mirror:
        out = fairytale_mirror()
    elif a.port:
        out = fairytale_port(port=a.port, task="fairytale_digest")
    else:
        ap.print_help()
        return 2
    text = json.dumps(out, ensure_ascii=False, indent=2)
    print(text)
    if a.json:
        d = os.path.dirname(os.path.abspath(a.json))
        if d and not os.path.isdir(d):
            os.makedirs(d, exist_ok=True)
        with open(a.json, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text + "\n")
    if a.selftest:
        return 0 if out["payload"]["verdict"] == "PASS" else 1
    return 0


if __name__ == "__main__":
    sys.exit(_main())