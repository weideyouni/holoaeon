# -*- coding: utf-8 -*-
"""V104 升版文本改写器（幂等）：spec.py DOC_VERSION + 四份测试硬钉。

用法：python scripts/_fangji_v104_apply_text.py [--dry]
"""
from __future__ import annotations

import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = "0.9.103"
NEW = "0.9.104"
NEW_NOTE = "V104 同批重钉（0.9.103→0.9.104；唯一精确权威点在 spec.py）"
OLD_NOTE = "FG-V3 同批重钉（0.9.102→0.9.103；唯一精确权威点在 spec.py）"

SPEC_V104_SEG = (
    'DOC_VERSION = "0.9.104"  # V104（方剂速查插件挂载与四对账收口批·2026-11-29）：纯增量旁挂 '
    "fangji_speedlook 领域包（EXTRA_PACK_ORDER 19→20；不改变 25 智能体/47 技能/9 域包与 G15）；"
    "本机主套单命令实测 2444 与旧叙事 2415+11+21=2447 如实并列、不取大不取小；"
    "复算清单按重建实测条数重钉；V103 及更早历史见下条原注释。"
)

TESTS = [
    ("tests/test_v22_eng_skills.py", 'self.assertEqual(DOC_VERSION, "%s")' % OLD),
    ("tests/test_v64_hangover_zero.py", 'self.assertEqual(spec.DOC_VERSION, "%s")' % OLD),
    ("tests/test_v70_prehistory_criteria.py", 'self.assertEqual(spec.DOC_VERSION, "%s")' % OLD),
    ("tests/test_v84_tautology_golden_watch.py", 'self.assertEqual(spec.DOC_VERSION, "%s")' % OLD),
]


def _read(p):
    return io.open(os.path.join(ROOT, p), encoding="utf-8", newline="").read()


def _write(p, s):
    with io.open(os.path.join(ROOT, p), "w", encoding="utf-8", newline="") as f:
        f.write(s)


def patch_spec(dry=False):
    p = "holoaeon/spec.py"
    s = _read(p)
    if 'DOC_VERSION = "%s"' % NEW in s:
        return "spec: already %s" % NEW
    tag = 'DOC_VERSION = "%s"  # ' % OLD
    i = s.index(tag)
    j = s.index("\n", i)
    old_line = s[i:j]
    rest = old_line[len(tag):]  # "V103（...）..."
    new_block = SPEC_V104_SEG + "\n# " + rest
    s = s[:i] + new_block + s[j:]
    if not dry:
        _write(p, s)
    return "spec: %s -> %s (history preserved as comment line)" % (OLD, NEW)


def patch_test(p, expr, dry=False):
    s = _read(p)
    old = expr + "  # " + OLD_NOTE
    new = expr.replace(OLD, NEW) + "  # " + NEW_NOTE
    if new in s:
        return "%s: already" % p
    if old not in s:
        raise RuntimeError("%s: anchor not found" % p)
    s = s.replace(old, new, 1)
    if not dry:
        _write(p, s)
    return "%s: pinned %s" % (p, NEW)


def main():
    dry = "--dry" in sys.argv
    print(patch_spec(dry))
    for p, expr in TESTS:
        print(patch_test(p, expr, dry))
    s = _read("holoaeon/spec.py")
    import re

    m = re.search(r'DOC_VERSION\s*=\s*"([^"]+)"', s)
    print("READBACK DOC_VERSION =", m.group(1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
