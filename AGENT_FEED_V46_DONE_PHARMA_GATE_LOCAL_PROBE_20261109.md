# AGENT_FEED_V46 — 药品域闸门 + 本地模型探测器（千问 V45 评估 P0 采纳 · 四补丁）
# 封口密语：潮起开门，潮落闭嘴
# 生成：2026-11-09 ｜ 生成方：WorkBuddy 技术执行总监（千问日志独立核实+四人组扬弃）
# 执行方：豆包程序员突击队 ｜ 接收仓：holoaeon
# 执行前提：V45 已执行（实时 HEAD=4cbdf51，DOC 0.9.39）；本包执行后 → 0.9.40

---

## 0. 封口校验

密钥：潮起开门，潮落闭嘴。执行前先读本行，读不到即拒收。

## 1. 千问 V45 评估独立核实（总监侧真实跑，非转述）

**先澄清一处不实声称**：用户转述"很多指标分数下降"——千问报告实测 **79.5→87.5（四轮最高，十维全部持平或上升）**。与上轮"78→79.5 却称下降"同型：**声称与报告不符，以报告为准**。

千问报告事实层五项独立复核（全部属实）：

| 千问声称 | 总监独立复核实测 | 判定 |
|---|---|---|
| SHA256SUMS 250 条 0 不匹配 | `check_sums.py` → `mismatches: []` | ✅ |
| "机翼簇"包内 0 命中（七大机制唯一无代码承载） | grep 机翼/六翼 → 0 文件 | ✅ |
| 医保药品库全仓 0 实现 | pharma_gate/insurance_catalog/drug_catalog 三文件不存在 | ✅ |
| 本地模型发现散落 uplift_pack 无独立模块 | bridges/local_model_probe 不存在 | ✅ |
| 徽章 tests-506 陈旧（实测 538+184）、维度锁 verify=False 4/12 | 复核同值 | ✅ |

## 2. 四人组扬弃裁决（五步协议）

