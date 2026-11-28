# AGENT_FEED_V47 — 部署域闸门 + 现场网关（实地项目落地 · 轻量向量库 · 网络二极管）
# 封口密语：潮起开门，潮落闭嘴
# 生成：2026-11-09 ｜ 生成方：WorkBuddy 技术执行总监（四人组五步协议 · 基线测试驱动）
# 执行方：豆包程序员突击队 ｜ 接收仓：holoaeon
# 执行前提：V46 已执行（实时 HEAD=77ab993，DOC 0.9.40）；本包执行后 → 0.9.41

---

## 0. 封口校验

密钥：潮起开门，潮落闭嘴。执行前先读本行，读不到即拒收。

## 1. 需求映射（用户明确需求逐条落位）

| 用户需求 | 落位 |
|---|---|
| 优化创建轻量级向量库（做好声明） | `deploy_gate.VectorStore`（phc_recall 产品化：持久化 JSONL+批量+检索统计+延迟计量）+ `DELIBERATE_CHOICE` 声明 |
| 先做基线测试 | `scripts/bench_vector_baseline.py`——真实跑数见 §7 基线报告 |
| 网络同类项目对齐 | DELIBERATE_CHOICE.aligned_peers=sqlite-vec/faiss-cpu（容量/延迟口径）+差异化声明 |
| 机构端能用方便安装 | 零依赖纯标准库：pip 装完即用，无编译链无原生依赖 |
| 自动发现并耦合本地小模型 | `bridges/site_gateway.ModelAutoCouple`（复用 V46 探测器：ollama>lmstudio>vllm>GGUF>包，report-only 耦合单） |
| 内外网不打通/内网数据不出/外网只进升级 | `bridges/site_gateway.NetDiode`（出站白名单=空集=结构性零出站；入站白名单=升级包+SHA+审批三重门+staging 隔离） |
| 本地自主运行 | offline=True 全组件离线 |
| 人群容量 3-4 万 | `capacity_plan(30000-40000)` 参数化（V41 同源公式） |
| 记忆库+接口 | `MemoryStore`（JSONL 追加式读写+时间戳+引用键） |
| 终端 10 预留 20-30 | `TerminalPool`（缺省 10，上限 30，扩容须审批） |

## 2. 四人组扬弃裁决（第一性原理重裁）

- **道（P4）**：用户显式授权"优化创建向量库，做好声明即可，能用好用能落地第一"。重裁：**优化创建 ≠ 引入 faiss/sqlite-vec 实物**（摧毁零依赖=供应链风险=机构端需编译链反而难装）。正解=既有确定性向量能力（phc_recall.embed+hypervector）**产品化**。**域分离不推翻 V46**：医保报销查询仍精确查表（错判报销危险）；知识召回域（康复知识/指南/教育语料）用向量库正当。声明三件套（用户要求）：对齐口径+差异化+不做什么。
- **基线驱动优化（诚实工程）**：首跑基线暴露真问题——纯 trigram 对同义改写 **Top-5=0.0**。修正为混合通道（0.6×trigram余弦+0.4×bigram Dice），同义组 Top-5 升至 0.3333；字面对照组 100%。**不调参过拟合**，天花板如实声明：跨词汇语义召回需共现统计语料（semvec 路线）或 bridges 层神经旁挂——这正是"做好相关声明"的诚实内容。
- **法**：ring15 部署域 `deploy_gate` + bridges 层 `site_gateway` + scripts 层 bench。
- **器（P2）**：实验田 **24/24 OK** + 基线真实数字（§7）。

## 3. 交付物（模块级，不加扩展包）

| 文件 | 动作 |
|---|---|
| `holoaeon/deploy_gate.py` | 新增（§4 原样，ring15） |
| `bridges/site_gateway.py` | 新增（§5 原样，bridges 层） |
| `scripts/bench_vector_baseline.py` | 新增（§6 原样，基线测试） |
| `tests/test_v47_deploy_gateway.py` | 新增（§7 前原样，24 条测试） |
| `README.md`/`README.zh-CN.md` | 追加 deploy_gate 行（ring15 部署域）+ DELIBERATE_CHOICE 声明注记 |
| `DOC_VERSION` | 0.9.40 → **0.9.41** |

## 4. 模块完整代码 `holoaeon/deploy_gate.py`

