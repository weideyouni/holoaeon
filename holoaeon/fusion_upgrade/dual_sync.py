# -*- coding: utf-8 -*-
"""B8 · 双仓开源同步：ivsa v1.2 插件（默认关闭）+ 双仓 SHA256SUMS 互认。

设计约束（与维度锁一致）：
  · 插件默认关闭：不显式 enable 时，宿主仍是 25 agents / 47 skills / 9 packs，
    ivsa 侧 21/21 自检也照常跑（"不装也能跑"）。
  · 许可分层：宿主 Apache-2.0，ivsa MPL-2.0；交换只走数据件（契约口径与 17 通道分组），
    不拷贝任何源码，避免 MPL 文件落进 Apache 仓。
  · 互认不靠同文件：两仓各自持有 SHA256SUMS，互认点是 17 通道分组（气/血/神/淋巴
    ↔ qi/blood/shen/lymph）的逐组数量相等，可分别从两侧本地数据件复算。
"""
from __future__ import annotations

import csv
import hashlib
import json
import os
from typing import Any, Dict, Iterable, List, Tuple

PLUGIN_ID = "SG-B8-IVSA-V1.2-PLUGIN"
PLUGIN_VERSION = "1.2"
BATCH = "B8"
EVIDENCE_CLASS = "simulated"

HOST = {"name": "holoaeon", "license": "Apache-2.0", "role": "host"}
GUEST = {"name": "integrative-rehab-vsa", "license": "MPL-2.0", "role": "guest"}

# 宿主维度契约（插件启用与否都不得改变）
DIMENSION_CONTRACT = {"agents": 25, "skills": 47, "packs": 9}

# 交换物：只允许读数据件，禁止源码拷贝
CAPABILITIES = (
    "channel_groups_17",
    "heartbeat_70_registry",
    "rehab_organs_11",
    "chronic_diseases_7",
    "rehab_cases_20",
    "capability_dimensions_147",
)

GROUP_ALIAS = {"气": "qi", "血": "blood", "神": "shen", "淋巴": "lymph"}
INTERFACE = {
    "holo": "data/channel_quota.csv",
    "ivsa": "data/meridian_channels_17.csv",
    "key": "group",
    "total": 17,
}

SUMS_EXCLUDES = (
    "SHA256SUMS",
    "data/dual_repo_sums.json",
    "data/B8_双仓开源同步票据.md",
    "reports/b8_dual_sync.json",
    "reports/b8_dual_sync_check.json",
    "reports/five_site_manifest.json",
    "data/B9_收口票据.md",
    "reports/b9_closeout.json",
    "reports/b9_closeout_check.json",
    "reports/ivsa_recon.json",
    # V4.4-B1 收尾：reports/v44_model_gateway_check.json 由 verify_v44 每次重写
    # （A11 记录 prev_run，天然非幂等），静态清单收录必红；与 b8/b9/five_site 同族
    # 归为「写型校验器自写回执」，清单与五地基线双向排除（five_site_dna.REPO_FILES 同步）。
    "reports/v44_model_gateway_check.json",
    # V4.4-B1 同批：reports/readme_claims_check.json 由 readme_claims_check.py 每次重写
    # （内含实测计数与逐行 MATCH/MISMATCH），静态清单收录必红，归运行期产物。
    "reports/readme_claims_check.json",
    # V78b · P0-B：以下 5 条是运行期产物（3 条未跟踪 + 2 条被 .gitignore 命中），
    # 云端 checkout 上不存在，入清单必红；排除与 check_sums 的 untracked/ignored
    # 判据双向配合——闸拦新增，清单不再收录存量。
    "reports/daily_baseline_20261103.md",
    "reports/daily_gate.json",
    "reports/daily_gate_20261103.json",
    "reports/feishu_fetch.json",
    "reports/feishu_v3_fetch.json",
    # FG-V3 followup：127 件历史投喂/回执入库后，build_sums 按 tracked 全集重建，
    # reports/ci_preflight.json 被 ci_preflight.py 每次运行重写（:56 DEFAULT_OUT），
    # 属运行期产物，入清单必红 → 与 v44/b8/b9/readme_claims 同族排除。
    "reports/ci_preflight.json",
    # V108 批次：reports/asset_census.json 由 scripts/asset_census.py 顶层 scandir
    # F:\doubaowork 派生，每次扫描随现状重生成、内容会漂（docstring 自述「本机留痕，
    # 不入 SHA256SUMS 清单」），与 ci_preflight/readme_claims 同族运行期产物排除。
    "reports/asset_census.json",
)


