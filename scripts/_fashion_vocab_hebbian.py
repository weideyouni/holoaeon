# -*- coding: utf-8 -*-
"""穿搭词库 × holoaeon.design_vocab.hebbian 确定性耦合探针。

纯标准库、不出网、不调 LLM。输入 part1-3.json（100 词 × 六字段 + 受控标签），
输出词—词共现权重、每词 Top-N 邻居、板块邻接矩阵与三套人群配方候选。

跑法：python F:\\doubaowork\\holoaeon\\scripts\\_fashion_vocab_hebbian.py
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import time

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE)

from holoaeon.design_vocab import hebbian  # noqa: E402

OUT_DIR = os.path.join(BASE, "reports", "fashion_vocab")
PARTS = ["part1.json", "part2.json", "part3.json"]
BOARDS = [
    "色彩与情绪色", "国际风格流派", "中式风格", "身材与效果词",
    "廓形与结构", "单品符号", "场景词", "方法论与平台黑话",
]


def load_items():
    items = []
    shas = {}
    for name in PARTS:
        path = os.path.join(OUT_DIR, name)
        with open(path, "rb") as fh:
            raw = fh.read()
        shas[name] = hashlib.sha256(raw).hexdigest()[:16]
        items.extend(json.loads(raw.decode("utf-8")))
    return items, shas


def integrity(items):
    idx = [it["i"] for it in items]
    words = [it["w"] for it in items]
    boards = [it["b"] for it in items]
    problems = []
    if len(items) != 100:
        problems.append(f"条目数={len(items)}，应为 100")
    if len(set(words)) != len(words):
        dup = [w for w in words if words.count(w) > 1]
        problems.append(f"词重复：{sorted(set(dup))}")
    if idx != list(range(1, 101)):
        problems.append("序号不连续或不从 1 起")
    missing = [b for b in BOARDS if b not in set(boards)]
    if missing:
        problems.append(f"缺板块：{missing}")
    tag_bad = [it["w"] for it in items if not it.get("t") or len(it["t"]) < 4]
    if tag_bad:
        problems.append(f"标签不足 4 个：{tag_bad}")
    seq_bad = [it["w"] for it in items if not all(it.get(k) for k in ("z", "l", "d", "y", "p", "c"))]
    if seq_bad:
        problems.append(f"六字段有缺：{seq_bad}")
    return problems


def main():
    items, shas = load_items()
    problems = integrity(items)

    # 词—词共现场：以"每个标签"为一份文档，文档内容=带该标签的全部词。
    # 于是 (词A,词B) 的权重 = 二者共享标签数 / 标签总数，纯可手算。
    tag_order = sorted({t for it in items for t in it["t"]})
    tag_docs = [[it["w"] for it in items if t in it["t"]] for t in tag_order]
    weights = hebbian.normalize(hebbian.cooccurrence(tag_docs))

    # 标签—标签共现场（副产品）：以"每个词"为一份文档，文档内容=该词标签集。
    tag_weights = hebbian.normalize(hebbian.cooccurrence([it["t"] for it in items]))

    # 每词邻居
    neigh = {}
    for it in items:
        neigh[it["w"]] = [[n, s] for n, s in hebbian.neighbors(it["w"], weights, top=4)]

    # 节点强度（入射权重之和）
    strength = {}
    for (a, b), w in weights.items():
        strength[a] = strength.get(a, 0.0) + w
        strength[b] = strength.get(b, 0.0) + w
    strength_rank = sorted(strength.items(), key=lambda kv: (-kv[1], kv[0]))

    # 标签词频
    tag_freq = {}
    for it in items:
        for t in it["t"]:
            tag_freq[t] = tag_freq.get(t, 0) + 1
    tag_rank = sorted(tag_freq.items(), key=lambda kv: (-kv[1], kv[0]))

    # 板块邻接矩阵
    word2board = {it["w"]: it["b"] for it in items}
    board_mat = {a: {b: 0 for b in BOARDS} for a in BOARDS}
    cross_edges = 0
    for (a, b), w in weights.items():
        ba, bb = word2board[a], word2board[b]
        board_mat[ba][bb] += 1
        board_mat[bb][ba] += 1
        if ba != bb:
            cross_edges += 1
    same_edges = len(weights) - cross_edges

    # 三套配方：种子词 + 二阶相似（共同邻居的余弦）＋标签重合度
    recipes = {
        "小个子通勤": ["小个子", "通勤", "显高/显腿长", "高腰线"],
        "微胖实穿": ["微胖/大码", "显瘦", "阔腿裤", "松紧结合"],
        "新中式旅拍": ["新中式", "马面裙", "旅行拍照", "改良旗袍"],
    }
    tagmap = {it["w"]: set(it["t"]) for it in items}
    recipe_out = {}
    for name, seeds in recipes.items():
        seed_tags = set()
        for s in seeds:
            seed_tags |= tagmap[s]
        scored = []
        for it in items:
            w = it["w"]
            sim = sum(hebbian.similarity(w, s, weights) for s in seeds)
            overlap = len(tagmap[w] & seed_tags) / float(len(seed_tags))
            score = round(0.65 * sim + 0.35 * overlap, 6)
            scored.append({"w": w, "b": it["b"], "sim": round(sim, 6),
                           "tag": round(overlap, 4), "score": score,
                           "seed": w in seeds})
        scored.sort(key=lambda d: (-d["score"], d["w"]))
        recipe_out[name] = scored[:12]

    result = {
        "meta": {
            "generated_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            "python": sys.version.split()[0],
            "module": "holoaeon.design_vocab.hebbian",
            "api": ["cooccurrence", "normalize", "similarity", "neighbors"],
            "inputs_sha16": shas,
            "items": len(items),
            "edges": len(weights),
            "docs_per_word": "每个词一条文档，文档内容=该词的受控标签集",
            "note": "权重=共同出现文档占比，按最大权归一到[0,1]，rounds=3；纯函数可复算",
        },
        "integrity": {"problems": problems, "ok": not problems},
        "stats": {
            "edges_total": len(weights),
            "cross_board_edges": cross_edges,
            "same_board_edges": same_edges,
            "cross_ratio": round(cross_edges / float(len(weights)), 4),
            "top_strength": [[w, round(s, 4)] for w, s in strength_rank[:15]],
            "top_tags": [[t, c] for t, c in tag_rank[:15]],
            "tag_vocab": len(tag_freq),
        },
        "board_matrix": board_mat,
        "neighbors": neigh,
        "weights": [[a, b, w] for (a, b), w in weights.items()],
        "tag_weights_top": [[a, b, w] for (a, b), w in sorted(tag_weights.items(), key=lambda kv: (-kv[1], kv[0]))[:30]],
        "recipes": recipe_out,
    }

    out_path = os.path.join(OUT_DIR, "hebbian_result.json")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(result, fh, ensure_ascii=False, indent=1)

    print("== 完整性 ==")
    print("problems:", problems if problems else "无")
    print("items=%d edges=%d tag_vocab=%d" % (len(items), len(weights), len(tag_freq)))
    print("cross_board=%d same_board=%d cross_ratio=%.4f" % (cross_edges, same_edges, cross_edges / float(len(weights))))
    print("\n== 节点强度 Top12 ==")
    for w, s in strength_rank[:12]:
        print("  %-12s %.4f  %s" % (w, s, word2board[w]))
    print("\n== 标签 Top12 ==")
    print("  " + " / ".join("%s(%d)" % (t, c) for t, c in tag_rank[:12]))
    print("\n== 邻居抽样 ==")
    for probe in ["美拉德", "新中式", "阔腿裤", "松弛感", "通勤", "显瘦", "平替", "马面裙"]:
        print("  %-8s -> %s" % (probe, ", ".join("%s(%.2f)" % (n, s) for n, s in hebbian.neighbors(probe, weights, top=4))))
    print("\n== 配方候选 ==")
    for name, lst in recipe_out.items():
        print("  [%s]" % name)
        for d in lst[:8]:
            print("     %-12s %.3f  sim=%.3f tag=%.2f %s" % (d["w"], d["score"], d["sim"], d["tag"], d["b"]))
    print("\nwritten ->", out_path)


if __name__ == "__main__":
    main()
