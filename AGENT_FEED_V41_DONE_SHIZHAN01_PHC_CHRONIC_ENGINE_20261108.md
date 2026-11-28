# AGENT_FEED_V41 — 实战1号：公共卫生慢病管理智能引擎（phc_chronic_engine）
# 封口密语：潮起开门，潮落闭嘴
# 生成：2026-11-08 ｜ 生成方：WorkBuddy 技术执行总监（神灯愿望编译+四人组五步协议）
# 执行方：豆包程序员突击队 ｜ 接收仓：holoaeon
# 执行前提：V40+V40.1 已执行（实时 HEAD=04f09a1，DOC 0.9.34）；本包执行后 → 0.9.35

---

## 0. 封口校验

密钥：潮起开门，潮落闭嘴。执行前先读本行，读不到即拒收。

## 1. 诉求与神灯编译（V29 magic_lamp 实跑记录，非虚构）

- **goal**：B 端社区卫生院级（统辖人口约 3 万）自动化慢病管理智能引擎适配模块。
- **投喂源**：居民慢病管理公卫口径（A 类 3 病种=高血压/2型糖尿病/慢阻肺病；国卫基层发〔2025〕7号/15号、国卫办基层函〔2025〕439号）+ 六大系统人类疾病图谱（神经/心脑血管/内分泌/免疫/恶性肿瘤/骨伤）。
- **神灯实跑**：requirements 15 项 → 三链触发（mobius_vortex 回流 / klein_projection 投影 / holo_forge 熔炼）；EphemeralFirstTester probe_ok=True；state=needs_search → 缺口出搜索规格，**联网委托总监/豆包侧，模块本体零网络**。
- **工程约束（愿望约束项全收）**：本地小模型能跑（纯规则零推理）/ 基线+网络同步双存档空间 / 机构端并行端口≤10 / 三级等保 / 多模态投喂 / MDT 会诊 / 危险度打分 / 中西医全链路指导 / 技能自动匹配。

## 2. 四人组五步协议裁决

- **道（P4 持衡）**：公卫投喂本质=确定性规则（病种包/频次/时限/考核），与"每数字可复算"全息同构。医学红线（处置权分离·医学版）：引擎只做**打分+路由+调度+存档**，零自动诊断、零处方生成，决策权归执业医师。多模态影像=**指针纪律**：只存 SHA256+结构化自述，零像素处理（本地小模型可跑的诚实实现），判读委托人工/外部技能。
- **法（链位）**：领域编排环**第十一环·公共卫生域**——academic_gate（第十环）之后。模块 `phc_chronic_engine`，upstream=academic_gate/doc_anatomy/shengui_gate/magic_lamp。
- **术（P3）**：九件套=DISEASE_REGISTRY（A/B/C/D 四级）+ SIX_SYSTEM_ATLAS（六系统图谱）+ FeedEnvelope（7 模态信封+SHA 指针+双存档）+ risk_score（12 条规则 R01-R12 逐条引用可复算）+ MdtConvene（科室/技能路由+意见槽留白）+ FollowupScheduler（≥4次/年·2周复访·转诊2周追踪回流）+ PortPool（≤10 槽）+ MLPS3（等保三级检查表+审计 SHA 链）+ CapacityPlanner（3 万人口容量估算）。
- **器（P2）**：纯标准库（hashlib/json/time），实验田实测 **25/25 OK**。
- **升维（P1）**：随访→转诊→2周追踪回流 = mobius_vortex 状态回流的医学域复现；与医学母版同源 → 记 **LIN-E01 延伸（同源认亲）**，不混记 SAME_AS。

## 3. 交付物（模块级，不加扩展包）

| 文件 | 动作 |
|---|---|
| `holoaeon/phc_chronic_engine.py` | 新增（§4 原样） |
| `tests/test_phc_chronic_engine.py` | 新增（§5 原样，25 条测试） |
| `README.md` 能力清单处 | 追加一行 phc_chronic_engine（第十一环·实战1号） |
| `DOC_VERSION` | 0.9.34 → **0.9.35** |

## 4. 模块完整代码 `holoaeon/phc_chronic_engine.py`

