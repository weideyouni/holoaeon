# -*- coding: utf-8 -*-
"""拼接 fashion_vocab 分段逐字稿为单一 Markdown，并输出字数核验。"""
import json
import re
import hashlib
from pathlib import Path

BASE = Path(r"F:\doubaowork\holoaeon\reports\fashion_vocab")
OUT = BASE / "穿搭词库的解剖课_万字导学播客逐字稿.md"
CJK = re.compile(r"[\u4e00-\u9fff]")

segs = sorted(BASE.glob("seg*.md"), key=lambda p: p.name)
TS = re.compile(r"【(\d+):(\d+):(\d{2})–")


def fix_ts(text: str) -> str:
    """把 2:4:00 这类时间轴规范成 2:04:00，保证全稿格式一致。"""
    return TS.sub(lambda m: "【%s:%02d:%s–" % (m.group(1), int(m.group(2)), m.group(3)), text)


parts = []
rows = []
for i, p in enumerate(segs):
    raw = p.read_text(encoding="utf-8")
    text = fix_ts(raw).strip("\n")
    if text != raw.strip("\n"):
        p.write_text(text + "\n", encoding="utf-8")
    # 段间用分隔线 + 空行，保持章节标题层级连续
    parts.append(text)
    rows.append({"file": p.name, "chars": len(text), "cjk": len(CJK.findall(text))})

body = "\n\n---\n\n".join(parts) + "\n"
OUT.write_text(body, encoding="utf-8")

total_cjk = len(CJK.findall(body))
summary = {
    "output": str(OUT),
    "bytes": OUT.stat().st_size,
    "chars": len(body),
    "cjk": total_cjk,
    "sha256_16": hashlib.sha256(body.encode("utf-8")).hexdigest()[:16],
    "segments": rows,
    "meets_28000": total_cjk >= 28000,
}
(BASE / "stitch_report.json").write_text(
    json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
)
print(json.dumps(summary, ensure_ascii=False, indent=2))
