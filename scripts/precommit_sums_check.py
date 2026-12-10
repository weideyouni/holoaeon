#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""P38-A pre-commit 前置闸（R20-A3 修法 #3 / 基线 20261210 L54）

第一性原理：改在册元文件就必须同批重建 SHA256SUMS，闸在提交前置拦截，
不再做事后重建。SUMS 复算口径与 `scripts/check_sums.py` 完全同源（LF 归一化
文本 / 原字节二进制，规则唯一来源 .gitattributes），避免双套判定漂移。

阻断规则（硬阻断，退出码 1）：
  · SHA256SUMS 在册条目复算不一致 / 不可读 / 未跟踪 / 被忽略 → 拒绝提交，
    并在 reports/ 留下本地拒绝回执（不随本批提交，属运行期证据）。

提醒规则（v1 仅告警，退出码 0）：
  · 触碰敏感元文件（spec.py / 基因组 / claims 注册簿 / README / 清单）时，
    提示同批重钉 genome spec_sha256 与 claims source_sha16/verified_at。
    该链路的硬阻断待 #180 genome 三件套回填落地后再升级为阻断，本轮如实
    标注边界，不冒认已强制。

口径披露：本闸复算工作区（working tree）字节，与 check_sums 一致；staged
blob 与工作区不一致的极端情形不在 v1 口径内。git 不可用时按 check_sums
降级口径如实披露，不冒充通过。

零依赖纯标准库。封口密语：潮起开门，潮落闭嘴。
evidence_class=simulated，仿真≠证明，碳基终裁。
"""
import datetime
import io
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import check_sums  # noqa: E402 —— 同目录复算口径同源

SEAL = "潮起开门，潮落闭嘴"
REPORT_DIR = os.path.join(ROOT, "reports")

# 敏感元文件 → 同批必须联动重钉的项（v1 告警，非阻断）
SENSITIVE = {
    "holoaeon/spec.py": "spec.py 改动：同批必须重钉 genome spec_sha256（#180 链路）",
    "data/genome_dna.json": "genome_dna.json（含 asset_census）改动：同批必须重钉 genome 哈希",
    "data/claims_registry.json": "claims_registry.json 改动：同批必须重钉 source_sha16/verified_at",
    "reports/gate_fusion_v4.json": "gate_fusion_v4.json 改动：同批重建并回读回执",
    "reports/v3_gate.json": "v3_gate.json 改动：同批重建并回读回执",
    "README.md": "README 改动：同批过 readme_claims_check 回读闸",
    "README.zh-CN.md": "README.zh-CN 改动：同批过 readme_claims_check 回读闸",
    "SHA256SUMS": "清单改动：确认边界未扩、在册条目与工作区一致",
}


def _git_staged_files():
    """返回暂存区文件名集合；git 不可用返回 None。"""
    try:
        proc = subprocess.run(
            ["git", "-c", "core.quotepath=false", "diff", "--cached", "--name-only", "-z"],
            cwd=ROOT, capture_output=True, timeout=30,
        )
        if proc.returncode != 0:
            return None
        return set(x for x in proc.stdout.decode("utf-8", "replace").split("\0") if x)
    except Exception:  # noqa: BLE001 —— OSError / timeout 按不可用处理
        return None


def _advisory(staged):
    """敏感文件联动提醒；返回 (告警条数, 告警文本列表)。"""
    notes = []
    if staged is None:
        notes.append("git 不可用：敏感文件联动提醒降级为不判（如实披露）")
        return notes
    for rel, msg in SENSITIVE.items():
        if rel in staged:
            notes.append(f"[提醒] {rel} —— {msg}")
    return notes


def _write_reject_receipt(rep, staged):
    """写本地拒绝回执；回执本身是运行期证据，不要求在册。"""
    os.makedirs(REPORT_DIR, exist_ok=True)
    ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    receipt = {
        "schema": "PRECOMMIT-REJECT-V1.0",
        "seal": SEAL,
        "at": ts,
        "stage": "pre-commit",
        "reason": "SHA256SUMS 复算未通过：改在册元文件未同批重建清单",
        "staged_files": sorted(staged) if staged is not None else None,
        "verify": rep,
        "action": "rejected_before_commit",
        "action_note": "重建由批次流程执行；闸只阻断，不自动重建（追溯性不被掩盖）",
        "evidence_class": "simulated",
    }
    fp = os.path.join(REPORT_DIR, f"precommit_hook_reject_{ts}.json")
    with io.open(fp, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(receipt, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    return fp


def main(argv):
    staged = _git_staged_files()
    rep = check_sums.verify("SHA256SUMS", ROOT)

    for note in _advisory(staged):
        print(note, file=sys.stderr)

    if rep.get("ok"):
        print(f"[P38-A] SUMS 复算通过：{rep['total']} 条一致，放行。{SEAL}")
        return 0

    print("[P38-A] 提交被拒：在册清单与工作区不一致（改元文件未同批重建 SUMS）。", file=sys.stderr)
    for bad in rep.get("mismatches", []):
        print(f"  · mismatch {bad['file']} listed={bad['listed']} actual={bad['actual']}", file=sys.stderr)
    for bad in rep.get("unreadable", []):
        print(f"  · unreadable {bad['file']}: {bad['error']}", file=sys.stderr)
    for f in rep.get("untracked", []):
        print(f"  · untracked-in-sums {f}", file=sys.stderr)
    for f in rep.get("ignored", []):
        print(f"  · ignored-in-sums {f}", file=sys.stderr)
    print("处置：批次流程重建 SHA256SUMS 后重新提交；闸不自动重建。", file=sys.stderr)

    try:
        receipt = _write_reject_receipt(rep, staged)
        print(f"[P38-A] 拒绝回执已留：{os.path.relpath(receipt, ROOT)}", file=sys.stderr)
    except OSError as e:  # noqa: BLE001 —— 回执写失败不改变阻断结论
        print(f"[P38-A] 回执写入失败（不影响阻断）：{e}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