def canonical_digest(obj: Any) -> str:
    """对象 → 规范化 JSON 的 sha256（键序固定、紧凑分隔符、UTF-8）。"""
    text = json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def sha256_file(path: str) -> str:
    """原字节口径（ivsa 侧复算沿用原约定，保持对方仓清单语义不变）。"""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _binary_patterns(root: str) -> List[str]:
    """解析 .gitattributes 的 `*.xxx binary` 行 → 后缀清单（V78b，规则唯一来源）。"""
    out: List[str] = []
    p = os.path.join(root, ".gitattributes")
    if not os.path.isfile(p):
        return out
    with open(p, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) == 2 and parts[0].startswith("*.") and parts[1] == "binary":
                out.append(parts[0][2:])
    return out


def sha256_file_lf(path: str, binary_exts: Iterable[str] = ()) -> str:
    """V78b · P0-A：宿主清单口径——文本文件 CRLF→LF 后哈希，二进制原字节。

    与 scripts/check_sums.py 的 `_digest_file` 同一语义：两边各自解析同一份
    .gitattributes，规则只有一份，不互相硬编码（闸与重建器口径漂移即红）。
    """
    exts = set(binary_exts)
    name = os.path.basename(path)
    ext = name.rsplit(".", 1)[1].lower() if "." in name else ""
    with open(path, "rb") as f:
        raw = f.read()
    if ext not in exts:
        raw = raw.replace(b"\r\n", b"\n")
    return hashlib.sha256(raw).hexdigest()


def plugin_descriptor() -> Dict[str, Any]:
    """插件自描述：默认关闭、需显式启用、只读数据件。"""
    desc = {
        "plugin_id": PLUGIN_ID,
        "version": PLUGIN_VERSION,
        "batch": BATCH,
        "evidence_class": EVIDENCE_CLASS,
        "default_state": "disabled",
        "enabled_by_default": False,
        "requires_explicit_enable": True,
        "host": dict(HOST),
        "guest": dict(GUEST),
        "exchange_mode": "contract_and_data_only",
        "capabilities": list(CAPABILITIES),
        "interface": dict(INTERFACE),
        "dimension_contract": dict(DIMENSION_CONTRACT),
        "license_rule": "MPL-2.0 文件不进 Apache 仓；只读数据件，不拷源码",
        "note": "未 enable 时宿主 25/47/9 与 ivsa 21/21 均不受影响",
    }
    desc["seal"] = canonical_digest(desc)
    return desc


def load_plugin(enable: bool = False) -> Dict[str, Any]:
    """按需装载：默认返回 disabled 回执，绝不隐式启用。"""
    desc = plugin_descriptor()
    if not enable:
        return {
            "ok": True,
            "state": "disabled",
            "capabilities_loaded": 0,
            "capabilities_total": len(CAPABILITIES),
            "seal": desc["seal"],
            "note": "默认关闭；调用方未显式 enable",
        }
    return {
        "ok": True,
        "state": "enabled",
        "capabilities_loaded": len(CAPABILITIES),
        "capabilities_total": len(CAPABILITIES),
        "seal": desc["seal"],
        "note": "已显式启用，仅读数据件，不改宿主维度",
    }


def resolve_capability(name: str) -> Dict[str, Any]:
    """把能力名解析到具体只读数据件；未知能力直接拒绝。"""
    if name not in CAPABILITIES:
        raise KeyError("unknown_capability: %s" % name)
    return {"ok": True, "capability": name, "mode": "read_only_data"}