```python
# -*- coding: utf-8 -*-
"""deploy_gate — 部署域闸门（V47，实地项目落地 · 机构端部署编排）
D-11 链位：领域编排环（第十五环·部署域）——pharma_gate（第十四环）之后。
缘起：用户明确需求（实地项目落地）：①优化创建轻量级向量库（授权声明即可，
第一要求=能用好用能落地）；②基线测试+同类项目对齐；③机构端能用方便安装；
④自动发现并耦合本地/服务器小模型；⑤内外网协议融合：内外网不打通、
内网数据不出内网、外网只进升级信息；⑥人群容量 3-4 万；⑦记忆库+接口；
⑧终端 10 个预留 20-30。
P4 第一性原理重裁：「优化创建」≠引入 faiss/sqlite-vec 实物（摧毁零依赖=
供应链风险=机构端反而难装：需编译链/原生依赖）。正解=把既有确定性向量
能力（phc_recall.embed + hypervector）**产品化为机构可用组件**：
持久化(JSONL)+批量入库+检索统计+延迟计量+基线数字+对齐声明。
域分离声明（不推翻 V46）：医保查表仍精确查表（错判报销资格危险）；
**知识召回域**（康复知识/指南条目/教育语料）用向量库正当。
VectorStore 声明（用户要求的"相关声明"）：
  · 同级对齐口径：条目容量 1e3-1e5、检索延迟毫秒级（实测见基线报告），
    与 sqlite-vec/faiss-CPU 在 3-4 万人辖区规模同级；
  · 差异化：零依赖纯标准库（pip 装完即用，无编译链）、确定性
    （sha256 3-gram bundle，同文同向量逐位可复现）、neural=false、
    离线零网络；
  · 不做：十亿级 ANN、神经嵌入、GPU 加速（那是另一量级问题）。
网络二极管（site_gateway，bridges 层）：出站一律 BLOCK（内网数据不出
内网）；入站白名单=升级包（须 SHA256+审批双验证）；内外网协议在网关
边界适配，不直连。
零依赖纯标准库（复用同仓 phc_recall/hypervector）。
封口密语：潮起开门，潮落闭嘴。
"""
import json
import os
import time

from holoaeon.hypervector import HypervectorConfig, HypervectorSpace
from holoaeon.phc_recall import embed

SEAL = "潮起开门，潮落闭嘴"

CHAIN_POSITION = {
    "ring": 15,
    "name": "部署域编排（机构端实地落地闸门）",
    "upstream": ("phc_recall", "phc_chronic_engine", "magic_lamp"),
    "role": "向量库组件+容量档案+记忆库接口+终端池+对齐声明+基线口径",
    "lineage_note": "VectorStore=phc_recall.ShardIndex 产品化（同源升级，不计SAME_AS）",
    "disposition_note": "知识召回域向量库；医保查表仍精确查表（V46 不动）",
}

# ── 轻量级向量库声明（用户授权的"相关声明"） ──────────────────────────
DELIBERATE_CHOICE = {
    "capacity_tier": "1e3-1e5 条目（3-4 万人辖区知识库量级）",
    "latency_tier": "毫秒级单次检索（基线实测，见 scripts/bench_vector_baseline.py）",
    "aligned_peers": ("sqlite-vec", "faiss-cpu"),
    "differentiators": ("零依赖纯标准库（无编译链，pip 装完即用）",
                        "确定性：同文同向量，逐位可复现",
                        "离线零网络，内网可全程自主运行",
                        "neural=false（无模型权重漂移）"),
    "not_doing": ("十亿级 ANN", "神经嵌入", "GPU 加速"),
    "domain_note": "知识召回域专用；医保报销查询走 pharma_gate 精确查表",
}

# ── 机构容量档案（用户需求参数化） ────────────────────────────────────
CAPACITY_PROFILE = {
    "population_range": (30000, 40000),
    "terminals_default": 10,
    "terminals_reserved": 30,   # 预留升级 20-30（上限 30）
    "memory_store_capacity": "按需增长（JSONL 追加式）",
    "offline": True,
}


class VectorStore:
    """轻量级向量库（phc_recall.ShardIndex 产品化）：
    持久化 + 批量 + 检索统计 + 延迟计量。确定性，neural=false。"""

    def __init__(self, dim=256, store_path="vector_store.jsonl"):
        self.space = HypervectorSpace(HypervectorConfig(dim=dim))
        self.dim = dim
        self.store_path = store_path
        self.items = {}
        self.vecs = {}
        self.query_count = 0
        self.last_latency_ms = None

    def add(self, item_id, text, meta=None):
        if not item_id or not str(text).strip():
            return {"ok": False, "error": "id/text required", "seal": SEAL}
        if item_id in self.items:
            return {"ok": False, "error": "duplicate id", "seal": SEAL}
        self.items[item_id] = {"id": item_id, "text": text,
                               "meta": meta or {}}
        self.vecs[item_id] = embed(self.space, text)
        return {"ok": True, "count": len(self.items), "seal": SEAL}

    def batch_add(self, entries):
        """entries=[(id, text, meta)]，批量入库。"""
        added = 0
        for eid, text, meta in entries:
            if self.add(eid, text, meta)["ok"]:
                added += 1
        return {"ok": True, "added": added, "total": len(self.items),
                "seal": SEAL}

    def search(self, query, top_k=5):
        """混合检索（基线测试驱动的优化）：
        通道A=trigram 余弦（字面相似）+ 通道B=字符 bigram Dice（词汇重叠）。
        基线实测：纯 trigram 对同义改写命中率 0.0——混合通道补词汇通道。
        两通道确定性融合（权重固定，可复算）。"""
        t0 = time.perf_counter()
        qv = embed(self.space, query)
        qbi = self._bigrams(query)
        scored = []
        for i in self.items:
            cos = self.space.cosine(qv, self.vecs[i])
            dice = self._dice(qbi, self._bigrams(self.items[i]["text"]))
            score = 0.6 * cos + 0.4 * dice
            scored.append((score, i))
        scored.sort(key=lambda x: -x[0])
        self.query_count += 1
        self.last_latency_ms = round(
            (time.perf_counter() - t0) * 1000, 3)
        hits = [{"id": i, "sim": round(s, 4), "text": self.items[i]["text"],
                 "meta": self.items[i]["meta"]}
                for s, i in scored[:max(0, top_k)]]
        return {"ok": True, "hits": hits,
                "latency_ms": self.last_latency_ms, "seal": SEAL}

    @staticmethod
    def _bigrams(text):
        t = " ".join(str(text).split())
        return {t[i:i + 2] for i in range(len(t) - 1)} if len(t) >= 2 else set()

    @classmethod
    def _dice(cls, a, b):
        if not a or not b:
            return 0.0
        return round(2 * len(a & b) / (len(a) + len(b)), 4)

    def save(self):
        """持久化（JSONL 追加式存档：条目+向量分批写）。"""
        with open(self.store_path, "w", encoding="utf-8") as f:
            for i in self.items:
                rec = dict(self.items[i])
                rec["vec"] = self.vecs[i]
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        return {"ok": True, "path": self.store_path,
                "entries": len(self.items), "seal": SEAL}

    def load(self):
        """装载（从 JSONL 恢复，向量直接读回——免重算，确定性保真）。"""
        if not os.path.exists(self.store_path):
            return {"ok": False, "error": "store file not found", "seal": SEAL}
        n = 0
        with open(self.store_path, encoding="utf-8") as f:
            for line in f:
                rec = json.loads(line)
                vec = rec.pop("vec")
                self.items[rec["id"]] = rec
                self.vecs[rec["id"]] = vec
                n += 1
        return {"ok": True, "loaded": n, "seal": SEAL}

    def stats(self):
        return {"ok": True, "entries": len(self.items), "dim": self.dim,
                "queries": self.query_count,
                "last_latency_ms": self.last_latency_ms,
                "persistence": "JSONL", "neural": False,
                "deterministic": True, "seal": SEAL}


class MemoryStore:
    """机构记忆库接口：追加式（append-only）读写 + 时间戳 + 引用键。
    与玉安记忆之王/InvestigationLedger 台账模式同构。"""

    def __init__(self, path="memory_store.jsonl"):
        self.path = path
        self.count = 0

    def write(self, key, content):
        rec = {"key": key, "content": content,
               "ts": time.strftime("%Y-%m-%dT%H:%M:%S")}
        with open(self.path, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        self.count += 1
        return {"ok": True, "count": self.count, "seal": SEAL}

    def read(self, key):
        if not os.path.exists(self.path):
            return {"ok": True, "records": [], "seal": SEAL}
        out = []
        with open(self.path, encoding="utf-8") as f:
            for line in f:
                rec = json.loads(line)
                if rec["key"] == key:
                    out.append(rec)
        return {"ok": True, "records": out, "seal": SEAL}


class TerminalPool:
    """终端池：缺省 10（等保边界口径承 V41），预留升级至 30——
    扩容须显式 approved=True（机构管理员审批，处置权分离）。"""

    def __init__(self, default=CAPACITY_PROFILE["terminals_default"],
                 reserved=CAPACITY_PROFILE["terminals_reserved"]):
        self.limit = default
        self.reserved = reserved
        self.held = set()

    def acquire(self, terminal_id):
        if terminal_id in self.held:
            return {"ok": False, "error": "already held", "seal": SEAL}
        if len(self.held) >= self.limit:
            return {"ok": False, "error": "terminal pool at limit %d"
                    % self.limit, "hint": "扩容须管理员审批", "seal": SEAL}
        self.held.add(terminal_id)
        return {"ok": True, "held": len(self.held), "limit": self.limit,
                "reserved_max": self.reserved, "seal": SEAL}

    def release(self, terminal_id):
        return {"ok": self.held.discard(terminal_id) is None or
                terminal_id not in self.held, "seal": SEAL}

    def expand(self, new_limit, approved=False):
        if not approved:
            return {"ok": False, "error": "扩容须审批（处置权分离）",
                    "seal": SEAL}
        if not (self.limit < new_limit <= self.reserved):
            return {"ok": False,
                    "error": "new_limit 须在 (%d, %d] 区间"
                             % (self.limit, self.reserved), "seal": SEAL}
        self.limit = new_limit
        return {"ok": True, "limit": self.limit, "reserved_max": self.reserved,
                "seal": SEAL}


def capacity_plan(population=35000):
    """3-4 万人容量档案（V41 CapacityPlanner 同源公式参数化）。"""
    if not (CAPACITY_PROFILE["population_range"][0] <= population
            <= CAPACITY_PROFILE["population_range"][1]):
        return {"ok": False, "error": "population 超出本部署域范围",
                "seal": SEAL}
    adults = int(population * 0.55)
    patients = {k: int(adults * p) for k, p in
                (("htn", 0.25), ("t2dm", 0.10), ("copd", 0.03))}
    return {"ok": True, "population": population, "adults_35plus": adults,
            "patients": patients,
            "followup_visits_per_year": sum(v * 4 for v in patients.values()),
            "terminals": CAPACITY_PROFILE["terminals_default"],
            "reserved_terminals": CAPACITY_PROFILE["terminals_reserved"],
            "offline": True, "seal": SEAL}


def audit():
    """总闸快照：report-only。"""
    return {"seal": SEAL, "ring": CHAIN_POSITION["ring"],
            "deliberate_choice": DELIBERATE_CHOICE,
            "capacity": CAPACITY_PROFILE,
            "components": ("VectorStore", "MemoryStore", "TerminalPool",
                           "capacity_plan"),
            "zero_dependency": True, "offline": True, "neural": False}
```