```python
# -*- coding: utf-8 -*-
"""phc_chronic_engine — 公共卫生慢病管理智能引擎（V41 实战1号）
D-11 链位：领域编排环（第十一环·公共卫生域）——academic_gate（第十环）之后。
源蒸馏：国家基本公共卫生服务规范 + 国卫基层发〔2025〕7号/15号 + 国卫办基层函
〔2025〕439号口径的居民慢病管理范围（A类3病种：高血压/2型糖尿病/慢阻肺病），
结合六大系统人类疾病图谱（神经/心脑血管/内分泌/免疫/恶性肿瘤/骨伤）。
神灯编译（V29 magic_lamp 实跑）：goal=B端社区卫生院级3万人口慢病引擎；
三链已触发（mobius回流=随访闭环 / klein投影=危险度打分 / holo_forge熔炼=MDT）；
state=needs_search——缺口出搜索规格，联网委托总监/豆包侧，本模块零网络。
P4 医学裁决（处置权分离·医学版）：引擎只做规则化打分+路由+调度+存档，
诊断决策权与处方权归执业医师；零自动诊断、零处方生成。
指针纪律（多模态）：舌象/耳象/目象/脉象等影像与波形只存 SHA256 指针+
结构化自述字段，零像素处理、零模型推理依赖（本地小模型可跑=纯规则 O(n)）；
判读委托人工或外部技能，回填走结构化字段。
全息对位：随访→转诊→2周追踪回流 = mobius_vortex 状态回流的医学域复现；
与医学母版同源（LIN-E01 延伸·同源认亲），不混记 SAME_AS。
工程约束：三级等保检查表（MLPS3，审计日志 append-only+SHA链）；机构端并行
端口池≤10；双存档空间（基线疾病分析 archive_baseline + 网络同步 archive_sync）。
零依赖纯标准库。封口密语：潮起开门，潮落闭嘴。
"""
import hashlib
import json
import time

SEAL = "潮起开门，潮落闭嘴"

CHAIN_POSITION = {
    "ring": 11,
    "name": "公共卫生域编排（慢病管理智能引擎·实战1号）",
    "upstream": ("academic_gate", "doc_anatomy", "shengui_gate", "magic_lamp"),
    "role": "病种登记册+多模态信封+危险度打分+MDT路由+随访调度+端口池+等保三级",
    "ethics_note": "处置权分离·医学版：零自动诊断零处方，决策权归执业医师",
    "lineage_note": "LIN-E01延伸：随访回流闭环与医学母版同源认亲，不计SAME_AS",
    "disposition_note": "影像判读=指针+委托；引擎零像素零推理",
}

# ── 病种登记册（公卫口径四级分级，确定性） ──────────────────────────
# A类=国家统一免费包（国卫基层发〔2025〕7号口径）；B类=同属公卫捆绑；
# C类=地方扩围/签约包（六大系统图谱落位于此）；D类=专病协同不纳入公卫包。
DISEASE_REGISTRY = {
    "A": {
        "hypertension": {"cn": "原发性高血压", "target": "35+常住确诊",
                         "followup_per_year": 4, "exam_per_year": 1,
                         "free": True},
        "t2dm": {"cn": "2型糖尿病", "target": "35+常住确诊(不含1型)",
                 "followup_per_year": 4, "exam_per_year": 1,
                 "free": True, "extra": "空腹血糖4次/年+足背动脉搏动"},
        "copd": {"cn": "慢阻肺病", "target": "35+常住确诊(2024新增)",
                 "followup_per_year": 4, "exam_per_year": 1,
                 "free": True, "extra": "氧饱和度+有条件1次肺功能"},
    },
    "B": {"elderly": "65岁及以上老年人健康管理(年检1次,2025加DR+糖化血红蛋白)",
          "severe_mental": "严重精神障碍患者管理(独立项目单独考核)",
          "tuberculosis": "肺结核患者健康管理(独立项目)",
          "tcm_health": "中医药健康管理(治未病融入慢病全流程)"},
    "C": {"地方扩围/签约服务包，须注明经费来源与服务边界": True},
    "D": {"专病协同(上级医院管理,基层接续随访)": True},
}

# 六大系统人类疾病图谱：系统→代表病种(默认C类)→路由科室→匹配技能名
SIX_SYSTEM_ATLAS = {
    "nervous": {"cn": "神经系统慢病",
                "diseases": ("脑卒中后遗症", "帕金森病", "癫痫", "认知障碍"),
                "dept": "神经内科", "skills": ("rehab_fusion", "shengui_gate")},
    "cardio_cerebro": {"cn": "心脑血管系统慢病",
                       "diseases": ("冠心病", "心力衰竭", "心梗后康复"),
                       "dept": "心血管内科",
                       "skills": ("rehab_fusion", "risk_engine")},
    "endocrine": {"cn": "内分泌系统慢病",
                  "diseases": ("高脂血症", "肥胖/超重", "痛风", "骨质疏松"),
                  "dept": "内分泌科",
                  "skills": ("weight_lifestyle", "tcm_health")},
    "immune": {"cn": "免疫系统慢病",
               "diseases": ("哮喘", "类风湿关节炎", "系统性红斑狼疮"),
               "dept": "风湿免疫科", "skills": ("rehab_fusion",)},
    "malignancy": {"cn": "恶性肿瘤慢病",
                   "diseases": ("肿瘤康复期", "癌痛管理", "安宁疗护"),
                   "dept": "肿瘤科", "skills": ("rehab_fusion", "tcm_health")},
    "ortho": {"cn": "骨伤慢病",
              "diseases": ("颈椎病", "腰椎间盘突出", "骨关节炎", "骨折康复期"),
              "dept": "骨科/康复科",
              "skills": ("rehab_fusion", "tcm_meridian")},
}

# ── 多模态信封（7 模态；影像类=SHA256指针+结构化自述，零像素） ────────
MODALITIES = {
    "lab_report": {"kind": "text", "cn": "实验室检查"},
    "physical_exam": {"kind": "text", "cn": "体检结果"},
    "imaging_report": {"kind": "text", "cn": "检查报告"},
    "pulse": {"kind": "wave_or_text", "cn": "脉象评估",
              "note": "波形数据存SHA指针；判读文字走structured字段"},
    "tongue_photo": {"kind": "image", "cn": "舌象照片",
                     "note": "只存SHA256+拍摄条件元数据；判读委托"},
    "ear_photo": {"kind": "image", "cn": "耳朵照片",
                  "note": "只存SHA256+拍摄条件元数据；判读委托"},
    "eye_photo": {"kind": "image", "cn": "眼睛照片",
                  "note": "只存SHA256+拍摄条件元数据；判读委托"},
}
_IMAGE_MODALITIES = ("tongue_photo", "ear_photo", "eye_photo")

# 双存档空间（机构端本地目录约定；引擎只管命名与登记）
ARCHIVE_DIRS = {
    "baseline": "archive_baseline/",   # 基线疾病分析存档
    "sync": "archive_sync/",           # 网络同步资源存档(对外同步前SHA校验)
}

# 机构端并行端口池上限（三级等保边界控制口径）
PORT_POOL_LIMIT = 10


class FeedEnvelope:
    """多模态投喂信封：schema 校验 + SHA256 指针登记。零像素落盘由调用方执行，
    引擎只产出指针与登记条目（指针纪律）。"""

    @classmethod
    def create(cls, modality, payload_bytes, structured=None, patient_id=""):
        if modality not in MODALITIES:
            return {"ok": False, "error": "unknown modality", "seal": SEAL}
        kind = MODALITIES[modality]["kind"]
        if kind == "image" and modality in _IMAGE_MODALITIES:
            if structured is None:
                return {"ok": False, "error": "影像模态必须附结构化自述字段"
                        "（判读委托前的最小信息集）", "seal": SEAL}
        digest = hashlib.sha256(payload_bytes).hexdigest()
        archive = ARCHIVE_DIRS["baseline"] if kind == "text" \
            else ARCHIVE_DIRS["baseline"]
        entry = {"ok": True, "modality": modality, "kind": kind,
                 "patient_id": patient_id, "sha256": digest,
                 "archive": archive, "structured": structured or {},
                 "ts": time.strftime("%Y-%m-%dT%H:%M:%S"), "seal": SEAL}
        return entry

    @classmethod
    def sync_manifest(cls, entries):
        """网络同步清单：每条带 SHA，同步侧校验后入 archive_sync。"""
        return {"archive": ARCHIVE_DIRS["sync"],
                "items": [{"modality": e["modality"], "sha256": e["sha256"]}
                          for e in entries], "seal": SEAL}


# ── 危险度打分（每分带规则引用ID，可复算——每数字可复算纪律） ─────────
# 输入 profile 键（全部可选，缺省=0 分贡献）：
#   sbp/dbp 收缩压/舒张压 mmHg；fpg 空腹血糖 mmol/L；smoker 吸烟(bool)；
#   bmi；target_damage 靶器官损害(bool)；acute_event 急性事件(bool)；
#   comorbid_n 共病数；age。输出临床+亚临床分与 I-IV 级。
RISK_RULES = {
    "R01": ("sbp>=180 或 dbp>=110", 30, "3级血压→高危"),
    "R02": ("160<=sbp<180 或 100<=dbp<110", 20, "2级血压"),
    "R03": ("140<=sbp<160 或 90<=dbp<100", 10, "1级血压"),
    "R04": ("fpg>=11.1", 25, "血糖控制差"),
    "R05": ("7.0<=fpg<11.1", 12, "血糖偏高"),
    "R06": ("6.1<=fpg<7.0", 6, "空腹血糖受损(亚临床)"),
    "R07": ("target_damage", 25, "靶器官损害"),
    "R08": ("acute_event", 30, "急性事件→立即转诊"),
    "R09": ("smoker", 8, "吸烟(亚临床)"),
    "R10": ("bmi>=28", 8, "肥胖(亚临床)"),
    "R11": ("comorbid_n>=2", 10, "多病共管加成"),
    "R12": ("age>=65", 5, "高龄"),
}
GRADES = ((70, "IV级·红·危急转诊"), (50, "III级·橙·强化干预"),
          (30, "II级·黄·加强随访"), (0, "I级·绿·常规管理"))


def risk_score(profile):
    """确定性打分：命中规则逐条列引用ID；分=Σ贡献，级=阈值表。可复算。"""
    sbp = profile.get("sbp", 0)
    dbp = profile.get("dbp", 0)
    fpg = profile.get("fpg", 0)
    hits = []
    if sbp >= 180 or dbp >= 110:
        hits.append("R01")
    elif 160 <= sbp < 180 or 100 <= dbp < 110:
        hits.append("R02")
    elif 140 <= sbp < 160 or 90 <= dbp < 100:
        hits.append("R03")
    if fpg >= 11.1:
        hits.append("R04")
    elif 7.0 <= fpg < 11.1:
        hits.append("R05")
    elif 6.1 <= fpg < 7.0:
        hits.append("R06")
    if profile.get("target_damage"):
        hits.append("R07")
    if profile.get("acute_event"):
        hits.append("R08")
    if profile.get("smoker"):
        hits.append("R09")
    if profile.get("bmi", 0) >= 28:
        hits.append("R10")
    if profile.get("comorbid_n", 0) >= 2:
        hits.append("R11")
    if profile.get("age", 0) >= 65:
        hits.append("R12")
    total = sum(RISK_RULES[h][1] for h in hits)
    if "R08" in hits:  # 急性事件直通红档：立即转诊，不被分数稀释
        grade = GRADES[0][1]
    else:
        grade = next(g for th, g in GRADES if total >= th)
    return {"ok": True, "score": total, "grade": grade,
            "rule_refs": hits, "reproducible": True,
            "disclaimer": "规则化分层仅辅助分级，诊断决策权归执业医师",
            "seal": SEAL}


class MdtConvene:
    """多学科综合会诊编排：按信封模态+登记病种路由科室/技能；
    会诊单只出意见槽，结论留白给医师（处置权分离）。"""

    DEPT_BY_MODALITY = {"eye_photo": "眼科", "ear_photo": "耳鼻喉科",
                        "tongue_photo": "中医科", "pulse": "中医科"}

    @classmethod
    def convene(cls, entries, diseases):
        depts, skills = set(), set()
        for e in entries:
            d = cls.DEPT_BY_MODALITY.get(e.get("modality"))
            if d:
                depts.add(d)
        for code in diseases:
            for sys_ in SIX_SYSTEM_ATLAS.values():
                if code in sys_["diseases"]:
                    depts.add(sys_["dept"])
                    skills.update(sys_["skills"])
        if "hypertension" in diseases:
            depts.add("心血管内科")
        if "t2dm" in diseases:
            depts.add("内分泌科")
        if "copd" in diseases:
            depts.add("呼吸内科")
        return {"ok": True, "depts": sorted(depts),
                "skills": sorted(skills),
                "opinion_slots": {d: "" for d in sorted(depts)},
                "decision": "执业医师终审（本引擎不出诊断结论）", "seal": SEAL}


class FollowupScheduler:
    """随访调度（公卫规范确定性规则）：A类≥4次/年；控制不满意→2周内复访；
    危急→转诊+2周内追踪回流（mobius 医学域复现）。"""

    @classmethod
    def plan(cls, disease, control="satisfied", acute=False, done_this_year=0):
        reg = DISEASE_REGISTRY["A"].get(disease)
        if not reg:
            return {"ok": False, "error": "非A类病种走 C/D 类协议", "seal": SEAL}
        need = reg["followup_per_year"]
        remaining = max(0, need - done_this_year)
        if acute:
            action = "立即转诊上级医院，2周内追踪转诊结果（回流登记）"
        elif control == "unsatisfied":
            action = "2周内再次随访（复访），连续2次不满意建议转诊"
        else:
            action = "常规随访"
        return {"ok": True, "disease": reg["cn"], "required_per_year": need,
                "remaining": remaining, "action": action,
                "reflux_note": "转诊→回基层接续随访=mobius回流(LIN-E01)",
                "seal": SEAL}


class PortPool:
    """机构端并行端口池：≤10 槽位，确定性分配/释放（等保边界）。"""

    def __init__(self, limit=PORT_POOL_LIMIT):
        self.limit = limit
        self.used = {}

    def acquire(self, task_id):
        if task_id in self.used:
            return {"ok": False, "error": "task already holds a port",
                    "seal": SEAL}
        if len(self.used) >= self.limit:
            return {"ok": False, "error": "port pool exhausted (limit=%d)"
                    % self.limit, "seal": SEAL}
        port = 9000 + len(self.used)
        self.used[task_id] = port
        return {"ok": True, "port": port, "used": len(self.used),
                "limit": self.limit, "seal": SEAL}

    def release(self, task_id):
        return {"ok": self.used.pop(task_id, None) is not None, "seal": SEAL}


class MLPS3:
    """三级等保要求检查表（本地安全能力映射，report-only）。"""

    CHECKLIST = {
        "身份鉴别": "口令复杂度+失败锁定（对接机构统一认证）",
        "访问控制": "RBAC：Editor/Viewer 最小权限（与既有测试账号约定同构）",
        "安全审计": "append-only 审计日志+SHA256 链（篡改可发现）",
        "数据完整性": "存档 SHA256 指针校验（FeedEnvelope）",
        "数据保密性": "静态加密由部署层负责（引擎留接口，密钥不出引擎）",
        "备份恢复": "archive_sync 网络同步清单+SHA 校验后入档",
        "边界防护": "端口池≤10+白名单，零未授权出站（模块零网络）",
    }

    @classmethod
    def audit(cls, audit_log):
        """审计链完整性校验：log=[(event, sha_of_prev_entry+event)]。"""
        prev = ""
        for i, (event, digest) in enumerate(audit_log):
            expect = hashlib.sha256((prev + event).encode("utf-8")).hexdigest()
            if digest != expect:
                return {"ok": False, "broken_at": i, "seal": SEAL}
            prev = digest
        return {"ok": True, "entries": len(audit_log), "seal": SEAL}

    @classmethod
    def chain_entry(cls, event, prev_digest=""):
        return hashlib.sha256((prev_digest + event).encode("utf-8")).hexdigest()


class CapacityPlanner:
    """3万人口辖区容量估算（参数可调，确定性公式；流行率为缺省文献口径，
    部署时应以本地建档实际数替换）。"""

    DEFAULTS = {"population": 30000, "adult35_ratio": 0.55,
                "htn_prev": 0.25, "t2dm_prev": 0.10, "copd_prev": 0.03}

    @classmethod
    def estimate(cls, **overrides):
        p = dict(cls.DEFAULTS, **overrides)
        adults = int(p["population"] * p["adult35_ratio"])
        patients = {k: int(adults * p[k + "_prev"] if k != "t2dm"
                           else adults * p["t2dm_prev"])
                    for k in ("htn", "t2dm", "copd")}
        # 每病种年随访量 = 患者数×4；年体检量 = 患者数×1
        visits = sum(v * 4 for v in patients.values())
        return {"ok": True, "adults_35plus": adults,
                "patients": patients,
                "followup_visits_per_year": visits,
                "exams_per_year": sum(patients.values()),
                "port_pool": PORT_POOL_LIMIT,
                "note": "估算口径：部署时以本地建档实际数替换流行率参数",
                "seal": SEAL}


def audit():
    """总闸（与链条惯例同构）：引擎整体状态快照，report-only。"""
    return {"seal": SEAL, "ring": CHAIN_POSITION["ring"],
            "a_diseases": sorted(DISEASE_REGISTRY["A"]),
            "systems": sorted(SIX_SYSTEM_ATLAS),
            "modalities": sorted(MODALITIES),
            "port_limit": PORT_POOL_LIMIT,
            "mlps_items": sorted(MLPS3.CHECKLIST),
            "zero_network": True, "zero_diagnosis": True}

```

