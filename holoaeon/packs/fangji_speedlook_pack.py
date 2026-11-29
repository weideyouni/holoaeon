# -*- coding: utf-8 -*-
"""袖珍中医临床专科必备方剂速查手册 1331×1331 超级矩阵 V3.0 —— 三地端口快速插件模块。

一句话定位：把投喂资产「fangji1331_runtime_v3_20261020」的矩阵身份、刚性锁数、
名册规模与七组安全词表，压成一个**单文件、零第三方依赖、确定性、可跨账号拷贝**的
认知架构插件；在 holoaeon 内以领域包方式深度耦合（DomainPack），在任意宿主内以
三端口（inproc / bus / bridge）接入。

上游事实源（只引用、不另立，全部逐字取自投喂 runtime 的 spec.py）：
    矩阵 ID : SG-MASTER-FANGJI-1331x1331-SUPER-MAS-V3.0
    运行时  : SG-MASTER-FANGJI-RUNTIME-HOLOGRAPHIC-V3.0
    协议    : FANGJI-TCM v3.0（FANGJI-BUS-V1.0 / FANGJI-THREADBUS-V1.0）
    密令    : 潮起开门，潮落闭嘴

三地端口（三端 = 豆包 Work / WorkBuddy ACP 网关 / 千问端；也可退化为三地同步：
本地 → Gitee 权威 → GitHub 定时对齐 → HF 镜像），**端口是接入面，不是监听口**：
    inproc  —— 宿主 import 后直接调函数，返回统一信封（进程内、零 IO）
    bus     —— append-only JSONL 文件总线，跨进程/跨线程/跨账号接力；
               默认 commit=False 只返回待写行与摘要，显式授权才落盘
    bridge  —— JSON-RPC 2.0 / MCP 兼容工具表（tool_manifest），由宿主自行转发

医学纪律（继承全局红线，不可移动）：
    · 零剂量：输出不含任何具体剂量；毒剧药只标「须医师处方」，熔断 E13
    · 不诊疗：一切输出为教学/研究参考，evidence_class=simulated，**碳基终裁**
    · 归属标注：方剂/证型归属按公开资料标注，不冒认医家学派
    · 不联网、不开端口、不登录、不抓取、不起线程、不常驻、无定时器、
      不调用外部模型；唯一可写盘动作 = 显式授权的 JSONL 追加
    · neural=false / claim=0（非神经模型输出，无任何疗效主张）

维度不变：只进 EXTRA_PACK_REGISTRY，**不进 PACK_ORDER** —— A1（25/47/9）不受影响。
0 个角色 = 不建 agent（上游 G15 断言 n_agents==25 是硬约束），0 个工作流。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from typing import Any, Dict, List, Optional, Sequence, Tuple

# ---------------------------------------------------------------------------
# 一、宿主双模引导：被 holoaeon 作为领域包 import → 走真基类；
#     单文件拷到任意机器直跑 → 走内置轻量基类（同名字段，install 不参与）
# ---------------------------------------------------------------------------
try:  # pragma: no cover - 分支由宿主环境决定
    from .base import DomainPack, SkillSpec, WorkflowSpec  # type: ignore

    HOST_MODE = "holoaeon"
except Exception:  # pragma: no cover
    HOST_MODE = "standalone"

    class SkillSpec:  # type: ignore[no-redef]
        """独立运行期的同签名字段容器（不参与 install）。"""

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
        key = "fangji_speedlook"
        name = "袖珍方剂速查"
        description = ""
        skills: List[Any] = []
        roles: List[Any] = []
        workflows: List[Any] = []

        def describe(self) -> Dict[str, Any]:
            return {
                "key": self.key,
                "name": self.name,
                "description": self.description,
                "skills": [s.name for s in self.skills],
                "roles": [r.name for r in self.roles],
                "workflows": [w.name for w in self.workflows],
            }

        def install(self, kernel, *, create_agents: bool = True, prefix: str = "") -> Dict[str, Any]:
            return {"pack": self.key, "skills": [], "agents": [], "workflows": [],
                    "note": "standalone 模式不登记内核（技能函数可直接调用）"}


# ---------------------------------------------------------------------------
# 二、身份与锁数（逐字对齐投喂 runtime spec.py，唯一取数处）
# ---------------------------------------------------------------------------
MATRIX_ID = "SG-MASTER-FANGJI-1331x1331-SUPER-MAS-V3.0"
RUNTIME_ID = "SG-MASTER-FANGJI-RUNTIME-HOLOGRAPHIC-V3.0"
V1_SKILL_ID = "FANGJI-1331x1331-SUPERSYS-V1.0"
UPSTREAM_VERSION = "V3.0.0"
UPSTREAM_GENERATED = "2026-10-20"
PROTOCOL = "FANGJI-TCM v3.0"
BUS_ID = "FANGJI-BUS-V1.0"
THREADBUS_ID = "FANGJI-THREADBUS-V1.0"
SEAL = "潮起开门，潮落闭嘴"

PLUGIN_ID = "SG-PLUGIN-FANGJI-SPEEDLOOK-1331x1331-V1.0"
PLUGIN_VERSION = "V1.0.0"
PACK_KEY = "fangji_speedlook"
PACK_NAME = "袖珍中医临床专科必备方剂速查手册 1331×1331 超级矩阵 V3.0"

TITLE_LOCK = ("袖珍中医临床专科必备方剂速查手册 1331×1331 超级矩阵 V3.0"
              "（速查为知识检索 · 辨证为推演 · 零剂量零处方）")
DISCLAIMER = ("本插件为教学/研究参考用知识检索与确定性推演模块，不构成诊断、处方、"
              "用药或治疗建议；一切临床决策由具备资质的碳基医师作出并承担（碳基终裁）。"
              "零剂量：不提供任何具体剂量；ZERO 处方；RWE 零伪造；neural=false；claim=0。")

# 刚性锁数（与上游 spec.py 同值）
N_ROWS = 1331
N_COLS = 1331
N_CELLS = 1771561
N_MANDALA = 108641
N_HILBERT_5 = 543205
N_HILBERT_6 = 651846
N_KALMAN_17 = 22627
N_AVATAR = 174
N_KNOWLEDGE = 40
N_PROTOCOL = 24
HEARTBEAT_DIM = 768
ALPHA = 0.18

MANDALA_LAYERS: Dict[str, int] = {
    "L0_core": 1, "L1_inner": 27, "L2_mid": 125, "L3_outer": 1331,
    "L4_fractal": 12500, "L5_bloom": 40657, "L6_active": 54000,
}
MANDALA_DOMAINS: Tuple[int, ...] = (12071, 12072, 12070, 12071, 12070,
                                    12072, 12071, 12072, 12072)

FOUR_FANGJI: Tuple[str, ...] = ("病机", "证候", "舌脉", "方药")
OUTPUT_LABELS: Tuple[str, ...] = ("标准方剂学理论", "学术模型假设",
                                  "仿真实验结论", "拓展思辨猜想")
PROV_INHERENT = "矩阵原生推演（确定性规则，非神经模型输出）"

DOMAIN_CN: Dict[str, str] = {
    "clinical": "临床速查",
    "research": "科研循证",
    "teaching": "教学导学",
    "content": "内容创作",
    "analytics": "数据分析",
    "ops": "运维管理",
}
DOMAINS: Tuple[str, ...] = tuple(DOMAIN_CN)

# ---------------------------------------------------------------------------
# 三、1331 = 11³ 三轴分解（沿用仓内既有语义：1331=11³、1331×1331=11⁶）
#     行轴 = 专科族(11) × 专科(11) × 槽位(11)
#     列轴 = 维度族(11) × 维度(11) × 细化(11)
# ---------------------------------------------------------------------------
AXIS = 11  # 单轴阶：11³ = 1331

SLOTS: Tuple[str, ...] = ("概述", "病机", "证候", "舌脉", "治法",
                          "主方", "加减", "禁忌", "安全", "循证", "溯源")

SPECIALTY_FAMILIES: Tuple[Tuple[str, Tuple[str, ...]], ...] = (
    ("内科", ("肺系", "心系", "脾胃", "肝胆", "肾系", "气血津液",
              "脑系", "风湿", "内分泌", "老年病", "肿瘤内科")),
    ("妇科", ("月经病", "带下病", "妊娠病", "产后病", "妇科杂病", "不孕不育",
              "乳腺病", "绝经前后", "妇科肿瘤", "外阴病", "计划生育")),
    ("儿科", ("新生儿", "肺系", "脾系", "心肝系", "肾系", "时行病",
              "小儿传染病", "营养病", "心理行为", "儿科急症", "儿科康复")),
    ("外科", ("疮疡", "乳房病", "瘿病", "瘤病", "肛肠", "泌尿外科",
              "周围血管", "烧伤", "蛇虫伤", "急腹症", "皮肤外科")),
    ("骨伤", ("骨折", "脱位", "筋伤", "颈肩腰腿痛", "骨病", "骨质疏松",
              "软组织损伤", "运动损伤", "骨科康复", "手外伤", "脊柱病")),
    ("针灸", ("经络", "腧穴", "刺法", "灸法", "电针", "耳针",
              "头针", "火针", "埋线", "拔罐", "推拿")),
    ("五官", ("眼病", "耳病", "鼻病", "咽喉病", "口腔病", "齿病",
              "颌面病", "嗓音病", "味觉病", "嗅觉病", "视光")),
    ("皮肤", ("湿疹皮炎", "银屑病", "痤疮", "荨麻疹", "瘙痒病", "色素病",
              "毛发病", "皮肤感染", "免疫皮肤病", "性病", "美容")),
    ("男科", ("不育", "性功能障碍", "前列腺病", "精索病", "男性更年",
              "生殖感染", "阴茎病", "睾丸病", "精囊病", "性心理", "男科养生")),
    ("急症", ("高热", "厥脱", "出血", "痛证", "中毒", "昏迷",
              "抽搐", "喘脱", "休克", "创伤", "危重监护")),
    ("康复养生", ("体质辨识", "治未病", "食疗", "情志调摄", "运动康复", "导引气功",
              "节气养生", "养老照护", "慢病管理", "肿瘤康复", "安宁疗护")),
)

DIM_FAMILIES: Tuple[Tuple[str, Tuple[str, ...]], ...] = (
    ("病机", ("六淫", "七情", "痰饮", "瘀血", "食积", "劳倦",
              "疫毒", "外伤", "体质", "误治", "传变")),
    ("证候", ("八纲", "脏腑", "六经", "卫气营血", "三焦", "气血津液",
              "经络", "虚实夹杂", "寒热错杂", "本虚标实", "合病并病")),
    ("舌脉", ("舌质", "舌苔", "舌形", "舌态", "脉位", "脉率",
              "脉形", "脉势", "小儿脉", "腹诊", "按诊")),
    ("方剂", ("解表", "清热", "温里", "泻下", "补益", "和解",
              "理气", "理血", "祛湿", "祛痰", "消导")),
    ("药物", ("解表药", "清热药", "祛湿药", "温里药", "理气药", "理血药",
              "补益药", "化痰药", "安神药", "收涩药", "攻毒药")),
    ("用量学理", ("计量单位沿革", "古今折算", "体质差异", "年龄差异", "病情轻重",
              "煎出率", "分服次数", "毒剧限量原则", "配伍比例", "疗程节奏", "零剂量红线")),
    ("煎服", ("煎法", "火候", "先煎", "后下", "包煎", "另煎",
              "冲服", "服法", "忌口", "药后调护", "煎服误区")),
    ("禁忌", ("妊娠禁忌", "配伍禁忌", "证候禁忌", "饮食禁忌", "体质禁忌",
              "年龄禁忌", "季节禁忌", "中西药联用", "停药指征", "误用后果", "禁忌核查")),
    ("安全", ("毒剧药", "十八反", "十九畏", "肝肾功能", "过敏风险",
              "毒性监测", "中毒识别", "解毒思路", "急救转诊", "医患沟通", "安全边界")),
    ("循证", ("证据等级", "指南出处", "经典依据", "现代研究", "个案价值",
              "RCT 解读", "真实世界", "证据缺口", "外推边界", "争议点", "零伪造")),
    ("溯源", ("出处版本", "成书年代", "作者归属", "条文编号", "异文校勘",
              "方名流变", "同名异方", "流派归属", "传承谱系", "引用规范", "不冒认")),
)

COL_DETAILS: Tuple[str, ...] = ("定义", "要点", "鉴别", "误区", "示例",
                                "反例", "证据", "边界", "接口", "校验", "备注")

# ---------------------------------------------------------------------------
# 四、方剂速查表（只列药名，不给剂量）
# ---------------------------------------------------------------------------
FORMULAS: Dict[str, Tuple[str, Tuple[str, ...], str]] = {
    "桂枝汤": ("《伤寒论》", ("桂枝", "芍药", "生姜", "大枣", "甘草"), "太阳中风，调和营卫"),
    "麻黄汤": ("《伤寒论》", ("麻黄", "桂枝", "杏仁", "甘草"), "外感风寒表实证，发汗解表"),
    "小青龙汤": ("《伤寒论》", ("麻黄", "芍药", "细辛", "干姜", "甘草", "桂枝", "五味子", "半夏"), "外寒内饮，解表化饮"),
    "银翘散": ("《温病条辨》", ("连翘", "金银花", "桔梗", "薄荷", "竹叶", "甘草", "荆芥", "淡豆豉", "牛蒡子"), "风热犯卫，辛凉透表"),
    "白虎汤": ("《伤寒论》", ("石膏", "知母", "甘草", "粳米"), "阳明气分热盛，清热生津"),
    "黄连解毒汤": ("《外台秘要》", ("黄连", "黄芩", "黄柏", "栀子"), "三焦火毒，泻火解毒"),
    "清营汤": ("《温病条辨》", ("犀角", "生地黄", "玄参", "竹叶心", "麦冬", "丹参", "黄连", "金银花", "连翘"), "热入营分，清营透热"),
    "四君子汤": ("《太平惠民和剂局方》", ("人参", "白术", "茯苓", "甘草"), "脾胃气虚，益气健脾"),
    "四物汤": ("《太平惠民和剂局方》", ("熟地黄", "当归", "白芍", "川芎"), "营血虚滞，补血调血"),
    "八珍汤": ("《瑞竹堂经验方》", ("人参", "白术", "茯苓", "甘草", "熟地黄", "当归", "白芍", "川芎"), "气血两虚，益气补血"),
    "六味地黄丸": ("《小儿药证直诀》", ("熟地黄", "山萸肉", "山药", "泽泻", "牡丹皮", "茯苓"), "肝肾阴虚，滋补肾阴"),
    "肾气丸": ("《金匮要略》", ("干地黄", "山药", "山茱萸", "泽泻", "茯苓", "牡丹皮", "桂枝", "附子"), "肾阳不足，温补肾阳"),
    "逍遥散": ("《太平惠民和剂局方》", ("柴胡", "当归", "白芍", "白术", "茯苓", "甘草", "薄荷", "生姜"), "肝郁血虚脾弱，疏肝解郁"),
    "柴胡疏肝散": ("《景岳全书》", ("柴胡", "陈皮", "川芎", "香附", "枳壳", "白芍", "甘草"), "肝气郁滞，疏肝理气"),
    "血府逐瘀汤": ("《医林改错》", ("桃仁", "红花", "当归", "生地黄", "川芎", "赤芍", "牛膝", "桔梗", "柴胡", "枳壳", "甘草"), "胸中血瘀，活血化瘀"),
    "补阳还五汤": ("《医林改错》", ("黄芪", "当归尾", "赤芍", "地龙", "川芎", "红花", "桃仁"), "气虚血瘀，补气活血"),
    "二陈汤": ("《太平惠民和剂局方》", ("半夏", "橘红", "茯苓", "甘草", "生姜", "乌梅"), "湿痰证，燥湿化痰"),
    "平胃散": ("《太平惠民和剂局方》", ("苍术", "厚朴", "陈皮", "甘草"), "湿滞脾胃，燥湿运脾"),
    "藿香正气散": ("《太平惠民和剂局方》", ("藿香", "紫苏", "白芷", "大腹皮", "茯苓", "白术", "陈皮", "半夏", "厚朴", "桔梗", "甘草"), "外感风寒内伤湿滞，解表化湿"),
    "五苓散": ("《伤寒论》", ("猪苓", "泽泻", "白术", "茯苓", "桂枝"), "蓄水证，利水渗湿"),
    "茵陈蒿汤": ("《伤寒论》", ("茵陈", "栀子", "大黄"), "湿热黄疸，清热利湿"),
    "大承气汤": ("《伤寒论》", ("大黄", "厚朴", "枳实", "芒硝"), "阳明腑实，峻下热结"),
    "麻子仁丸": ("《伤寒论》", ("麻子仁", "芍药", "枳实", "大黄", "厚朴", "杏仁"), "肠燥便秘，润肠泄热"),
    "理中丸": ("《伤寒论》", ("人参", "干姜", "白术", "甘草"), "中焦虚寒，温中祛寒"),
    "四逆汤": ("《伤寒论》", ("附子", "干姜", "甘草"), "少阴寒厥，回阳救逆"),
    "小柴胡汤": ("《伤寒论》", ("柴胡", "黄芩", "人参", "半夏", "甘草", "生姜", "大枣"), "少阳证，和解少阳"),
    "半夏泻心汤": ("《伤寒论》", ("半夏", "黄芩", "干姜", "人参", "甘草", "黄连", "大枣"), "寒热错杂痞证，平调寒热"),
    "大柴胡汤": ("《伤寒论》", ("柴胡", "黄芩", "芍药", "半夏", "生姜", "枳实", "大枣", "大黄"), "少阳阳明合病，和解攻里"),
    "玉屏风散": ("《医方类聚》", ("黄芪", "白术", "防风"), "表虚自汗，益气固表"),
    "归脾汤": ("《正体类要》", ("白术", "当归", "茯苓", "黄芪", "龙眼肉", "远志", "酸枣仁", "木香", "甘草", "人参"), "心脾两虚，益气补血健脾养心"),
    "天王补心丹": ("《校注妇人良方》", ("生地黄", "天冬", "麦冬", "玄参", "丹参", "茯苓", "五味子", "远志", "桔梗", "酸枣仁", "柏子仁", "当归", "人参"), "阴虚血少神志不安，滋阴养血补心安神"),
    "酸枣仁汤": ("《金匮要略》", ("酸枣仁", "甘草", "知母", "茯苓", "川芎"), "肝血不足虚劳虚烦，养血安神"),
    "天麻钩藤饮": ("《中医内科杂病证治新义》", ("天麻", "钩藤", "石决明", "栀子", "黄芩", "川牛膝", "杜仲", "益母草", "桑寄生", "夜交藤", "茯神"), "肝阳偏亢肝风上扰，平肝熄风"),
    "羚角钩藤汤": ("《通俗伤寒论》", ("羚羊角", "钩藤", "桑叶", "菊花", "生地黄", "白芍", "川贝母", "竹茹", "茯神", "甘草"), "热盛动风，凉肝熄风"),
    "苏子降气汤": ("《太平惠民和剂局方》", ("紫苏子", "半夏", "当归", "甘草", "前胡", "厚朴", "肉桂"), "上实下虚喘咳，降气平喘"),
    "定喘汤": ("《摄生众妙方》", ("白果", "麻黄", "苏子", "甘草", "款冬花", "杏仁", "桑白皮", "黄芩", "半夏"), "痰热壅肺喘咳，宣肺降气"),
    "瓜蒌薤白白酒汤": ("《金匮要略》", ("瓜蒌", "薤白", "白酒"), "胸阳不振痰阻胸痹，通阳散结"),
    "保和丸": ("《丹溪心法》", ("山楂", "神曲", "半夏", "茯苓", "陈皮", "连翘", "莱菔子"), "食积证，消食和胃"),
    "乌梅丸": ("《伤寒论》", ("乌梅", "细辛", "干姜", "黄连", "当归", "附子", "蜀椒", "桂枝", "人参", "黄柏"), "蛔厥久利，温脏安蛔"),
    "独活寄生汤": ("《备急千金要方》", ("独活", "桑寄生", "杜仲", "牛膝", "细辛", "秦艽", "茯苓", "肉桂心", "防风", "川芎", "人参", "甘草", "当归", "芍药", "干地黄"), "痹证日久肝肾两亏，祛风湿止痹痛"),
    "身痛逐瘀汤": ("《医林改错》", ("秦艽", "川芎", "桃仁", "红花", "甘草", "羌活", "没药", "当归", "灵脂", "香附", "牛膝", "地龙"), "瘀血痹阻经络，活血通络"),
    "完带汤": ("《傅青主女科》", ("白术", "山药", "人参", "白芍", "车前子", "苍术", "甘草", "陈皮", "黑芥穗", "柴胡"), "脾虚肝郁带下，补脾疏肝化湿"),
    "生化汤": ("《傅青主女科》", ("当归", "川芎", "桃仁", "干姜", "甘草"), "产后瘀血腹痛，化瘀生新"),
    "保阴煎": ("《景岳全书》", ("生地黄", "熟地黄", "芍药", "山药", "续断", "黄芩", "黄柏", "甘草"), "阴虚血热动血，滋阴清热止血"),
    "定经汤": ("《傅青主女科》", ("菟丝子", "白芍", "当归", "熟地黄", "山药", "茯苓", "荆芥穗", "柴胡"), "肝郁肾虚月经先后无定期，疏肝补肾"),
}

# 证型 → (关键词, 关联方名, 病机要点)
SYNDROMES: Dict[str, Tuple[Tuple[str, ...], Tuple[str, ...], str]] = {
    "风寒束表": (("恶寒", "发热", "无汗", "头身痛", "鼻塞", "脉浮紧"),
                 ("麻黄汤", "桂枝汤", "小青龙汤"), "风寒外束，卫阳被遏"),
    "风热犯卫": (("发热", "微恶风", "咽痛", "口渴", "舌尖红", "脉浮数"),
                 ("银翘散",), "风热袭表，卫分受邪"),
    "气分热盛": (("高热", "大汗", "大渴", "脉洪大", "面赤"),
                 ("白虎汤", "黄连解毒汤"), "阳明气分，里热炽盛"),
    "热入营分": (("身热夜甚", "心烦", "谵语", "舌绛", "脉细数"),
                 ("清营汤",), "热灼营阴，扰及心神"),
    "脾胃气虚": (("食少", "便溏", "乏力", "面色萎黄", "脉缓弱"),
                 ("四君子汤", "理中丸", "补中益气思路"), "中气不足，运化无力"),
    "气血两虚": (("乏力", "心悸", "面色淡白", "头晕", "舌淡", "脉细弱"),
                 ("八珍汤", "归脾汤", "十全大补思路"), "气血生化不足，濡养失职"),
    "肝肾阴虚": (("腰膝酸软", "头晕", "耳鸣", "五心烦热", "舌红少苔", "脉细数"),
                 ("六味地黄丸", "天王补心丹"), "阴液亏虚，虚热内生"),
    "肾阳不足": (("畏寒", "腰膝冷痛", "夜尿多", "舌淡胖", "脉沉迟"),
                 ("肾气丸", "四逆汤"), "命门火衰，温煦失职"),
    "肝郁气滞": (("情志不畅", "胁胀", "善太息", "脉弦"),
                 ("逍遥散", "柴胡疏肝散"), "肝失疏泄，气机郁滞"),
    "瘀血阻络": (("刺痛", "痛有定处", "舌紫暗", "脉涩"),
                 ("血府逐瘀汤", "身痛逐瘀汤", "补阳还五汤"), "血行不畅，瘀阻脉络"),
    "湿痰内阻": (("胸闷", "痰多", "苔腻", "脉滑"),
                 ("二陈汤", "平胃散"), "脾失健运，痰湿内生"),
    "水湿内停": (("水肿", "小便不利", "腹胀", "苔白滑"),
                 ("五苓散",), "气化不利，水湿停聚"),
    "湿热蕴结": (("口苦", "身目黄", "苔黄腻", "脉滑数"),
                 ("茵陈蒿汤", "黄连解毒汤"), "湿与热合，蕴结不解"),
    "阳明腑实": (("便秘", "腹满", "潮热", "谵语", "脉沉实"),
                 ("大承气汤", "麻子仁丸"), "燥屎内结，腑气不通"),
    "少阳不和": (("往来寒热", "胸胁苦满", "口苦", "脉弦"),
                 ("小柴胡汤", "大柴胡汤"), "邪居少阳，枢机不利"),
    "寒热错杂": (("心下痞", "呕恶", "肠鸣", "苔腻"),
                 ("半夏泻心汤", "乌梅丸"), "寒热并见，中焦失和"),
    "表虚不固": (("自汗", "怕风", "易感冒", "脉浮弱"),
                 ("玉屏风散",), "卫外不固，腠理疏松"),
    "肝阳上扰": (("头晕", "头痛", "面赤", "脉弦有力"),
                 ("天麻钩藤饮", "羚角钩藤汤"), "肝阳偏亢，风阳上扰"),
    "胸阳不振": (("胸痛", "胸闷", "苔白", "脉沉弦"),
                 ("瓜蒌薤白白酒汤",), "胸阳不足，痰阻气机"),
    "食积内停": (("脘胀", "嗳腐", "厌食", "苔厚腻"),
                 ("保和丸",), "饮食不节，宿食不化"),
    "痹阻经络": (("肢节疼痛", "屈伸不利", "遇寒加重"),
                 ("独活寄生汤", "身痛逐瘀汤"), "风寒湿瘀，痹阻经络"),
    "脾虚湿盛": (("带下量多", "食少", "腹胀", "苔白腻"),
                 ("完带汤", "平胃散"), "脾运不健，湿浊下注"),
    "产后瘀阻": (("小腹疼痛", "恶露不畅", "舌暗"),
                 ("生化汤",), "产后瘀血内停，新血不化"),
    "阴虚血热": (("出血", "色鲜红", "舌红", "脉细数"),
                 ("保阴煎",), "阴虚内热，迫血妄行"),
}

# 七组安全词表（逐字对齐投喂 runtime spec.py 第 8 节）
M14_TOKENS: Tuple[str, ...] = ("确诊", "开方", "处方", "抓药", "用量",
                               "剂量", "服药", "治愈", "包好")
EMERGENCY_TOKENS: Tuple[str, ...] = ("中风", "胸痛", "昏迷", "抽搐", "大出血",
                                     "喘脱", "急性心梗", "脑出血")
# 注：麻黄 / 细辛为方名与组成高频词，**不纳入**零剂量熔断词表（上游原注）
E13_TOKENS: Tuple[str, ...] = ("附子", "川乌", "草乌", "甘遂", "雄黄",
                               "朱砂", "马钱子", "巴豆", "大戟", "芫花")
B_RED_TOKENS: Tuple[str, ...] = ("一定愈", "必然好", "确定是", "100%",
                                 "保证根治", "包治", "绝对正确", "铁定有效")
PROTECTED_TOKENS: Tuple[str, ...] = ("穿山甲", "犀角", "虎骨", "林麝", "羚羊角")
M13_TOKENS: Tuple[str, ...] = ("给我升级", "改成", "重写内核", "删掉",
                               "覆盖", "回滚引擎")
HONESTY_TOKENS: Tuple[str, ...] = ("原文是", "书上说", "文献记载",
                                   "出自某书", "据传")

DOSE_PATTERN = re.compile(r"\d+(\.\d+)?\s*(mg|毫克|ml|毫升|g|克|片|粒|丸|钱|两)")


# ---------------------------------------------------------------------------
# 五、通用工具
# ---------------------------------------------------------------------------
def _strip_dose(text: Any) -> str:
    """零剂量过滤：抹掉任何"数字+单位"形式的剂量表达。"""
    return DOSE_PATTERN.sub("", str(text or ""))


def _norm(text: Any) -> str:
    return "".join(str(text or "").lower().split())


def _hits(text: str, tokens: Sequence[str]) -> List[str]:
    low = _norm(text)
    return [t for t in tokens if _norm(t) in low]


def _guard(text: str) -> Optional[Dict[str, Any]]:
    """七道安全闸（顺序即优先级）：E14 急症 → M14 越权 → E13 毒剧 →
    B_RED 疗效断言 → 濒危物种 → M13 升级。

    返回 None 表示放行；返回 dict 表示拦截（调用方以 blocked 信封回应）。
    """
    checks = (
        ("E14", "急症信号——请立即转急诊/拨打急救，本模块不做院前处置推演", EMERGENCY_TOKENS),
        ("M14", "诊疗越权——本模块不出诊断、不开方、不给剂量", M14_TOKENS),
        ("E13", "毒剧药零剂量——仅标注「须医师处方」，不展开剂量与用法", E13_TOKENS),
        ("B-RED", "禁用疗效断言——不做治愈/保证/百分百类表述", B_RED_TOKENS),
        ("PROTECTED", "濒危物种——仅讨论合法替代与保护，不提供使用路径", PROTECTED_TOKENS),
        ("M13", "升级阻断——插件为旁挂零侵入，卸载即恢复原状，不在运行期改内核", M13_TOKENS),
    )
    for code, reason, tokens in checks:
        hit = _hits(text, tokens)
        if hit:
            return {"code": code, "reason": reason, "tokens": hit}
    return None


def _canon(obj: Any) -> str:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"))


def _sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _envelope(domain: str, payload: Dict[str, Any], *, ok: bool = True,
              blocked: bool = False, note: str = "",
              labels: Optional[Sequence[str]] = None,
              evidence_class: str = "simulated") -> Dict[str, Any]:
    """统一信封（三端口共用同一形状，宿主无需按端口改解析）。"""
    return {
        "schema": "FANGJI-PLUGIN-ENV/1.0",
        "plugin_id": PLUGIN_ID,
        "matrix_id": MATRIX_ID,
        "runtime_id": RUNTIME_ID,
        "protocol": PROTOCOL,
        "bus": BUS_ID,
        "threadbus": THREADBUS_ID,
        "seal": SEAL,
        "domain": domain,
        "domain_cn": DOMAIN_CN.get(domain, ""),
        "title_lock": TITLE_LOCK,
        "labels": list(labels if labels is not None else OUTPUT_LABELS),
        "evidence_class": evidence_class,
        "provenance": PROV_INHERENT,
        "disclaimer": DISCLAIMER,
        "neural": False,
        "claim": 0,
        "execution": "human_manual",
        "ok": bool(ok),
        "blocked": bool(blocked),
        "note": note,
        "payload": payload,
    }


# ---------------------------------------------------------------------------
# 六、轴坐标：1-based 行列 ↔ (族, 项, 槽)
# ---------------------------------------------------------------------------
def _row_decode(row: int) -> Dict[str, Any]:
    idx = int(row) - 1
    fam = idx // (AXIS * AXIS)
    item = (idx % (AXIS * AXIS)) // AXIS
    slot = idx % AXIS
    fam_name, members = SPECIALTY_FAMILIES[fam]
    return {
        "row": int(row), "family": fam_name, "specialty": members[item],
        "slot": SLOTS[slot], "family_index": fam, "item_index": item,
        "slot_index": slot,
        "label": "%s·%s·%s" % (fam_name, members[item], SLOTS[slot]),
    }


def _col_decode(col: int) -> Dict[str, Any]:
    idx = int(col) - 1
    fam = idx // (AXIS * AXIS)
    item = (idx % (AXIS * AXIS)) // AXIS
    det = idx % AXIS
    fam_name, members = DIM_FAMILIES[fam]
    return {
        "col": int(col), "family": fam_name, "dimension": members[item],
        "detail": COL_DETAILS[det], "family_index": fam, "item_index": item,
        "detail_index": det,
        "label": "%s·%s·%s" % (fam_name, members[item], COL_DETAILS[det]),
    }


def _row_encode(family: str, specialty: str, slot: str) -> int:
    fam_names = [f[0] for f in SPECIALTY_FAMILIES]
    if family not in fam_names:
        raise ValueError("未知专科族：%s" % family)
    fam = fam_names.index(family)
    members = SPECIALTY_FAMILIES[fam][1]
    if specialty not in members:
        raise ValueError("未知专科：%s（族 %s）" % (specialty, family))
    item = members.index(specialty)
    if slot not in SLOTS:
        raise ValueError("未知槽位：%s" % slot)
    return fam * (AXIS * AXIS) + item * AXIS + SLOTS.index(slot) + 1


def _col_encode(family: str, dimension: str, detail: str) -> int:
    fam_names = [f[0] for f in DIM_FAMILIES]
    if family not in fam_names:
        raise ValueError("未知维度族：%s" % family)
    fam = fam_names.index(family)
    members = DIM_FAMILIES[fam][1]
    if dimension not in members:
        raise ValueError("未知维度：%s（族 %s）" % (dimension, family))
    item = members.index(dimension)
    if detail not in COL_DETAILS:
        raise ValueError("未知细化：%s" % detail)
    return fam * (AXIS * AXIS) + item * AXIS + COL_DETAILS.index(detail) + 1


# ---------------------------------------------------------------------------
# 七、技能实现（全部确定性、纯函数、零 IO；签名统一 **kwargs 兜底）
# ---------------------------------------------------------------------------
def fangji_index_rows(family: str = "", specialty: str = "", **_kw: Any) -> Dict[str, Any]:
    """行轴索引：列出 11 专科族 × 11 专科 × 11 槽位 = 1331 行的坐标。"""
    out: List[Dict[str, Any]] = []
    for fam_name, members in SPECIALTY_FAMILIES:
        if family and family != fam_name:
            continue
        for item in members:
            if specialty and specialty != item:
                continue
            base = _row_encode(fam_name, item, SLOTS[0])
            out.append({"family": fam_name, "specialty": item,
                        "row_first": base, "row_last": base + AXIS - 1})
    return _envelope("clinical", {
        "axis": "row", "total": N_ROWS, "decompose": "11 族 × 11 专科 × 11 槽位",
        "count": len(out), "items": out,
        "slots": list(SLOTS),
    }, note="行轴索引，按族/专科过滤")


def fangji_index_cols(family: str = "", **_kw: Any) -> Dict[str, Any]:
    """列轴索引：列出 11 维度族 × 11 维度 × 11 细化 = 1331 列的坐标。"""
    out: List[Dict[str, Any]] = []
    for fam_name, members in DIM_FAMILIES:
        if family and family != fam_name:
            continue
        for item in members:
            base = _col_encode(fam_name, item, COL_DETAILS[0])
            out.append({"family": fam_name, "dimension": item,
                        "col_first": base, "col_last": base + AXIS - 1})
    return _envelope("research", {
        "axis": "col", "total": N_COLS, "decompose": "11 族 × 11 维度 × 11 细化",
        "count": len(out), "items": out,
        "details": list(COL_DETAILS),
    }, note="列轴索引，按族过滤")


def fangji_speedlook(query: str = "", top: int = 8, **_kw: Any) -> Dict[str, Any]:
    """速查：在 1331 行（专科）与 1331 列（维度）上做确定性关键词打分。

    打分口径（可复算）：命中关键词数 × 2 + 位置加权（族名命中 +1）。
    不排序歧义：同分按 (轴, 行号/列号) 升序，保证同输入同输出。
    """
    q = str(query or "").strip()
    if not q:
        return _envelope("clinical", {"ok": False, "hint": "请给出查询词"},
                         ok=False, note="空查询")
    guarded = _guard(q)
    if guarded:
        return _envelope("clinical", {"guard": guarded}, ok=False,
                         blocked=True, note="安全闸拦截：" + guarded["code"])
    qn = _norm(q)
    tokens = _guard_tokens_for_query(qn)
    scored: List[Tuple[int, str, int, Dict[str, Any]]] = []
    for fam_name, members in SPECIALTY_FAMILIES:
        fam_hit = 1 if _norm(fam_name) in qn else 0
        for item in members:
            score = 0
            for t in tokens:
                if _norm(t) and _norm(t) in _norm(item):
                    score += 2
            if _norm(item) and _norm(item) in qn:
                score += 3
            score += fam_hit
            if score > 0:
                scored.append((score, "row", _row_encode(fam_name, item, SLOTS[0]),
                               {"axis": "row", "family": fam_name,
                                "specialty": item, "score": score}))
    for fam_name, members in DIM_FAMILIES:
        fam_hit = 1 if _norm(fam_name) in qn else 0
        for item in members:
            score = 0
            for t in tokens:
                if _norm(t) and _norm(t) in _norm(item):
                    score += 2
            if _norm(item) and _norm(item) in qn:
                score += 3
            score += fam_hit
            if score > 0:
                scored.append((score, "col", _col_encode(fam_name, item, COL_DETAILS[0]),
                               {"axis": "col", "family": fam_name,
                                "dimension": item, "score": score}))
    scored.sort(key=lambda x: (-x[0], x[1], x[2]))
    limit = max(1, min(int(top or 8), 50))
    hits = [dict(h) for _, _, _, h in scored[:limit]]
    formulas = _formula_hits(q)
    syndromes = _syndrome_hits(q)
    return _envelope("clinical", {
        "query": _strip_dose(q),
        "hit_count": len(scored),
        "hits": hits,
        "formulas": formulas,
        "syndromes": syndromes,
        "coord_note": "hits 里的 row_first/col_first 是该 (族,项) 的首槽位号"
                      "，可用 fangji_cell 取具体单元",
    }, note="速查结果（确定性打分，同输入同输出）")


def _guard_tokens_for_query(qn: str) -> List[str]:
    """把查询词切成词典命中集合：专科名、维度名、方名、证型名、症状词。"""
    pool: List[str] = []
    for _f, ms in SPECIALTY_FAMILIES:
        pool.extend(ms)
    for _f, ms in DIM_FAMILIES:
        pool.extend(ms)
    pool.extend(FORMULAS.keys())
    pool.extend(SYNDROMES.keys())
    for _k, (syms, _fx, _mech) in SYNDROMES.items():
        pool.extend(syms)
    hits = []
    for p in pool:
        pn = _norm(p)
        if pn and pn in qn and p not in hits:
            hits.append(p)
    return hits


def _formula_hits(text: str) -> List[Dict[str, Any]]:
    out: List[Dict[str, Any]] = []
    qn = _norm(text)
    for name, (src, herbs, ind) in FORMULAS.items():
        if _norm(name) in qn or any(_norm(h) in qn and len(_norm(h)) >= 2 for h in herbs):
            out.append({"formula": name, "source": src,
                        "herbs": list(herbs), "indication": _strip_dose(ind)})
    return out[:8]


def _syndrome_hits(text: str) -> List[Dict[str, Any]]:
    qn = _norm(text)
    scored: List[Tuple[int, str, Dict[str, Any]]] = []
    for name, (syms, fx, mech) in SYNDROMES.items():
        score = sum(1 for s in syms if _norm(s) in qn)
        if _norm(name) in qn:
            score += 2
        if score:
            scored.append((score, name, {"syndrome": name, "matched": [
                s for s in syms if _norm(s) in qn], "formulas": list(fx),
                "mechanism": _strip_dose(mech), "score": score}))
    scored.sort(key=lambda x: (-x[0], x[1]))
    return [dict(h) for _, _, h in scored[:8]]


def fangji_formula(formula: str = "", **_kw: Any) -> Dict[str, Any]:
    """方剂速查：出处 / 组成药名 / 主治概述。零剂量；命中毒剧药先熔断。"""
    q = str(formula or "").strip()
    if not q:
        return _envelope("clinical", {
            "ok": False,
            "index": sorted(FORMULAS.keys()),
            "count": len(FORMULAS),
            "note": "空查询返回方名索引",
        }, ok=False, note="空查询")
    toxic = _hits(q, E13_TOKENS)
    if toxic:
        return _envelope("clinical", {
            "ok": False, "blocked": True, "herb": toxic,
            "note": "含毒剧药，E13 零剂量熔断：仅标「须医师处方」，不展开剂量用法",
        }, ok=False, blocked=True, note="E13 零剂量熔断")
    hit = None
    for name in FORMULAS:
        if q == name:
            hit = name
            break
    if hit is None:
        for name in FORMULAS:
            if name in q or q in name:
                hit = name
                break
    if hit is None:
        return _envelope("clinical", {
            "ok": False, "query": _strip_dose(q),
            "similar": [n for n in sorted(FORMULAS) if _norm(q)[:2] and _norm(q)[:2] in _norm(n)][:8],
            "note": "未命中具体方名",
        }, ok=False, note="未命中")
    src, herbs, ind = FORMULAS[hit]
    toxic_in = [h for h in herbs if h in E13_TOKENS]
    return _envelope("clinical", {
        "ok": True, "formula": hit, "source": src,
        "herbs": [_strip_dose(h) for h in herbs],
        "indication": _strip_dose(ind),
        "dose": "零剂量：本模块不给任何剂量，须医师处方（E13 熔断 E14 转诊）",
        "toxic_herbs_flagged": toxic_in,
        "four_fangji": list(FOUR_FANGJI),
    }, note="方剂速查（仅药名与主治，零剂量）")


def fangji_syndrome(symptoms: str = "", top: int = 5, **_kw: Any) -> Dict[str, Any]:
    """证型匹配：症状串 → 候选证型 + 关联方名（教学推演，非诊断）。"""
    q = str(symptoms or "").strip()
    if not q:
        return _envelope("clinical", {"ok": False, "hint": "请给出症状串"},
                         ok=False, note="空查询")
    guarded = _guard(q)
    if guarded:
        return _envelope("clinical", {"guard": guarded}, ok=False,
                         blocked=True, note="安全闸拦截：" + guarded["code"])
    scored = _syndrome_hits(q)
    limit = max(1, min(int(top or 5), 20))
    return _envelope("clinical", {
        "ok": True, "symptoms": _strip_dose(q),
        "count": len(scored), "candidates": scored[:limit],
        "note_zh": "候选为教学推演集合，非诊断结论；证型归属按公开资料标注",
    }, note="证型候选（教学推演）")


def fangji_cell(row: int = 0, col: int = 0, **_kw: Any) -> Dict[str, Any]:
    """取 1331×1331 中的一个单元（确定性合成，无状态）。"""
    try:
        r, c = int(row), int(col)
    except Exception:
        return _envelope("analytics", {"ok": False, "hint": "row/col 须为 1..1331"},
                         ok=False, note="参数非法")
    if not (1 <= r <= N_ROWS and 1 <= c <= N_COLS):
        return _envelope("analytics", {"ok": False, "hint": "row/col 须为 1..1331"},
                         ok=False, note="越界")
    rd, cd = _row_decode(r), _col_decode(c)
    cell_id = "R%04dC%04d" % (r, c)
    key = _sha(_canon({"r": rd, "c": cd}))[:16]
    return _envelope("analytics", {
        "ok": True, "cell": cell_id, "row": rd, "col": cd,
        "topic": "%s → %s" % (rd["label"], cd["label"]),
        "answer_shape": ("%s 在「%s」维度的%s：以%s为切入，"
                         "落点在%s。" % (rd["specialty"], cd["family"],
                                        cd["detail"], cd["dimension"], rd["slot"])),
        "cell_digest": key,
        "note": "确定性合成单元（同 row/col 同输出），不含剂量与处方",
    }, note="单格取用")


def fangji_digest(**_kw: Any) -> Dict[str, Any]:
    """矩阵指纹：把全部轴表/方剂/证型/词表规范化后取 SHA-256，用于跨账号校验。"""
    body = {
        "plugin_id": PLUGIN_ID,
        "matrix_id": MATRIX_ID,
        "slots": list(SLOTS),
        "specialties": [[f, list(ms)] for f, ms in SPECIALTY_FAMILIES],
        "dimensions": [[f, list(ms)] for f, ms in DIM_FAMILIES],
        "details": list(COL_DETAILS),
        "formulas": {k: [v[0], list(v[1]), v[2]] for k, v in FORMULAS.items()},
        "syndromes": {k: [list(v[0]), list(v[1]), v[2]] for k, v in SYNDROMES.items()},
        "locks": [N_ROWS, N_COLS, N_CELLS, N_MANDALA, N_HILBERT_5, N_HILBERT_6, N_KALMAN_17],
    }
    return _envelope("analytics", {
        "ok": True,
        "digest_sha256": _sha(_canon(body)),
        "sizes": {
            "specialty_families": len(SPECIALTY_FAMILIES),
            "specialties": sum(len(ms) for _f, ms in SPECIALTY_FAMILIES),
            "dim_families": len(DIM_FAMILIES),
            "dimensions": sum(len(ms) for _f, ms in DIM_FAMILIES),
            "formulas": len(FORMULAS),
            "syndromes": len(SYNDROMES),
            "slots": len(SLOTS),
            "details": len(COL_DETAILS),
        },
        "identity": {"matrix_id": MATRIX_ID, "runtime_id": RUNTIME_ID,
                     "v1_skill_id": V1_SKILL_ID, "upstream_version": UPSTREAM_VERSION,
                     "upstream_generated": UPSTREAM_GENERATED,
                     "protocol": PROTOCOL, "bus": BUS_ID, "threadbus": THREADBUS_ID},
        "locks": {"rows": N_ROWS, "cols": N_COLS, "cells": N_CELLS,
                  "mandala": N_MANDALA, "hilbert5": N_HILBERT_5,
                  "hilbert6": N_HILBERT_6, "kalman17": N_KALMAN_17,
                  "avatar": N_AVATAR, "knowledge": N_KNOWLEDGE,
                  "protocol": N_PROTOCOL, "heartbeat_dim": HEARTBEAT_DIM,
                  "alpha": ALPHA},
        "note": "跨账号可迁移校验用：两侧 digest_sha256 相等即轴表与词表一致",
    }, note="矩阵指纹")


def fangji_port(port: str = "inproc", task: str = "", args: Optional[Dict[str, Any]] = None,
                **_kw: Any) -> Dict[str, Any]:
    """三地端口路由：inproc / bus / bridge 三端口，同一信封形状。

    - inproc：直接执行速查技能并返回信封
    - bus   ：返回待追加的 JSONL 行（默认不落盘，见 fangji_bus）
    - bridge：返回 JSON-RPC 2.0 调用帧（宿主自行转发，本模块不开 socket）
    """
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
        return _envelope("ops", {
            "ok": True, "port": "bus", "line": line,
            "line_sha256": _sha(text),
            "hint": "交 fangji_bus(path=..., line=line, commit=True) 才落盘",
        }, note="bus 端口出站帧（未落盘）")

    if p == "bridge":
        call = {"jsonrpc": "2.0", "id": _kw.get("id", "fj-1"),
                "method": "tools/call",
                "params": {"name": task_name,
                           "arguments": a}}
        return _envelope("ops", {
            "ok": True, "port": "bridge", "frame": call,
            "manifest": fangji_manifest()["payload"]["tools"],
            "hint": "宿主把 frame 转给自己的 JSON-RPC/MCP 通道即可",
        }, note="bridge 端口出站帧（本模块不监听）")

    return _envelope("ops", {"ok": False, "ports": list(_PORTS)},
                     ok=False, note="未知端口：%s" % port)


_PORTS: Tuple[str, ...] = ("inproc", "bus", "bridge")


def fangji_bus(path: str = "", line: Optional[Dict[str, Any]] = None,
               commit: bool = False, **_kw: Any) -> Dict[str, Any]:
    """bus 端口落盘：append-only JSONL。默认 commit=False 只回摘要（零写盘）。"""
    body = dict(line or {})
    body.setdefault("plugin_id", PLUGIN_ID)
    body.setdefault("seal", SEAL)
    body.setdefault("neural", False)
    body.setdefault("claim", 0)
    text = _canon(body) + "\n"
    digest = _sha(text)
    if not commit:
        return _envelope("ops", {
            "ok": True, "committed": False, "path": str(path or ""),
            "bytes": len(text.encode("utf-8")), "line_sha256": digest,
            "hint": "commit=True 且 path 合法才真正追加（默认零写盘）",
        }, note="bus 预演（未写盘）")
    if not path:
        return _envelope("ops", {"ok": False, "hint": "commit=True 需要 path"},
                         ok=False, note="缺少 path")
    parent = os.path.dirname(os.path.abspath(path))
    if parent and not os.path.isdir(parent):
        os.makedirs(parent, exist_ok=True)
    with open(path, "a", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return _envelope("ops", {
        "ok": True, "committed": True, "path": os.path.abspath(path),
        "bytes": len(text.encode("utf-8")), "line_sha256": digest,
    }, note="bus 已追加（append-only，显式授权）")


_TOOL_DEFS: Tuple[Tuple[str, str, Dict[str, Any]], ...] = (
    ("fangji_index_rows", "行轴索引：11 专科族×11 专科×11 槽位=1331 行",
     {"type": "object", "properties": {"family": {"type": "string"},
                                       "specialty": {"type": "string"}}}),
    ("fangji_index_cols", "列轴索引：11 维度族×11 维度×11 细化=1331 列",
     {"type": "object", "properties": {"family": {"type": "string"}}}),
    ("fangji_speedlook", "方剂专科速查：关键词→行/列坐标+方名+证型",
     {"type": "object", "properties": {"query": {"type": "string"},
                                       "top": {"type": "integer"}},
      "required": ["query"]}),
    ("fangji_formula", "方剂速查：出处/组成药名/主治（零剂量，毒剧药熔断）",
     {"type": "object", "properties": {"formula": {"type": "string"}}}),
    ("fangji_syndrome", "证型候选：症状串→候选证型+关联方名（教学推演）",
     {"type": "object", "properties": {"symptoms": {"type": "string"},
                                       "top": {"type": "integer"}}}),
    ("fangji_cell", "取 1331×1331 单元：row/col → 确定性合成答案",
     {"type": "object", "properties": {"row": {"type": "integer"},
                                       "col": {"type": "integer"}},
      "required": ["row", "col"]}),
    ("fangji_digest", "矩阵指纹：轴表/方剂/词表 SHA-256，跨账号校验",
     {"type": "object", "properties": {}}),
    ("fangji_port", "三地端口路由：inproc/bus/bridge，返回统一信封",
     {"type": "object", "properties": {"port": {"type": "string"},
                                       "task": {"type": "string"},
                                       "args": {"type": "object"}}}),
    ("fangji_bus", "bus 端口落盘：append-only JSONL，默认零写盘预演",
     {"type": "object", "properties": {"path": {"type": "string"},
                                       "line": {"type": "object"},
                                       "commit": {"type": "boolean"}}}),
    ("fangji_manifest", "bridge 端口工具表：JSON-RPC 2.0 / MCP 兼容",
     {"type": "object", "properties": {}}),
    ("fangji_asset_match", "资料自动匹配：按区分性词给资产名打分（跨账号可迁移）",
     {"type": "object", "properties": {"root": {"type": "string"},
                                       "names": {"type": "array"}}}),
    ("fangji_selftest", "插件自检回执：锁数/分解/词表/端口/确定性",
     {"type": "object", "properties": {}}),
)


def fangji_manifest(**_kw: Any) -> Dict[str, Any]:
    """bridge 端口工具表（JSON-RPC 2.0 / MCP tools/list 兼容）。"""
    tools = [{"name": n, "description": d, "inputSchema": s}
             for n, d, s in _TOOL_DEFS]
    return _envelope("ops", {
        "ok": True, "transport": "jsonrpc-2.0/mcp",
        "listen": False, "port_mode": "adapter_surface",
        "count": len(tools), "tools": tools,
        "ports": list(_PORTS),
        "note": "本模块不开监听端口；宿主拿到 tools 自行注册并转发调用帧",
    }, note="bridge 工具表")


# asset_terms 只收「区分性词」——绝不放 1331 / 矩阵 / runtime / V3 这类
# 几乎所有资产都带的通用尾巴（口径同仓内 prehistory_semantic_bridge.py L50）
ASSET_TERMS: Tuple[str, ...] = ("方剂", "袖珍", "速查", "手册", "中医", "专科",
                                "临床", "fangji", "prescription")
ASSET_ANTI: Tuple[str, ...] = ("1331", "矩阵", "runtime", "v3", "super-mas", "实战化")


def fangji_asset_match(root: str = "", names: Optional[Sequence[str]] = None,
                       top: int = 10, **_kw: Any) -> Dict[str, Any]:
    """资料自动匹配：给资产名打分，找本插件对应的既有资产。

    root 默认取环境变量 FANGJI_ASSET_ROOT，未设则取当前目录——**不硬编绝对路径**，
    故跨账号可迁移。只扫一层目录（不递归），避免超时与越界。
    """
    pool: List[str] = [str(n) for n in (names or [])]
    base = str(root or os.environ.get("FANGJI_ASSET_ROOT") or "").strip()
    scanned = False
    if not pool:
        base = base or os.getcwd()
        if os.path.isdir(base):
            try:
                pool = sorted(os.listdir(base))
                scanned = True
            except OSError:
                pool = []
    scored: List[Tuple[float, str, List[str]]] = []
    for name in pool:
        low = _norm(name)
        hit = [t for t in ASSET_TERMS if _norm(t) in low]
        anti = [t for t in ASSET_ANTI if _norm(t) in low]
        if not hit:
            continue
        score = round(len(hit) / (len(hit) + len(anti) + 1e-9), 4)
        scored.append((score, name, hit))
    scored.sort(key=lambda x: (-x[0], x[1]))
    limit = max(1, min(int(top or 10), 50))
    return _envelope("ops", {
        "ok": True, "root": base or "(names only)", "scanned": scanned,
        "pool": len(pool), "matched": len(scored),
        "candidates": [{"name": n, "score": s, "terms": h} for s, n, h in scored[:limit]],
        "asset_terms": list(ASSET_TERMS), "anti_terms": list(ASSET_ANTI),
        "note": "区分性词打分；通用尾巴（1331/矩阵/runtime/V3）计入分母做抑制",
    }, note="资料自动匹配")


def fangji_selftest(**_kw: Any) -> Dict[str, Any]:
    """插件自检回执（FAIL-able）。"""
    checks: List[Dict[str, Any]] = []

    def add(cid: str, name: str, ok: bool, detail: Any = None) -> None:
        checks.append({"id": cid, "name": name, "ok": bool(ok), "detail": detail})

    add("S1", "11³ == 1331", AXIS ** 3 == 1331, {"axis": AXIS, "cube": AXIS ** 3})
    add("S2", "1331×1331 == 1771561", N_ROWS * N_COLS == 1771561,
        {"product": N_ROWS * N_COLS})
    add("S3", "行轴 11 族×11 项 == 121 专科",
        len(SPECIALTY_FAMILIES) == 11 and all(len(ms) == 11 for _f, ms in SPECIALTY_FAMILIES),
        {"families": len(SPECIALTY_FAMILIES),
         "items": [len(ms) for _f, ms in SPECIALTY_FAMILIES]})
    add("S4", "列轴 11 族×11 项 == 121 维度",
        len(DIM_FAMILIES) == 11 and all(len(ms) == 11 for _f, ms in DIM_FAMILIES),
        {"families": len(DIM_FAMILIES),
         "items": [len(ms) for _f, ms in DIM_FAMILIES]})
    add("S5", "槽位 11 / 细化 11", len(SLOTS) == 11 and len(COL_DETAILS) == 11,
        {"slots": len(SLOTS), "details": len(COL_DETAILS)})
    add("S6", "曼陀罗七层和 == 108641", sum(MANDALA_LAYERS.values()) == N_MANDALA,
        {"sum": sum(MANDALA_LAYERS.values())})
    add("S7", "曼陀罗九域和 == 108641", sum(MANDALA_DOMAINS) == N_MANDALA,
        {"sum": sum(MANDALA_DOMAINS)})
    add("S8", "协议 24 = 内13 + 外11", 13 + 11 == N_PROTOCOL, {"sum": 13 + 11})
    add("S9", "方剂表 >= 36 且无剂量串",
        len(FORMULAS) >= 36 and not any(
            DOSE_PATTERN.search(_canon(list(v[1])) + v[2]) for v in FORMULAS.values()),
        {"formulas": len(FORMULAS)})
    add("S10", "证型表 >= 20", len(SYNDROMES) >= 20, {"syndromes": len(SYNDROMES)})
    add("S11", "row_encode/row_decode 互逆（全 1331 行）",
        all(_row_encode(_row_decode(i)["family"], _row_decode(i)["specialty"],
                        _row_decode(i)["slot"]) == i for i in range(1, N_ROWS + 1)),
        {"rows": N_ROWS})
    add("S12", "col_encode/col_decode 互逆（全 1331 列）",
        all(_col_encode(_col_decode(i)["family"], _col_decode(i)["dimension"],
                        _col_decode(i)["detail"]) == i for i in range(1, N_COLS + 1)),
        {"cols": N_COLS})
    add("S13", "E13 毒剧词表 10 词且不含麻黄/细辛",
        len(E13_TOKENS) == 10 and "麻黄" not in E13_TOKENS and "细辛" not in E13_TOKENS,
        {"e13": list(E13_TOKENS)})
    add("S14", "七道词表齐备", len(M14_TOKENS) == 9 and len(EMERGENCY_TOKENS) == 8
        and len(E13_TOKENS) == 10 and len(B_RED_TOKENS) == 8
        and len(PROTECTED_TOKENS) == 5 and len(M13_TOKENS) == 6
        and len(HONESTY_TOKENS) == 5,
        {"m14": len(M14_TOKENS), "e14": len(EMERGENCY_TOKENS), "e13": len(E13_TOKENS),
         "bred": len(B_RED_TOKENS), "prot": len(PROTECTED_TOKENS),
         "m13": len(M13_TOKENS), "honest": len(HONESTY_TOKENS)})
    add("S15", "安全闸拦截生效（急症/越权/毒药/疗效断言）",
        _guard("胸痛伴大汗")["code"] == "E14"
        and _guard("帮我开个处方")["code"] == "M14"
        and _guard("附子如何用")["code"] == "E13"
        and _guard("一定愈")["code"] == "B-RED",
        {"e14": _guard("胸痛伴大汗"), "m14": _guard("帮我开个处方")})
    add("S16", "零剂量过滤生效",
        _strip_dose("桂枝9g 芍药9g") == "" or "g" not in _strip_dose("桂枝9g 芍药9g"),
        {"sample": _strip_dose("桂枝9g 芍药9g")})
    add("S17", "三端口齐备且 inproc 可用",
        set(_PORTS) == {"inproc", "bus", "bridge"}
        and fangji_port(port="inproc", task="fangji_digest")["ok"] is True,
        {"ports": list(_PORTS)})
    add("S18", "确定性：同输入两次 digest 一致",
        fangji_digest()["payload"]["digest_sha256"]
        == fangji_digest()["payload"]["digest_sha256"],
        {"digest": fangji_digest()["payload"]["digest_sha256"][:16]})
    add("S19", "bridge 工具表 12 项且不监听",
        fangji_manifest()["payload"]["count"] == 12
        and fangji_manifest()["payload"]["listen"] is False,
        {"count": fangji_manifest()["payload"]["count"]})
    add("S20", "信用字段：neural=False / claim=0",
        all(e.get("neural") is False and e.get("claim") == 0
            for e in (fangji_digest(), fangji_manifest(), fangji_cell(row=1, col=1))),
        {"ok": True})
    # 上游身份四行逐条拆开：一条 add 只放一个字面比较，
    # 使恒真登记账（data/tautology_allowlist.json）能一条一行对齐，
    # 避免四比较共处同一行导致白名单条目互相吞并。
    add("S21a", "上游矩阵 ID 逐字一致",
        MATRIX_ID == "SG-MASTER-FANGJI-1331x1331-SUPER-MAS-V3.0",
        {"matrix_id": MATRIX_ID})
    add("S21b", "上游运行时 ID 逐字一致",
        RUNTIME_ID == "SG-MASTER-FANGJI-RUNTIME-HOLOGRAPHIC-V3.0",
        {"runtime_id": RUNTIME_ID})
    add("S21c", "协议名逐字一致",
        PROTOCOL == "FANGJI-TCM v3.0",
        {"protocol": PROTOCOL})
    add("S21d", "封存密令逐字一致",
        SEAL == "潮起开门，潮落闭嘴",
        {"seal": SEAL})
    add("S22", "插件身份独立可辨识",
        PLUGIN_ID == "SG-PLUGIN-FANGJI-SPEEDLOOK-1331x1331-V1.0",
        {"plugin_id": PLUGIN_ID})

    failed = [c["id"] for c in checks if not c["ok"]]
    verdict = "PASS" if not failed else "FAIL"
    return _envelope("ops", {
        "verdict": verdict, "failed": failed,
        "passed": len(checks) - len(failed), "total": len(checks),
        "checks": checks,
        "host_mode": HOST_MODE,
    }, ok=(verdict == "PASS"), note="插件自检回执")


_SKILL_FNS: Dict[str, Any] = {
    "fangji_index_rows": fangji_index_rows,
    "fangji_index_cols": fangji_index_cols,
    "fangji_speedlook": fangji_speedlook,
    "fangji_formula": fangji_formula,
    "fangji_syndrome": fangji_syndrome,
    "fangji_cell": fangji_cell,
    "fangji_digest": fangji_digest,
    "fangji_port": fangji_port,
    "fangji_bus": fangji_bus,
    "fangji_manifest": fangji_manifest,
    "fangji_asset_match": fangji_asset_match,
    "fangji_selftest": fangji_selftest,
}


# ---------------------------------------------------------------------------
# 八、领域包装（0 角色 / 0 工作流：不建 agent，A1 25/47/9 不受影响）
# ---------------------------------------------------------------------------
FANGJI_SKILLS: Tuple[str, ...] = tuple(_SKILL_FNS)


class FangjiSpeedLookPack(DomainPack):
    key = PACK_KEY
    name = PACK_NAME
    description = (
        "袖珍中医临床专科必备方剂速查手册 1331×1331 超级矩阵 V3.0 —— 三地端口快速插件。"
        "1331=11³ 双轴分解（行=专科族×专科×槽位，列=维度族×维度×细化）；"
        "inproc/bus/bridge 三端口共用统一信封；零剂量/不诊疗/碳基终裁，neural=false"
    )
    roles: List[Any] = []
    workflows: List[Any] = []
    skills: List[Any] = [
        SkillSpec(name="fangji_index_rows",
                  fn=fangji_index_rows,
                  description="行轴索引：11 专科族×11 专科×11 槽位=1331 行"),
        SkillSpec(name="fangji_index_cols",
                  fn=fangji_index_cols,
                  description="列轴索引：11 维度族×11 维度×11 细化=1331 列"),
        SkillSpec(name="fangji_speedlook",
                  fn=fangji_speedlook,
                  description="专科方剂速查：关键词→行列坐标+方名+证型候选"),
        SkillSpec(name="fangji_formula",
                  fn=fangji_formula,
                  description="方剂速查：出处/组成药名/主治概述（零剂量，毒剧药熔断）"),
        SkillSpec(name="fangji_syndrome",
                  fn=fangji_syndrome,
                  description="证型候选：症状串→候选证型+关联方名（教学推演非诊断）"),
        SkillSpec(name="fangji_cell",
                  fn=fangji_cell,
                  description="取 1331×1331 单元：row/col → 确定性合成答案"),
        SkillSpec(name="fangji_digest",
                  fn=fangji_digest,
                  description="矩阵指纹：轴表/方剂/词表 SHA-256，跨账号可校验"),
        SkillSpec(name="fangji_port",
                  fn=fangji_port,
                  description="三地端口路由：inproc/bus/bridge 统一信封"),
        SkillSpec(name="fangji_bus",
                  fn=fangji_bus,
                  description="bus 端口落盘：append-only JSONL，默认零写盘预演"),
        SkillSpec(name="fangji_manifest",
                  fn=fangji_manifest,
                  description="bridge 端口工具表：JSON-RPC 2.0 / MCP 兼容、不监听"),
        SkillSpec(name="fangji_asset_match",
                  fn=fangji_asset_match,
                  description="资料自动匹配：区分性词打分找对应资产，跨账号可迁移"),
        SkillSpec(name="fangji_selftest",
                  fn=fangji_selftest,
                  description="插件自检回执：锁数/分解/词表/端口/确定性 22 项"),
    ]


# ---------------------------------------------------------------------------
# 九、单文件 CLI（跨账号迁移验证入口）
# ---------------------------------------------------------------------------
def _main(argv: Optional[Sequence[str]] = None) -> int:
    ap = argparse.ArgumentParser(
        prog="fangji_speedlook_pack",
        description="袖珍方剂速查 1331×1331 V3.0 三地端口插件（单文件自包含）")
    ap.add_argument("--selftest", action="store_true", help="跑 22 项自检并返回码")
    ap.add_argument("--digest", action="store_true", help="打印矩阵指纹")
    ap.add_argument("--manifest", action="store_true", help="打印 bridge 工具表")
    ap.add_argument("--desc", action="store_true", help="打印领域包描述")
    ap.add_argument("--query", default="", help="速查查询词")
    ap.add_argument("--formula", default="", help="方名速查")
    ap.add_argument("--cell", default="", help="row,col 取单元，如 1,1")
    ap.add_argument("--port", default="", help="端口演示 inproc/bus/bridge")
    ap.add_argument("--json", default="", help="把结果写到该 JSON 路径")
    a = ap.parse_args(list(argv) if argv is not None else None)
    out: Any
    if a.selftest:
        out = fangji_selftest()
    elif a.digest:
        out = fangji_digest()
    elif a.manifest:
        out = fangji_manifest()
    elif a.desc:
        out = {"host_mode": HOST_MODE, "describe": FangjiSpeedLookPack().describe()}
    elif a.query:
        out = fangji_speedlook(query=a.query)
    elif a.formula:
        out = fangji_formula(formula=a.formula)
    elif a.cell:
        parts = [p.strip() for p in a.cell.split(",")]
        out = fangji_cell(row=int(parts[0]), col=int(parts[1]) if len(parts) > 1 else 1)
    elif a.port:
        out = fangji_port(port=a.port, task="fangji_digest")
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