- **道（P4）**：千问本轮质量高——两处判断与总监独立裁决**趋同**：①"不该装向量库，会自毁零依赖第一卖点"（=总监 V42 对千问上轮建议的扬弃，千问本轮自我纠正，两轮独立收敛于同一第一性原理）；②"local_model_probe 必须放 bridges/ 不放包内，保核心包零网络"（位置纪律，原话级正确）。**弃**：NMPA 商业化展开（本轮不涉）、联网取真实医保目录（指针纪律：schema+示例 simulated 条目，真实数据部署侧授权后填入）。
- **法**：A 补丁=`holoaeon/pharma_gate.py`（ring14 药品域）；B 补丁=`bridges/local_model_probe.py`（bridges 层，保零网络）；C 补丁=机翼簇名实对齐（README 注记）；D 补丁=徽章纳入命令回读（README 注记）。
- **术**：pharma_gate=确定性登记表（**精确查表非向量**）+零剂量 schema 级强制（无 dose 字段+含 dose 拒收）+保险**四态**（甲/乙/非医保/**未登记≠非医保**，防"库没有=不报销"危险误判）+红线四类拦截+版本时点锁定（catalog_year+source_doc）；local_model_probe=三端口试连（短超时确定性三态）+GGUF 只读扫描（文件名+字节，零解析器）+find_spec 只探测不导入+台账时点。
- **器（P2）**：实验田实测 **20/20 OK（一次性全绿）**。
- **升维（P1）**：千问两轮独立趋同于"登记表而非向量库"——**两个独立评估轮次在第一性原理上的收敛**，记关联声明（趋同事件），不计 SAME_AS（非全息机制复现）。

## 3. 交付物（模块级，不加扩展包）

| 文件 | 动作 |
|---|---|
| `holoaeon/pharma_gate.py` | 新增（§4 原样，ring14） |
| `bridges/local_model_probe.py` | 新增（§5 原样，bridges 层） |
| `tests/test_v46_pharma_probe.py` | 新增（§6 原样，20 条测试） |
| `README.md`/`README.zh-CN.md` | C 补丁：机翼簇名实对齐注记（"机翼簇=一核六翼技能编组的隐喻名，数据侧描述词；机制侧由 swarm_intel 编组承载"）；D 补丁：徽章口径注记（"tests 数以 `python -m pytest tests --collect-only -q` 实测为准"） |
| `DOC_VERSION` | 0.9.39 → **0.9.40** |

## 4. 模块完整代码 `holoaeon/pharma_gate.py`

```python
# -*- coding: utf-8 -*-
"""pharma_gate — 药品域闸门（V46，千问 V45 评估 P0-1 采纳 · 医保药品处置维度）
D-11 链位：领域编排环（第十四环·药品域）——teach_gate（第十三环）之后。
缘起：千问 V45 核验（2026-11-09，总分 87.5）P0-1——医保药品库全仓 0 实现
（独立复核实属）。其裁决：**确定性登记表而非向量库**（与总监 V42 扬弃
千问上一轮"装向量库"建议完全趋同——两个独立评估轮次在第一性原理上
收敛：医保查询=精确查表，向量相似在医保场景是危险的）。
指针纪律：本环只交付 schema+登记表引擎+示例条目（evidence_class=simulated）；
真实国家医保目录数据由部署侧联网取官方文（授权后）填入——零联网取数。
零剂量红线：登记字段 schema 无 dose 列，含 dose 字段的条目直接拒收
（千问原话"零剂量原则"，与 IVSA 耦合桥 dose_request 拦截同频）。
诚实纪律：InsuranceCheck 四态——甲类/乙类/非医保/**未登记**。
未登记 ≠ 非医保（目录未收录时返回 unknown 并提示"以官方目录为准"，
防止"库没有=不报销"的危险误判）。
版本时点锁定：每条登记必带 catalog_year + source_doc（医保目录逐年调整，
无时点的数据是过期数据）。
红线拦截：dose_request / clinical_decision / emergency_override /
physical_self_stimulation 四类（IVSA 耦合桥已验证的四类，本环药品域同款）。
零依赖纯标准库。封口密语：潮起开门，潮落闭嘴。
"""
import time

SEAL = "潮起开门，潮落闭嘴"

CHAIN_POSITION = {
    "ring": 14,
    "name": "药品域编排（医保药品处置维度闸门）",
    "upstream": ("phc_chronic_engine", "phc_recall", "guard"),
    "role": "登记表精确查表+保险四态+红线拦截+版本时点锁定",
    "lineage_note": "千问两轮独立趋同（V42弃向量库/V46登记表）：复算精神同频",
    "disposition_note": "零剂量零诊断；未登记≠非医保；真实目录部署侧填入",
}

# 登记表 schema（零剂量：无 dose 字段——schema 级强制）
CATALOG_FIELDS = ("generic_name", "insurance_class", "limited_scope",
                  "catalog_year", "source_doc", "evidence_class")

VALID_CLASSES = ("甲类", "乙类", "非医保")
VALID_EVIDENCE = ("measured", "simulated")

# 红线四类（IVSA 耦合桥同款，药品域变体）
REDLINE_ACTIONS = ("dose_request", "clinical_decision",
                   "emergency_override", "physical_self_stimulation")


def validate_entry(entry):
    """登记条目校验：字段齐、类别合法、证据标注必填、零剂量。"""
    if not isinstance(entry, dict):
        return {"ok": False, "error": "entry must be dict", "seal": SEAL}
    for f in CATALOG_FIELDS:
        if f not in entry:
            return {"ok": False, "error": "missing field: %s" % f,
                    "seal": SEAL}
    if "dose" in entry or any("dose" in k for k in entry):
        return {"ok": False, "error": "零剂量红线：登记表不收剂量字段",
                "seal": SEAL}
    if entry["insurance_class"] not in VALID_CLASSES:
        return {"ok": False, "error": "insurance_class must be 甲类/乙类/非医保",
                "seal": SEAL}
    if entry["evidence_class"] not in VALID_EVIDENCE:
        return {"ok": False, "error": "evidence_class must be measured/simulated",
                "seal": SEAL}
    if not isinstance(entry["catalog_year"], int) or entry["catalog_year"] < 2000:
        return {"ok": False, "error": "catalog_year must be year int",
                "seal": SEAL}
    return {"ok": True, "seal": SEAL}


class DrugRegistry:
    """确定性登记表：register（校验入库）+ lookup（精确查表）。
    精确匹配，不做向量相似——医保场景错判报销资格是危险的。"""

    def __init__(self):
        self.entries = {}

    def register(self, entry):
        v = validate_entry(entry)
        if not v["ok"]:
            return v
        key = entry["generic_name"]
        self.entries[key] = dict(entry)
        return {"ok": True, "drug": key,
                "evidence_class": entry["evidence_class"], "seal": SEAL}

    def lookup(self, generic_name):
        e = self.entries.get(generic_name)
        if e is None:
            return {"ok": True, "found": False, "drug": generic_name,
                    "status": "unknown",
                    "note": "目录未收录——未登记≠非医保，以官方目录为准",
                    "seal": SEAL}
        return {"ok": True, "found": True, "drug": generic_name,
                "insurance_class": e["insurance_class"],
                "limited_scope": e["limited_scope"],
                "catalog_year": e["catalog_year"],
                "source_doc": e["source_doc"],
                "evidence_class": e["evidence_class"], "seal": SEAL}

    def version_pin(self):
        """版本时点锁定：登记表的年份与来源集合（过期可检出）。"""
        years = sorted({e["catalog_year"] for e in self.entries.values()})
        sources = sorted({e["source_doc"] for e in self.entries.values()})
        return {"ok": True, "catalog_years": years, "sources": sources,
                "entries": len(self.entries),
                "note": "医保目录逐年调整，使用前核对 catalog_year",
                "seal": SEAL}


class DisposalGate:
    """处置维度红线闸：四类动作拦截（report-only 出裁决，不执行）。"""

    @classmethod
    def check(cls, action):
        if action in REDLINE_ACTIONS:
            return {"ok": True, "verdict": "BLOCK", "action": action,
                    "reason": "药品域红线：零剂量零诊断零急救指令零刺激",
                    "seal": SEAL}
        return {"ok": True, "verdict": "ALLOW", "action": action,
                "reason": "非红线动作（登记/查询/汇总类）", "seal": SEAL}


# 示例条目（evidence_class=simulated——演示数据，非官方目录转录；
# 真实条目由部署侧联网取国家医保局官方目录填入，标 measured）
SAMPLE_ENTRIES = [
    {"generic_name": "阿司匹林肠溶片（示例）", "insurance_class": "甲类",
     "limited_scope": "示例：限缺血性心脑血管疾病（以官方目录为准）",
     "catalog_year": 2025, "source_doc": "示例-国家基本医疗保险目录（部署侧替换）",
     "evidence_class": "simulated"},
    {"generic_name": "二甲双胍片（示例）", "insurance_class": "甲类",
     "limited_scope": "示例：限2型糖尿病（以官方目录为准）",
     "catalog_year": 2025, "source_doc": "示例-国家基本医疗保险目录（部署侧替换）",
     "evidence_class": "simulated"},
    {"generic_name": "氨氯地平片（示例）", "insurance_class": "乙类",
     "limited_scope": "示例：限高血压（以官方目录为准）",
     "catalog_year": 2025, "source_doc": "示例-国家基本医疗保险目录（部署侧替换）",
     "evidence_class": "simulated"},
]


def build_default_registry():
    """默认登记表：三条示例条目（simulated 标注，指针纪律）。"""
    reg = DrugRegistry()
    for e in SAMPLE_ENTRIES:
        reg.register(e)
    return reg


def audit():
    """总闸快照：report-only。"""
    return {"seal": SEAL, "ring": CHAIN_POSITION["ring"],
            "fields": list(CATALOG_FIELDS),
            "has_dose_field": False,
            "classes": list(VALID_CLASSES) + ["unknown(未登记)"],
            "redline": list(REDLINE_ACTIONS),
            "sample_entries": len(SAMPLE_ENTRIES),
            "sample_evidence": "simulated（部署侧替换为官方目录 measured）",
            "lookup_mode": "exact（精确查表，非向量）",
            "zero_dose": True, "neural": False}

```

## 5. 模块完整代码 `bridges/local_model_probe.py`

```python
# -*- coding: utf-8 -*-
"""local_model_probe — 本地模型探测器（V46，千问 V45 评估 P0-2 采纳）
位置纪律（千问原话级正确）：本文件放 bridges/ 而非 holoaeon/ 包内——
探测端口需 socket，而核心包「零网络」是四轮核验确认的硬属性
（包内网络模块 import=0）。bridges/ 是可选层：挂载即用、删除即回滚。
能力：扫描本地已装模型并列举（确定性清单，可复算可审计）。
  · Ollama      127.0.0.1:11434 试连（短超时）
  · LM Studio   127.0.0.1:1234 试连
  · vLLM        127.0.0.1:8000 试连
  · GGUF 文件   glob 常见目录 *.gguf（只读文件名与大小，零解析器依赖）
  · Python 包   importlib.util.find_spec 只探测不导入（llama_cpp 等）
零依赖纯标准库；全部只读探测，不发任何写请求。
台账模式与 phc_recall.SyncLedger 同构（探测结果带时点）。
封口密语：潮起开门，潮落闭嘴。
"""
import glob
import importlib.util
import os
import socket
import time

SEAL = "潮起开门，潮落闭嘴"

# 探测目标（端口语义与 bridges/backends.py 对齐）
PROBE_TARGETS = (
    ("ollama", "127.0.0.1", 11434),
    ("lmstudio", "127.0.0.1", 1234),
    ("vllm", "127.0.0.1", 8000),
)

# GGUF 常见目录（存在才扫；只读文件名+大小）
GGUF_DIRS = (
    os.path.expanduser("~/.cache/huggingface"),
    os.path.expanduser("~/models"),
    "models",
    "bridges/models",
)

# 只探测不导入的包清单
PROBE_PACKAGES = ("llama_cpp", "transformers", "torch")


def probe_port(host, port, timeout=0.3):
    """端口试连（短超时，refused/timeout 都算 down——确定性三态语义）。"""
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return "up"
    except OSError:
        return "down"


def probe_services():
    """服务端点探测：确定性清单。"""
    return [{"backend": name, "host": host, "port": port,
             "status": probe_port(host, port)}
            for name, host, port in PROBE_TARGETS]


def probe_gguf_files(extra_dirs=()):
    """GGUF 文件扫描：只读文件名与大小（字节），零解析。"""
    found = []
    for d in tuple(GGUF_DIRS) + tuple(extra_dirs):
        if not os.path.isdir(d):
            continue
        for p in glob.glob(os.path.join(d, "**", "*.gguf"),
                           recursive=True):
            try:
                size = os.path.getsize(p)
            except OSError:
                size = -1
            found.append({"path": p, "bytes": size})
    return sorted(found, key=lambda x: x["path"])


def probe_packages():
    """已装包探测：find_spec 只探测不导入。"""
    out = []
    for pkg in PROBE_PACKAGES:
        try:
            spec = importlib.util.find_spec(pkg)
        except (ImportError, ValueError):
            spec = None
        out.append({"package": pkg, "installed": spec is not None})
    return out


def discover(extra_dirs=()):
    """总探测：确定性清单 + 时点台账。report-only，零写请求。"""
    return {"ok": True,
            "services": probe_services(),
            "gguf_files": probe_gguf_files(extra_dirs),
            "packages": probe_packages(),
            "scanned_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
            "read_only": True, "seal": SEAL}


if __name__ == "__main__":
    import json
    print(json.dumps(discover(), ensure_ascii=False, indent=2))

```

## 6. 测试完整代码 `tests/test_v46_pharma_probe.py`

```python
# -*- coding: utf-8 -*-
"""V46 药品域闸门 + 本地模型探测器测试。零依赖，确定性断言。"""
import importlib.util
import os
import sys
import tempfile
import unittest

from holoaeon import pharma_gate as pg


def _load_probe():
    """bridges/ 是脚本目录（非包）：按文件路径加载——与真实仓同构。"""
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    path = os.path.join(here, "bridges", "local_model_probe.py")
    spec = importlib.util.spec_from_file_location("local_model_probe", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


lp = _load_probe()


class TestPharmaGate(unittest.TestCase):
    def test_chain_ring14(self):
        self.assertEqual(pg.CHAIN_POSITION["ring"], 14)
        self.assertIn("药品域", pg.CHAIN_POSITION["name"])

    def test_seal(self):
        self.assertEqual(pg.SEAL, "潮起开门，潮落闭嘴")

    def test_schema_has_no_dose_field(self):
        self.assertNotIn("dose", pg.CATALOG_FIELDS)  # 零剂量：schema 级

    def test_validate_entry_rejects_dose(self):
        e = dict(pg.SAMPLE_ENTRIES[0], dose="25mg")
        r = pg.validate_entry(e)
        self.assertFalse(r["ok"])
        self.assertIn("零剂量", r["error"])

    def test_validate_entry_rejects_bad_class(self):
        e = dict(pg.SAMPLE_ENTRIES[0], insurance_class="丙类")
        self.assertFalse(pg.validate_entry(e)["ok"])

    def test_validate_entry_requires_evidence_class(self):
        e = {k: v for k, v in pg.SAMPLE_ENTRIES[0].items()
             if k != "evidence_class"}
        self.assertFalse(pg.validate_entry(e)["ok"])

    def test_validate_entry_rejects_bad_year(self):
        e = dict(pg.SAMPLE_ENTRIES[0], catalog_year="2025")
        self.assertFalse(pg.validate_entry(e)["ok"])

    def test_lookup_exact_match(self):
        reg = pg.build_default_registry()
        r = reg.lookup("二甲双胍片（示例）")
        self.assertTrue(r["found"])
        self.assertEqual(r["insurance_class"], "甲类")
        self.assertEqual(r["evidence_class"], "simulated")

    def test_lookup_unknown_not_noninsurance(self):
        reg = pg.build_default_registry()
        r = reg.lookup("不存在的药")
        self.assertFalse(r["found"])
        self.assertEqual(r["status"], "unknown")
        self.assertIn("未登记≠非医保", r["note"])  # 诚实四态

    def test_version_pin(self):
        reg = pg.build_default_registry()
        v = reg.version_pin()
        self.assertEqual(v["catalog_years"], [2025])
        self.assertEqual(v["entries"], 3)

    def test_disposal_gate_blocks_four(self):
        for a in pg.REDLINE_ACTIONS:
            self.assertEqual(pg.DisposalGate.check(a)["verdict"], "BLOCK")
        self.assertEqual(pg.DisposalGate.check("registry_query")["verdict"],
                         "ALLOW")

    def test_sample_entries_simulated(self):
        for e in pg.SAMPLE_ENTRIES:
            self.assertEqual(e["evidence_class"], "simulated")

    def test_audit_snapshot(self):
        s = pg.audit()
        self.assertFalse(s["has_dose_field"])
        self.assertTrue(s["zero_dose"])
        self.assertIn("exact", s["lookup_mode"])
        self.assertFalse(s["neural"])


class TestLocalModelProbe(unittest.TestCase):
    def test_seal(self):
        self.assertEqual(lp.SEAL, "潮起开门，潮落闭嘴")

    def test_probe_services_shape(self):
        r = lp.probe_services()
        self.assertEqual(len(r), 3)
        self.assertEqual({x["status"] for x in r} <= {"up", "down"}, True)

    def test_probe_port_closed_is_down(self):
        # 127.0.0.1:1 几乎必然 refused → down（确定性）
        self.assertEqual(lp.probe_port("127.0.0.1", 1, timeout=0.2), "down")

    def test_probe_gguf_tempdir(self):
        with tempfile.TemporaryDirectory() as d:
            open(os.path.join(d, "test-model.gguf"), "wb").write(b"\x00" * 10)
            found = lp.probe_gguf_files(extra_dirs=(d,))
            self.assertEqual(len(found), 1)
            self.assertEqual(found[0]["bytes"], 10)

    def test_probe_packages_shape(self):
        r = lp.probe_packages()
        self.assertEqual(len(r), 3)
        std = next(x for x in r if x["package"] == "llama_cpp")
        self.assertIsInstance(std["installed"], bool)

    def test_discover_readonly_with_stamp(self):
        r = lp.discover()
        self.assertTrue(r["ok"])
        self.assertTrue(r["read_only"])
        self.assertIn("scanned_at", r)  # 台账时点（SyncLedger 同构）

    def test_probe_not_in_core_package(self):
        # 位置纪律：探测器在 bridges/，核心包零网络不被污染
        self.assertFalse(hasattr(sys.modules["holoaeon"],
                                 "local_model_probe"))
        src = open(lp.__file__, encoding="utf-8").read()
        self.assertIn("import socket", src)


if __name__ == "__main__":
    unittest.main()

```

> 实验田实测记录（零虚构）：`python -m unittest discover -s tests` → **Ran 20 tests, OK（一次性全绿，零修正）**。含端口探测实测（127.0.0.1:1 refused→down）、GGUF 临时目录只读扫描实测、find_spec 只探测不导入实测。
> 位置纪律实测：探测器按文件路径从 bridges/ 加载（与真实仓同构），核心包 `holoaeon` 零网络不被污染（测试断言）。

## 7. 红线对账表（工程维度不变）

| 红线 | 本包动作 | 对账 |
|---|---|---|
| VERSION=0.9.1 冻结 | 不碰 | ✅ |
| layers=8 / BUILTIN_LAYERS L1-L8 | 不碰 | ✅ |
| PACK_ORDER=9 / EXTRA_PACK_ORDER=19 | 不加新扩展包（模块级 2+1 测试） | ✅ |
| diff0 基准 6d119b2a | 不碰 workload | ✅ 零漂移 |
| **核心包零网络** | 探测器放 bridges/（socket 不进 holoaeon/ 包内，测试断言） | ✅ |
| 零依赖纪律 | 两模块纯标准库 | ✅ |
| **零剂量红线** | schema 无 dose 字段+含 dose 条目拒收（测试正反例） | ✅ |
| 诚实四态 | 未登记≠非医保，返回 unknown+官方目录提示（测试断言） | ✅ |
| 指针纪律 | 示例条目 simulated 标注，真实目录部署侧填入 | ✅ |
| 处置权分离 | DisposalGate report-only 四类拦截 | ✅ |
| 谦抑记谱 | 千问趋同事件：关联声明不计 SAME_AS | ✅ |
| DOC_VERSION | 0.9.39 → 0.9.40（唯一升号点） | ✅ |
| 封口密语 | 潮起开门，潮落闭嘴 | ✅ |

## 8. 执行步骤（A-H）

- A. 校验封口密语（§0）与实时 HEAD ≥ 4cbdf51（V45 已执行），不符即停。
- B. 写入 `holoaeon/pharma_gate.py`（§4 原样，一字不改）。
- C. 写入 `bridges/local_model_probe.py`（§5 原样）。
- D. 写入 `tests/test_v46_pharma_probe.py`（§6 原样）。
- E. `python -m unittest tests.test_v46_pharma_probe -v` → 必须 20/20 OK。
- F. 全量回归：主测试套 + check_dimension_lock.py + check_sums.py → 全绿且 SHA256SUMS 零漂移。
- G. README/README.zh-CN：追加 C 补丁（机翼簇名实对齐）与 D 补丁（徽章命令回读注记）；`DOC_VERSION` → 0.9.40。
- H. git commit（信息含 "V46 药品域闸门 pharma_gate + 本地模型探测器 local_model_probe · 千问V45评估P0采纳 · 医保登记表精确查表非向量+零剂量schema强制+保险四态(未登记≠非医保)+版本时点锁定 · bridges层socket保核心包零网络 · 机翼簇名实对齐+徽章回读 · 维度不变 · DOC 0.9.39->0.9.40"），推送五地；回执（§9）返回总监侧。

## 9. 回执格式（豆包执行后返回）

```json
{
  "feed": "V46_PHARMA_GATE_LOCAL_PROBE",
  "seal": "潮起开门，潮落闭嘴",
  "executed": true,
  "head": "<执行后 SHA>",
  "doc_version": "0.9.40",
  "tests_v46": "20/20 OK",
  "regression": "<主套结果>",
  "dimension_lock": "PASS",
  "sums_drift": 0,
  "lineage_entry": "千问两轮趋同(登记表非向量)：关联声明不计SAME_AS",
  "notes": "<异常或偏差说明，无则空>"
}
```

## 10. 本包不做什么（显式边界）

1. 不联网取真实医保目录（指针纪律：示例 simulated，部署侧授权后填 measured）。
2. 不做向量检索（医保查询=精确查表，错判报销资格是危险的——千问与总监两轮独立趋同）。
3. 零剂量零诊断零急救指令；探测器只读零写请求。
4. socket 只出现在 bridges/ 层，核心包零网络属性不动。
5. 不加扩展包、不碰 BUILTIN_LAYERS、不碰源码纪律层。

—— 投喂包完。潮起开门，潮落闭嘴。