## 5. 测试完整代码 `tests/test_phc_chronic_engine.py`

```python
# -*- coding: utf-8 -*-
"""V41 实战1号 公共卫生慢病管理智能引擎测试。零依赖，确定性断言。"""
import unittest

from holoaeon import phc_chronic_engine as pe


class TestPhcChronicEngine(unittest.TestCase):
    def test_chain_ring11(self):
        self.assertEqual(pe.CHAIN_POSITION["ring"], 11)
        self.assertIn("公共卫生", pe.CHAIN_POSITION["name"])

    def test_seal(self):
        self.assertEqual(pe.SEAL, "潮起开门，潮落闭嘴")

    def test_a_class_three_diseases(self):
        a = pe.DISEASE_REGISTRY["A"]
        self.assertEqual(set(a), {"hypertension", "t2dm", "copd"})
        for d in a.values():
            self.assertGreaterEqual(d["followup_per_year"], 4)
            self.assertTrue(d["free"])

    def test_six_systems(self):
        self.assertEqual(len(pe.SIX_SYSTEM_ATLAS), 6)
        for key in ("nervous", "cardio_cerebro", "endocrine", "immune",
                    "malignancy", "ortho"):
            self.assertIn(key, pe.SIX_SYSTEM_ATLAS)

    def test_seven_modalities(self):
        self.assertEqual(len(pe.MODALITIES), 7)
        for m in ("tongue_photo", "ear_photo", "eye_photo"):
            self.assertEqual(pe.MODALITIES[m]["kind"], "image")

    def test_envelope_image_needs_structured(self):
        r = pe.FeedEnvelope.create("tongue_photo", b"img",
                                   structured=None, patient_id="p1")
        self.assertFalse(r["ok"])

    def test_envelope_image_with_structured(self):
        r = pe.FeedEnvelope.create("tongue_photo", b"img-bytes",
                                   structured={"自述": "淡红舌薄白苔"},
                                   patient_id="p1")
        self.assertTrue(r["ok"])
        self.assertEqual(len(r["sha256"]), 64)
        self.assertNotIn("img-bytes", str(r))  # 零像素：字节不落引擎态

    def test_envelope_unknown_modality(self):
        self.assertFalse(pe.FeedEnvelope.create("mri", b"x")["ok"])

    def test_sync_manifest(self):
        e = pe.FeedEnvelope.create("lab_report", b"glu 7.8",
                                   patient_id="p2")
        m = pe.FeedEnvelope.sync_manifest([e])
        self.assertEqual(m["archive"], pe.ARCHIVE_DIRS["sync"])
        self.assertEqual(m["items"][0]["sha256"], e["sha256"])

    def test_risk_high_grade_iv(self):
        r = pe.risk_score({"sbp": 185, "acute_event": True})
        self.assertGreaterEqual(r["score"], 60)
        self.assertIn("IV级", r["grade"])  # 急性事件直通红档
        self.assertIn("R01", r["rule_refs"])
        self.assertIn("R08", r["rule_refs"])

    def test_risk_grade_iv_by_score_alone(self):
        r = pe.risk_score({"sbp": 185, "target_damage": True,
                           "comorbid_n": 2, "smoker": True})
        self.assertGreaterEqual(r["score"], 70)
        self.assertIn("IV级", r["grade"])

    def test_risk_subclinical_only(self):
        r = pe.risk_score({"fpg": 6.5, "smoker": True, "bmi": 29})
        self.assertEqual(r["score"], 6 + 8 + 8)
        self.assertIn("I级", r["grade"])

    def test_risk_clean(self):
        r = pe.risk_score({"sbp": 118, "fpg": 5.2, "age": 40})
        self.assertEqual(r["score"], 0)
        self.assertIn("I级", r["grade"])
        self.assertEqual(r["rule_refs"], [])

    def test_risk_disclaimer(self):
        r = pe.risk_score({})
        self.assertIn("执业医师", r["disclaimer"])

    def test_mdt_routes_by_modality_and_disease(self):
        e1 = pe.FeedEnvelope.create("eye_photo", b"i", structured={"s": 1})
        e2 = pe.FeedEnvelope.create("pulse", b"w", structured={"s": 1})
        r = pe.MdtConvene.convene([e1, e2], ["hypertension", "脑卒中后遗症"])
        self.assertIn("眼科", r["depts"])
        self.assertIn("中医科", r["depts"])
        self.assertIn("心血管内科", r["depts"])
        self.assertIn("神经内科", r["depts"])
        self.assertIn("rehab_fusion", r["skills"])
        self.assertIn("执业医师终审", r["decision"])

    def test_mdt_empty_opinion_slots(self):
        e = pe.FeedEnvelope.create("lab_report", b"x")
        r = pe.MdtConvene.convene([e], ["t2dm"])
        self.assertEqual(r["opinion_slots"]["内分泌科"], "")

    def test_followup_normal(self):
        r = pe.FollowupScheduler.plan("hypertension", done_this_year=1)
        self.assertEqual(r["remaining"], 3)
        self.assertIn("常规随访", r["action"])

    def test_followup_unsatisfied_two_weeks(self):
        r = pe.FollowupScheduler.plan("t2dm", control="unsatisfied")
        self.assertIn("2周内再次随访", r["action"])

    def test_followup_acute_reflux(self):
        r = pe.FollowupScheduler.plan("copd", acute=True)
        self.assertIn("转诊", r["action"])
        self.assertIn("2周内追踪", r["action"])
        self.assertIn("mobius", r["reflux_note"])

    def test_followup_non_a_class_rejected(self):
        self.assertFalse(pe.FollowupScheduler.plan("gout")["ok"])

    def test_port_pool_limit10(self):
        pool = pe.PortPool()
        for i in range(10):
            self.assertTrue(pool.acquire("t%d" % i)["ok"])
        self.assertFalse(pool.acquire("t11")["ok"])
        self.assertTrue(pool.release("t0")["ok"])
        self.assertTrue(pool.acquire("t11")["ok"])

    def test_port_pool_no_double_hold(self):
        pool = pe.PortPool()
        pool.acquire("a")
        self.assertFalse(pool.acquire("a")["ok"])

    def test_mlps3_checklist_and_chain(self):
        self.assertIn("安全审计", pe.MLPS3.CHECKLIST)
        d1 = pe.MLPS3.chain_entry("login:admin")
        d2 = pe.MLPS3.chain_entry("read:archive", d1)
        ok = pe.MLPS3.audit([("login:admin", d1), ("read:archive", d2)])
        self.assertTrue(ok["ok"])
        tampered = pe.MLPS3.audit([("login:admin", d1),
                                   ("read:TAMPERED", d2)])
        self.assertFalse(tampered["ok"])

    def test_capacity_3w(self):
        r = pe.CapacityPlanner.estimate()
        self.assertEqual(r["adults_35plus"], 16500)
        self.assertEqual(r["port_pool"], 10)
        self.assertEqual(r["followup_visits_per_year"],
                         (4125 + 1650 + 495) * 4)

    def test_audit_snapshot(self):
        s = pe.audit()
        self.assertTrue(s["zero_network"])
        self.assertTrue(s["zero_diagnosis"])
        self.assertEqual(s["port_limit"], 10)


if __name__ == "__main__":
    unittest.main()

```

