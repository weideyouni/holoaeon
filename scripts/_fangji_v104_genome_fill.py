# -*- coding: utf-8 -*-
"""V104 基因回填：genome_dna.genesis.spec_sha256_measured + note 追加（幂等）。"""
from __future__ import annotations

import hashlib
import io
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPEC = os.path.join(ROOT, "holoaeon", "spec.py")
GD = os.path.join(ROOT, "data", "genome_dna.json")


def sha256(path):
    with io.open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def main():
    new_sha = sha256(SPEC)
    with io.open(GD, "r", encoding="utf-8") as fh:
        d = json.load(fh)
    g = d["genesis"]
    old = g["spec_sha256_measured"]
    if old == new_sha and "V104" in g["spec_sha256_note"]:
        print("already:", new_sha)
        return 0
    g["spec_sha256_measured"] = new_sha
    seg = (
        "\nV104（方剂速查插件挂载与四对账收口批·2026-11-29递版闭环补钉）："
        "spec.py 的 DOC_VERSION 0.9.103→0.9.104，原 V103 长注释降为独立历史注释行，"
        "整文件重钉 %s（前值 %s）。" % (new_sha, old)
    )
    if "V104" not in g["spec_sha256_note"]:
        g["spec_sha256_note"] = g["spec_sha256_note"].rstrip("\n") + seg
    with io.open(GD, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(d, ensure_ascii=False, indent=1, sort_keys=True) + "\n")
    print("measured:", old, "->", new_sha)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