def read_groups(path: str, key: str = "group") -> Dict[str, int]:
    """按分组列统计行数（确定性，不依赖行序）。"""
    counts: Dict[str, int] = {}
    with open(path, "r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            group = (row.get(key) or "").strip()
            if not group:
                continue
            counts[group] = counts.get(group, 0) + 1
    return counts


def interface_check(holo_csv: str, ivsa_csv: str) -> Dict[str, Any]:
    """17 通道分组互认：中英分组别名归一后逐组数量相等。"""
    holo_raw = read_groups(holo_csv, INTERFACE["key"])
    ivsa = read_groups(ivsa_csv, INTERFACE["key"])
    mapped = {GROUP_ALIAS.get(k, k): v for k, v in holo_raw.items()}
    equal = mapped == ivsa and sum(mapped.values()) == INTERFACE["total"]
    return {
        "equal": bool(equal),
        "groups_holo_mapped": dict(sorted(mapped.items())),
        "groups_ivsa": dict(sorted(ivsa.items())),
        "total_holo": sum(mapped.values()),
        "total_ivsa": sum(ivsa.values()),
        "total_expected": INTERFACE["total"],
        "alias": dict(GROUP_ALIAS),
    }


def build_sums(root: str, files: Iterable[str]) -> List[str]:
    """生成 SHA256SUMS 行（`hex  relpath`，按路径字典序，排除清单自指项）。

    V78b · P0-A 起口径：文本文件 LF 归一化哈希（二进制按 .gitattributes 原字节），
    Windows CRLF 工作区与 Linux checkout 产出同一份清单——本地绿=云端绿。
    """
    binary_exts = _binary_patterns(root)
    lines: List[str] = []
    for rel in sorted(files):
        if rel in SUMS_EXCLUDES:
            continue
        abspath = os.path.join(root, rel.replace("/", os.sep))
        if not os.path.isfile(abspath):
            continue
        lines.append("%s  %s" % (sha256_file_lf(abspath, binary_exts), rel))
    return lines


def sums_digest(lines: Iterable[str]) -> str:
    """整份清单的摘要：行按序拼接，末尾补换行。"""
    text = "\n".join(list(lines)) + "\n"
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def parse_sums(text: str) -> List[Tuple[str, str]]:
    out: List[Tuple[str, str]] = []
    for line in text.splitlines():
        if not line.strip():
            continue
        digest, _, name = line.partition("  ")
        if len(digest) == 64 and name:
            out.append((digest, name))
    return out


def verify_sums(root: str, text: str, lf_caliber: bool = False) -> Dict[str, Any]:
    """按清单逐件复算：缺文件 / 多文件 / 哈希不符 / 字节不符。

    lf_caliber（V78b）：True 时文本按 LF 归一化口径复算（holoaeon 侧清单口径），
    默认 False 保持原字节口径（ivsa 侧沿用对方仓清单约定，语义不变）。
    """
    binary_exts = _binary_patterns(root) if lf_caliber else set()
    entries = parse_sums(text)
    missing, extra, bad_sha, bad_bytes = [], [], [], []
    names = set()
    for digest, name in entries:
        names.add(name)
        abspath = os.path.join(root, name.replace("/", os.sep))
        if not os.path.isfile(abspath):
            missing.append(name)
            continue
        got = (sha256_file_lf(abspath, binary_exts) if lf_caliber
               else sha256_file(abspath))
        if got != digest:
            bad_sha.append(name)
        if len(got) != len(digest):
            bad_bytes.append(name)
    for rel in sorted(build_sums(root, _walk_candidates(root))):
        if rel.split("  ", 1)[-1] not in names:
            extra.append(rel.split("  ", 1)[-1])
    return {
        "ok": not (missing or bad_sha),
        "checked": len(entries),
        "missing": missing,
        "extra": extra,
        "bad_sha256": bad_sha,
        "bad_bytes": bad_bytes,
    }


def _walk_candidates(root: str) -> List[str]:
    """给 verify 用：把根下受管目录扫成相对路径候选（只用于 extra 判定）。"""
    out: List[str] = []
    for top in ("data", "reports", os.path.join("holoaeon", "fusion_upgrade"),
                "tests_contract", "scripts"):
        base = os.path.join(root, top)
        if not os.path.isdir(base):
            continue
        for dirpath, _dirs, files in os.walk(base):
            for name in files:
                if not name.endswith((".py", ".json", ".csv", ".md")):
                    continue
                rel = os.path.relpath(os.path.join(dirpath, name), root)
                out.append(rel.replace(os.sep, "/"))
    return out


def license_layers() -> List[Dict[str, str]]:
    """许可分层清单：每行只归属一个仓与一种许可，无混用条目。"""
    return [
        {"repo": HOST["name"], "layer": "host_code", "license": "Apache-2.0",
         "allowed_in_guest": "no", "note": "宿主源码不得整包搬进 MPL 仓"},
        {"repo": HOST["name"], "layer": "host_data", "license": "Apache-2.0",
         "allowed_in_guest": "read_only", "note": "数据件只读引用，不落库"},
        {"repo": GUEST["name"], "layer": "guest_code", "license": "MPL-2.0",
         "allowed_in_host": "no", "note": "MPL 文件级 copyleft，禁止拷入 Apache 仓"},
        {"repo": GUEST["name"], "layer": "guest_data", "license": "MPL-2.0",
         "allowed_in_host": "digest_only", "note": "只取摘要与分组计数，不复制内容"},
        {"repo": "exchange", "layer": "interface", "license": "data-only",
         "allowed_in_host": "yes", "allowed_in_guest": "yes",
         "note": "17 通道分组口径，双方各自本地复算"},
    ]


def license_mixed(rows: Iterable[Dict[str, str]]) -> List[str]:
    """混用判定：同一行出现两种许可键，或标注双向允许却没写 data-only。"""
    bad: List[str] = []
    for row in rows:
        if row.get("allowed_in_host") == "yes" and row.get("allowed_in_guest") == "yes":
            if row.get("license") != "data-only":
                bad.append(row.get("layer", "?"))
        if row.get("license") not in ("Apache-2.0", "MPL-2.0", "data-only"):
            bad.append(row.get("layer", "?"))
    return bad