> 实验田实测记录（零虚构）：`python -m unittest discover -s tests` → **Ran 25 tests, OK**。首跑 2 处修正：① audit() 多余参数；② 急性事件（R08）改为直通 IV 级红档（医学逻辑：危急不被分数稀释），补 1 条纯分数 IV 级测试 → 25 条全绿。

## 6. 红线对账表（工程维度不变）

| 红线 | 本包动作 | 对账 |
|---|---|---|
| VERSION=0.9.1 冻结 | 不碰 | ✅ |
| layers=8 / BUILTIN_LAYERS L1-L8 | 不碰 | ✅ |
| PACK_ORDER=9 / EXTRA_PACK_ORDER=19 | 不加新扩展包（模块级 1+1） | ✅ |
| diff0 基准 6d119b2a | 不碰 workload | ✅ 零漂移 |
| 处置权分离（医学版） | 零自动诊断零处方；MDT 意见槽留白；risk_score 带 disclaimer；测试断言 | ✅ |
| 刚性 DNA 不主张意识觉醒 | 不涉及 | ✅ |
| 指针纪律 | 影像只存 SHA256+结构化自述，零像素落引擎态（测试断言） | ✅ |
| 模块零网络 | 网络同步只出清单，同步动作在外部（audit 断言 zero_network） | ✅ |
| 三级等保 | MLPS3 七项检查表+审计 SHA 链防篡改（测试含篡改检测） | ✅ |
| 端口池 | 上限 10，确定性分配/释放/防重复持有（测试覆盖） | ✅ |
| 神灯纪律 | 愿望编译实跑入档；needs_search 缺口→搜索规格，模块零网络 | ✅ |
| DOC_VERSION | 0.9.34 → 0.9.35（唯一升号点） | ✅ |
| 封口密语 | 潮起开门，潮落闭嘴 | ✅ |