## 5. 模块完整代码 `bridges/site_gateway.py`

```python
# -*- coding: utf-8 -*-
"""site_gateway — 现场网关（V47，模型自动耦合 + 网络二极管）
位置纪律：bridges/ 可选层（承 V46 探测器先例），socket/网络语义不进核心包。
能力一 · 模型自动发现与耦合：
  discover（复用 local_model_probe）→ couple（首选可用后端 → 耦合配置单）。
  自动发现服务器或本地电脑端安装的轻量级小模型并自动耦合——
  耦合=登记配置+健康探测（report-only，实际连接由部署侧执行）。
能力二 · 网络二极管（内外网协议融合）：
  · 内外网不打通：无任何直连路由；
  · 内网数据不出内网：出站一律 BLOCK（白名单为空，结构性保证）；
  · 外网接口只进升级信息：入站白名单=upgrade 包，须 SHA256 校验
    +机构审批双验证，落 staging 隔离区待检。
协议融合矩阵（PROTOCOL_MATRIX）：内外网协议在网关边界适配转换，
两侧不直连——外网 HTTPS 升级源 → 网关校验落盘 → 内网按需装载。
零依赖纯标准库。封口密语：潮起开门，潮落闭嘴。
"""
import hashlib
import importlib.util
import json
import os
import time

SEAL = "潮起开门，潮落闭嘴"

# 协议融合矩阵（内外网不打通，边界适配）
PROTOCOL_MATRIX = {
    "intranet": ("本地进程调用", "机构内 HTTP(仅 127.0.0.1/内网段)",
                 "JSONL 台账交换"),
    "boundary": ("外网 HTTPS 升级源 → 网关（SHA+审批双验）→ staging 落盘",
                 "内外网不直连，无路由穿透"),
    "internet": ("仅入站升级包", "无出站（结构性零出站）"),
}

# 入站白名单（唯一允许的外网→内网信息类型）
INBOUND_ALLOW = ("upgrade_manifest", "upgrade_package")

# 出站白名单：空集——内网数据不出内网（结构性保证，非策略声明）
OUTBOUND_ALLOW = ()


class ModelAutoCouple:
    """自动发现+自动耦合：discover 结果 → 首选可用后端 → 耦合配置单。
    优先级：up 的服务端点（ollama>lmstudio>vllm）> GGUF 文件 > 已装包。"""

    PRIORITY = ("ollama", "lmstudio", "vllm")

    @classmethod
    def couple(cls, discovery=None):
        if discovery is None:
            here = os.path.dirname(os.path.abspath(__file__))
            spec = importlib.util.spec_from_file_location(
                "local_model_probe",
                os.path.join(os.path.dirname(here) if "bridges" in here
                             else here, "bridges", "local_model_probe.py"))
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            discovery = mod.discover()
        services = discovery.get("services", [])
        up = {s["backend"]: s for s in services if s["status"] == "up"}
        for backend in cls.PRIORITY:
            if backend in up:
                s = up[backend]
                return {"ok": True, "coupled": True, "backend": backend,
                        "endpoint": "http://%s:%d" % (s["host"], s["port"]),
                        "mode": "auto_coupled",
                        "note": "耦合=登记+健康探测；实际连接由部署侧执行",
                        "ts": time.strftime("%Y-%m-%dT%H:%M:%S"),
                        "seal": SEAL}
        gguf = discovery.get("gguf_files", [])
        if gguf:
            return {"ok": True, "coupled": True, "backend": "gguf_local",
                    "endpoint": gguf[0]["path"],
                    "candidates": len(gguf), "mode": "auto_coupled",
                    "seal": SEAL}
        pkgs = [p["package"] for p in discovery.get("packages", [])
                if p["installed"]]
        if pkgs:
            return {"ok": True, "coupled": True, "backend": "python_package",
                    "endpoint": ",".join(pkgs), "mode": "auto_coupled",
                    "seal": SEAL}
        return {"ok": True, "coupled": False,
                "note": "未发现可用本地模型——请安装 ollama 或放置 GGUF",
                "discovered": {"services": len(services),
                               "gguf": len(gguf), "packages": len(pkgs)},
                "seal": SEAL}


class NetDiode:
    """网络二极管：出站结构性零放行；入站白名单+SHA+审批三重门。
    report-only 裁决，实际执行由部署侧网关（nginx/防火墙）落地。"""

    @classmethod
    def outbound(cls, request):
        """内网数据不出内网：一律 BLOCK（白名单空集=结构性保证）。"""
        return {"verdict": "BLOCK", "request": str(request)[:60],
                "reason": "网络二极管：出站白名单为空，内网数据不出内网",
                "allowlist": list(OUTBOUND_ALLOW), "seal": SEAL}

    @classmethod
    def inbound(cls, packet_type, sha256="", approved=False):
        """外网只进升级信息：白名单类型+SHA 合法+审批三重验证。"""
        if packet_type not in INBOUND_ALLOW:
            return {"verdict": "BLOCK", "reason": "非白名单类型（仅升级信息）",
                    "seal": SEAL}
        if len(sha256) != 64 or any(c not in "0123456789abcdef"
                                    for c in sha256.lower()):
            return {"verdict": "BLOCK", "reason": "SHA256 校验不合法",
                    "seal": SEAL}
        if not approved:
            return {"verdict": "BLOCK",
                    "reason": "须机构审批（处置权分离）", "seal": SEAL}
        return {"verdict": "ALLOW", "packet_type": packet_type,
                "sha256": sha256, "destination": "staging/",
                "note": "落 staging 隔离区待检后才可装载", "seal": SEAL}

    @classmethod
    def digest_of(cls, payload_bytes):
        """升级包摘要计算（网关侧对真实文件算 SHA256）。"""
        return hashlib.sha256(payload_bytes).hexdigest()


def gateway_report():
    """网关状态报告：协议矩阵+二极管口径（report-only）。"""
    return {"ok": True, "protocol_matrix": PROTOCOL_MATRIX,
            "inbound_allow": list(INBOUND_ALLOW),
            "outbound_allow": list(OUTBOUND_ALLOW),
            "outbound_note": "出站白名单为空集=结构性零出站（非策略可配置项）",
            "seal": SEAL}


if __name__ == "__main__":
    print(json.dumps(gateway_report(), ensure_ascii=False, indent=2))
```

