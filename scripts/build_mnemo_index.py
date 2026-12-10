# -*- coding: utf-8 -*-
"""AEON-MNEMO 营养池索引构建（规格 §4）。

复用 ``holoaeon.mnemo_salvage`` 的采集—蒸馏—自检链路，落两份数据资产：
· data/mnemo_pool_manifest.json      养分清单（卡片 + 关键词/领域索引 + digest）
· data/mnemo_keyword_glossary.json   受控词表（learning=False 基线）

纯标准库 / 零网络 / 零第三方 / 确定性可回放；本脚本不做向量海嵌入（完整链路委托
vector_sea_pack），只产出本地确定性索引与溯源指针。
"""
from __future__ import annotations

import argparse
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from holoaeon import mnemo_salvage as m  # noqa: E402

DATA = os.path.join(ROOT, "data")
MANIFEST = os.path.join(DATA, "mnemo_pool_manifest.json")
GLOSSARY = os.path.join(DATA, "mnemo_keyword_glossary.json")


def _write(path: str, obj: dict) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(obj, fh, ensure_ascii=False, indent=1)
        fh.write("\n")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="构建 AEON-MNEMO 营养池索引")
    parser.add_argument("--root", help="豆包工作区根目录（默认环境/本机 workspace）")
    args = parser.parse_args(argv)

    root = args.root or os.environ.get("DOUBAO_WORKSPACE") or \
        os.path.join(os.path.expanduser("~"), "AppData", "Local", "DoubaoWork",
                     "User Data", "Default", ".doubaowork", "agent_mode", "workspace")

    result = m.build(root, MANIFEST)
    pool = result["pool"]
    check = result["check"]

    gloss = m.glossary()
    _write(GLOSSARY, gloss)

    receipt = {
        "engine_id": m.ENGINE_ID,
        "version": m.VERSION,
        "evidence_class": m.EVIDENCE_CLASS,
        "manifest": {
            "cards": check["cards"],
            "domains": check["domains"],
            "keywords": check["keywords"],
            "pool_digest": pool["pool_digest"],
        },
        "glossary": {"count": gloss["count"], "corpus_sha": gloss["corpus_sha"]},
        "check": check,
    }
    print(json.dumps(receipt, ensure_ascii=False, indent=1))
    return 0 if check["verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