## 7. 执行步骤（A-H）

- A. 校验封口密语（§0）与实时 HEAD ≥ 04f09a1，不符即停。
- B. 写入 `holoaeon/phc_chronic_engine.py`（§4 原样，一字不改）。
- C. 写入 `tests/test_phc_chronic_engine.py`（§5 原样）。
- D. `python -m unittest tests.test_phc_chronic_engine -v` → 必须 25/25 OK。
- E. 全量回归：主测试套 + check_dimension_lock.py + check_sums.py → 全绿且 SHA256SUMS 零漂移。
- F. README 能力清单追加一行；`DOC_VERSION` → 0.9.35。
- G. git commit（信息含 "V41 实战1号 公共卫生慢病管理智能引擎 phc_chronic_engine · ring11 公共卫生域 · 多模态信封+危险度打分R01-R12+MDT路由+随访调度+端口池10+等保三级MLPS3 · 零诊断零处方零像素零网络 · LIN-E01延伸 · 维度不变 · DOC 0.9.34->0.9.35"），推送五地。
- H. 回执（§8）原样返回 WorkBuddy 总监侧。

## 8. 回执格式（豆包执行后返回）

```json
{
  "feed": "V41_SHIZHAN01_PHC_CHRONIC_ENGINE",
  "seal": "潮起开门，潮落闭嘴",
  "executed": true,
  "head": "<执行后 SHA>",
  "doc_version": "0.9.35",
  "tests_phc_engine": "25/25 OK",
  "regression": "<主套结果>",
  "dimension_lock": "PASS",
  "sums_drift": 0,
  "lineage_entry": "LIN-E01延伸（同源认亲，不计SAME_AS）",
  "notes": "<异常或偏差说明，无则空>"
}
```

## 9. 本包不做什么（显式边界）

1. 零自动诊断、零处方生成、零急救指令——分诊/打分仅辅助，医师终审。
2. 零像素处理、零模型推理——影像判读委托人工/外部技能，回填走 structured 字段。
3. 零网络出站——"网络同步资源存档"只产出 SHA 清单，同步动作由部署侧执行。
4. 不加扩展包、不碰 BUILTIN_LAYERS、不碰源码纪律层。
5. 流行率缺省参数为文献口径占位，部署时以本地建档实际数替换（模块内已注明）。

—— 投喂包完。潮起开门，潮落闭嘴。