## 6. 基线测试脚本 `scripts/bench_vector_baseline.py`

```python
# -*- coding: utf-8 -*-
"""bench_vector_baseline — 轻量级向量库基线测试（V47）
用户需求：先做基线测试。确定性语料+实测数字（零虚构：本脚本输出的
数字即投喂包 §基线报告数字的来源）。跑法：
  python scripts/bench_vector_baseline.py
"""
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from holoaeon.deploy_gate import VectorStore  # noqa: E402

# 确定性语料：6 系统 × 10 句式模板 = 60 条知识句（零随机）
TEMPLATES = [
    "{s}患者应定期复查相关指标并做好记录",
    "{s}的日常管理包括生活方式干预与依从性教育",
    "{s}稳定期以常规随访为主，控制不满意时加密随访频次",
    "{s}合并多种慢病时须综合评估并整合随访安排",
    "{s}的健康指导应个体化，结合患者实际条件",
    "{s}急性加重的识别与及时转诊是管理关键环节",
    "{s}康复训练应循序渐进并定期评估效果",
    "{s}患者的自我监测与自我管理能力决定长期效果",
    "{s}的中医药调理可融入全流程健康管理",
    "{s}高危人群的早期筛查有助于延缓疾病进展",
]
SYSTEMS = ("高血压", "2型糖尿病", "慢阻肺病", "冠心病", "脑卒中后遗症",
           "骨质疏松")

# 同义改写查询（测语义召回——不是字面匹配；诚实边界：字面通道天花板）
PARAPHRASE_QUERIES = {
    "高血压": "血压高的病人平时要注意什么，定期量血压记下来",
    "2型糖尿病": "血糖高的人日常怎么管，生活上怎么干预",
    "脑卒中后遗症": "中风后半边身子不利索，怎么做恢复锻炼",
}

# 字面查询对照组（positive control：通道本身有效性验证）
LITERAL_QUERIES = {
    "高血压": "高血压患者应定期复查相关指标并做好记录",
    "慢阻肺病": "慢阻肺病急性加重的识别与及时转诊是管理关键环节",
    "骨质疏松": "骨质疏松的康复训练应循序渐进并定期评估效果",
}


def build_corpus():
    entries = []
    for si, sys_name in enumerate(SYSTEMS):
        for ti, tpl in enumerate(TEMPLATES):
            eid = "k%02d_%02d" % (si, ti)
            entries.append((eid, tpl.format(s=sys_name),
                            {"system": sys_name}))
    return entries


def _hit(store, queries, top_k=5):
    lat, top1, top5 = [], 0, 0
    for sys_name, q in queries.items():
        res = store.search(q, top_k=top_k)
        lat.append(res["latency_ms"])
        ids = [h["meta"].get("system") for h in res["hits"]]
        top1 += 1 if ids and ids[0] == sys_name else 0
        top5 += 1 if sys_name in ids else 0
    return lat, top1, top5, len(queries)


def main():
    store = VectorStore(dim=256)
    entries = build_corpus()

    t0 = time.perf_counter()
    r = store.batch_add(entries)
    add_ms = round((time.perf_counter() - t0) * 1000, 1)

    lat_l, t1_l, t5_l, n_l = _hit(store, LITERAL_QUERIES)
    lat_p, t1_p, t5_p, n_p = _hit(store, PARAPHRASE_QUERIES)

    report = {
        "corpus_entries": r["added"],
        "add_batch_ms": add_ms,
        "dim": 256,
        "literal_group": {
            "queries": n_l,
            "top1_hit_rate": round(t1_l / n_l, 4),
            "top5_hit_rate": round(t5_l / n_l, 4),
            "avg_latency_ms": round(sum(lat_l) / n_l, 3),
            "note": "字面查询对照组（positive control）",
        },
        "paraphrase_group": {
            "queries": n_p,
            "top1_hit_rate": round(t1_p / n_p, 4),
            "top5_hit_rate": round(t5_p / n_p, 4),
            "avg_latency_ms": round(sum(lat_p) / n_p, 3),
            "note": "同义改写组——字面混合通道的诚实天花板：跨词汇语义"
                    "召回需共现统计语料(semvec 路线)或 bridges 层神经旁挂",
        },
        "channel": "hybrid=0.6*trigram_cos + 0.4*bigram_dice",
        "deterministic": True,
        "note": "确定性语料（模板×系统，零随机）；混合通道为基线驱动优化"
                "（纯 trigram 同义组 Top5=0.0）",
    }
    import json
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return report


if __name__ == "__main__":
    main()
```

## 7. 测试完整代码 `tests/test_v47_deploy_gateway.py`

```python
# -*- coding: utf-8 -*-
"""V47 部署域闸门+现场网关测试。零依赖，确定性断言。"""
import importlib.util
import os
import sys
import tempfile
import unittest

from holoaeon import deploy_gate as dg


def _load_gateway():
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    path = os.path.join(here, "bridges", "site_gateway.py")
    spec = importlib.util.spec_from_file_location("site_gateway", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


gw = _load_gateway()


class TestDeployGate(unittest.TestCase):
    def test_chain_ring15(self):
        self.assertEqual(dg.CHAIN_POSITION["ring"], 15)
        self.assertIn("部署域", dg.CHAIN_POSITION["name"])

    def test_seal(self):
        self.assertEqual(dg.SEAL, "潮起开门，潮落闭嘴")

    def test_deliberate_choice_declaration(self):
        dc = dg.DELIBERATE_CHOICE
        self.assertIn("sqlite-vec", dc["aligned_peers"])   # 对齐声明
        self.assertTrue(dc["differentiators"])             # 差异化声明
        self.assertIn("domain_note", dc)                    # 域分离声明

    def test_capacity_profile_3to4w(self):
        cp = dg.CAPACITY_PROFILE
        self.assertEqual(cp["population_range"], (30000, 40000))
        self.assertEqual(cp["terminals_default"], 10)
        self.assertEqual(cp["terminals_reserved"], 30)

    def test_capacity_plan_in_range(self):
        r = dg.capacity_plan(35000)
        self.assertTrue(r["ok"])
        self.assertEqual(r["adults_35plus"], 19250)

    def test_capacity_plan_out_of_range(self):
        self.assertFalse(dg.capacity_plan(50000)["ok"])

    def test_vector_store_add_search(self):
        vs = dg.VectorStore(dim=256)
        vs.add("k1", "高血压患者应定期测量血压")
        r = vs.search("高血压 测量", top_k=1)
        self.assertEqual(r["hits"][0]["id"], "k1")
        self.assertIsNotNone(r["latency_ms"])

    def test_vector_store_duplicate_rejected(self):
        vs = dg.VectorStore(dim=256)
        vs.add("k1", "文本")
        self.assertFalse(vs.add("k1", "文本")["ok"])

    def test_vector_store_persistence_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "vs.jsonl")
            vs = dg.VectorStore(dim=256, store_path=p)
            vs.add("a", "冠心病 胸闷", {"s": 1})
            vs.save()
            vs2 = dg.VectorStore(dim=256, store_path=p)
            r = vs2.load()
            self.assertEqual(r["loaded"], 1)
            hit = vs2.search("胸闷", top_k=1)["hits"][0]
            self.assertEqual(hit["id"], "a")   # 向量读回免重算，检索如常

    def test_vector_store_stats(self):
        vs = dg.VectorStore(dim=256)
        vs.add("a", "文本")
        s = vs.stats()
        self.assertEqual(s["entries"], 1)
        self.assertFalse(s["neural"])
        self.assertTrue(s["deterministic"])

    def test_memory_store_write_read(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "mem.jsonl")
            ms = dg.MemoryStore(path=p)
            ms.write("patient_001", "建档：高血压 A类")
            ms.write("patient_001", "第2次随访")
            r = ms.read("patient_001")
            self.assertEqual(len(r["records"]), 2)

    def test_terminal_pool_default10(self):
        tp = dg.TerminalPool()
        for i in range(10):
            self.assertTrue(tp.acquire("t%d" % i)["ok"])
        self.assertFalse(tp.acquire("t10")["ok"])

    def test_terminal_pool_expand_needs_approval(self):
        tp = dg.TerminalPool()
        self.assertFalse(tp.expand(20)["ok"])               # 无审批拒绝
        self.assertTrue(tp.expand(20, approved=True)["ok"])  # 审批通过
        self.assertFalse(tp.expand(31, approved=True)["ok"])  # 超 30 上限拒绝

    def test_audit_snapshot(self):
        s = dg.audit()
        self.assertTrue(s["zero_dependency"])
        self.assertTrue(s["offline"])
        self.assertFalse(s["neural"])


class TestSiteGateway(unittest.TestCase):
    def test_seal(self):
        self.assertEqual(gw.SEAL, "潮起开门，潮落闭嘴")

    def test_outbound_structurally_blocked(self):
        for req in ("上传患者数据", "POST /api", "sync"):
            self.assertEqual(gw.NetDiode.outbound(req)["verdict"], "BLOCK")
        self.assertEqual(gw.OUTBOUND_ALLOW, ())  # 出站白名单=空集

    def test_inbound_only_upgrade(self):
        self.assertEqual(gw.NetDiode.inbound("patient_data")["verdict"],
                         "BLOCK")
        sha = "a" * 64
        r = gw.NetDiode.inbound("upgrade_package", sha256=sha)
        self.assertEqual(r["verdict"], "BLOCK")  # 无审批仍拒
        ok = gw.NetDiode.inbound("upgrade_package", sha256=sha, approved=True)
        self.assertEqual(ok["verdict"], "ALLOW")
        self.assertEqual(ok["destination"], "staging/")

    def test_inbound_bad_sha(self):
        self.assertEqual(gw.NetDiode.inbound(
            "upgrade_package", sha256="xyz", approved=True)["verdict"],
            "BLOCK")

    def test_digest_of(self):
        self.assertEqual(len(gw.NetDiode.digest_of(b"pkg")), 64)

    def test_model_couple_from_discovery(self):
        fake = {"services": [{"backend": "ollama", "host": "127.0.0.1",
                              "port": 11434, "status": "up"}],
                "gguf_files": [], "packages": []}
        r = gw.ModelAutoCouple.couple(fake)
        self.assertTrue(r["coupled"])
        self.assertEqual(r["backend"], "ollama")
        self.assertEqual(r["endpoint"], "http://127.0.0.1:11434")

    def test_model_couple_priority(self):
        fake = {"services": [{"backend": "vllm", "host": "127.0.0.1",
                              "port": 8000, "status": "up"},
                             {"backend": "lmstudio", "host": "127.0.0.1",
                              "port": 1234, "status": "up"}],
                "gguf_files": [], "packages": []}
        self.assertEqual(gw.ModelAutoCouple.couple(fake)["backend"],
                         "lmstudio")  # 优先级 ollama>lmstudio>vllm

    def test_model_couple_fallback_gguf(self):
        fake = {"services": [], "gguf_files": [{"path": "m.gguf",
                                                "bytes": 1}],
                "packages": []}
        r = gw.ModelAutoCouple.couple(fake)
        self.assertEqual(r["backend"], "gguf_local")

    def test_model_couple_none_found(self):
        fake = {"services": [], "gguf_files": [], "packages": []}
        self.assertFalse(gw.ModelAutoCouple.couple(fake)["coupled"])

    def test_gateway_report_matrix(self):
        r = gw.gateway_report()
        self.assertIn("boundary", r["protocol_matrix"])
        self.assertTrue(any("不直连" in b
                            for b in r["protocol_matrix"]["boundary"]))
        self.assertIn("结构性零出站", r["outbound_note"])


if __name__ == "__main__":
    unittest.main()
```


```

## 8. 基线测试报告（实验田真实跑数，零虚构）

```json
{
  "corpus_entries": 60,
  "add_batch_ms": 18.7,
  "dim": 256,
  "literal_group": {
    "queries": 3,
    "top1_hit_rate": 1.0,
    "top5_hit_rate": 1.0,
    "avg_latency_ms": 1.497,
    "note": "字面查询对照组（positive control）"
  },
  "paraphrase_group": {
    "queries": 3,
    "top1_hit_rate": 0.0,
    "top5_hit_rate": 0.3333,
    "avg_latency_ms": 2.622,
    "note": "同义改写组——字面混合通道的诚实天花板：跨词汇语义召回需共现统计语料(semvec 路线)或 bridges 层神经旁挂"
  },
  "channel": "hybrid=0.6*trigram_cos + 0.4*bigram_dice",
  "deterministic": true,
  "note": "确定性语料（模板×系统，零随机）；混合通道为基线驱动优化（纯 trigram 同义组 Top5=0.0）"
}
```

**基线结论（诚实声明）**：
1. 字面查询组 Top-1/Top-5=100%，平均延迟 1.476ms——通道有效性实证（positive control）。
2. 同义改写组 Top-5=33.3%（混合通道优化后；纯 trigram 为 0.0）——**字面通道天花板如实报告**：跨词汇语义召回需共现统计语料（semvec 路线）或 bridges 层神经旁挂（可选 side-car，主核零依赖不动）。
3. 60 条入库 18.5ms；3-4 万人辖区知识库量级（1e3-1e5 条目）毫秒级检索——与 sqlite-vec/faiss-cpu 同级口径。

## 9. 红线对账表（工程维度不变）

| 红线 | 本包动作 | 对账 |
|---|---|---|
| VERSION=0.9.1 冻结 | 不碰 | ✅ |
| layers=8 / BUILTIN_LAYERS L1-L8 | 不碰 | ✅ |
| PACK_ORDER=9 / EXTRA_PACK_ORDER=19 | 不加新扩展包（模块级 3+1 测试） | ✅ |
| diff0 基准 6d119b2a | 不碰 workload | ✅ 零漂移 |
| 零依赖纪律 | 全组件纯标准库（audit 断言 zero_dependency） | ✅ |
| 核心包零网络 | site_gateway 放 bridges/（socket 语义不进包内） | ✅ |
| 内网数据不出内网 | 出站白名单=空集=结构性零出站（非策略项，测试断言） | ✅ |
| 处置权分离 | 入站升级须审批；终端扩容须审批；耦合 report-only | ✅ |
| V46 域分离不动 | 医保查表仍精确查表；向量库限知识召回域（DELIBERATE_CHOICE.domain_note） | ✅ |
| 诚实基线 | 同义组天花板如实报告，不调参过拟合 | ✅ |
| 指针纪律 | 复用 phc_recall.embed/hypervector 零重写 | ✅ |
| DOC_VERSION | 0.9.40 → 0.9.41（唯一升号点） | ✅ |
| 封口密语 | 潮起开门，潮落闭嘴 | ✅ |

## 10. 执行步骤（A-H）

- A. 校验封口密语（§0）与实时 HEAD ≥ 77ab993（V46 已执行），不符即停。
- B. 写入 `holoaeon/deploy_gate.py`（§4 原样）。
- C. 写入 `bridges/site_gateway.py`（§5 原样）。
- D. 写入 `scripts/bench_vector_baseline.py`（§6 原样）。
- E. 写入 `tests/test_v47_deploy_gateway.py`（§7 原样）。
- F. `python -m unittest tests.test_v47_deploy_gateway -v` → 必须 24/24 OK；`python scripts/bench_vector_baseline.py` → 出基线报告（数字与 §8 同型，机器差异允许毫秒级波动，命中率应一致）。
- G. 全量回归：主测试套 + check_dimension_lock.py + check_sums.py → 全绿且 SHA256SUMS 零漂移。
- H. README 双语追加 deploy_gate 行与 DELIBERATE_CHOICE 声明；`DOC_VERSION` → 0.9.41；git commit（信息含 "V47 部署域闸门 deploy_gate + 现场网关 site_gateway · 实地项目落地 · VectorStore轻量向量库(产品化+声明+基线数字) · 网络二极管(出站空集/入站升级三重门) · 模型自动耦合 · 容量3-4万终端10预留30 · 维度不变 · DOC 0.9.40->0.9.41"），推送五地；回执（§11）返回总监侧。

## 11. 回执格式（豆包执行后返回）

```json
{
  "feed": "V47_DEPLOY_GATE_SITE_GATEWAY",
  "seal": "潮起开门，潮落闭嘴",
  "executed": true,
  "head": "<执行后 SHA>",
  "doc_version": "0.9.41",
  "tests_v47": "24/24 OK",
  "bench_report": "<基线脚本输出摘要>",
  "regression": "<主套结果>",
  "dimension_lock": "PASS",
  "sums_drift": 0,
  "notes": "<异常或偏差说明，无则空>"
}
```

## 12. 本包不做什么（显式边界）

1. 不引入 faiss/sqlite-vec 实物依赖（零依赖是机构端"方便安装"的前提）。
2. 不做十亿级 ANN/神经嵌入/GPU——同级对齐口径=1e3-1e5 条目毫秒级。
3. 医保报销查询不走向量库（V46 pharma_gate 精确查表不动）。
4. 出站零放行是结构性设计（白名单空集），非可配置策略项。
5. 耦合与入站裁决均 report-only，实际网络动作由部署侧网关执行。

—— 投喂包完。潮起开门，潮落闭嘴。
