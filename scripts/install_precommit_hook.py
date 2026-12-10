#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""P38-A pre-commit 钩子安装器（R20-A3）

把纳入版本管理的 launcher 源件 `scripts/hooks/pre-commit` 安装到
`.git/hooks/pre-commit`（本地钩子目录不入库，故需一次性安装；克隆/换机后
重跑本脚本即可）。阻断逻辑与复算口径在 `scripts/precommit_sums_check.py`，
本安装器只做拷贝与可执行位设置，不含判定规则。

用法：
    python scripts/install_precommit_hook.py

零依赖纯标准库。封口密语：潮起开门，潮落闭嘴。
"""
import io
import os
import stat
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SOURCE = os.path.join(HERE, "hooks", "pre-commit")
TARGET = os.path.join(ROOT, ".git", "hooks", "pre-commit")
CHECKER = os.path.join(HERE, "precommit_sums_check.py")


def main(argv):
    if not os.path.exists(SOURCE):
        print(f"[安装失败] launcher 源件缺失：{SOURCE}", file=sys.stderr)
        return 1
    if not os.path.exists(CHECKER):
        print(f"[安装失败] 阻断脚本缺失：{CHECKER}", file=sys.stderr)
        return 1

    with io.open(SOURCE, encoding="utf-8", errors="ignore") as fh:
        content = fh.read()

    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    with io.open(TARGET, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(content)
    # 可执行位（POSIX；Windows NTFS 上 git 忽略 filemode，launcher 由 bash 执行）
    try:
        os.chmod(TARGET, os.stat(TARGET).st_mode | stat.S_IEXEC | stat.S_IXGRP | stat.S_IXOTH)
    except OSError:
        pass

    print(f"[P38-A] 钩子已安装：{os.path.relpath(TARGET, ROOT)}")
    print(f"[P38-A] 阻断脚本：{os.path.relpath(CHECKER, ROOT)}")
    print("[P38-A] 验证：暂存在册元文件后 `git commit`，SUMS 未重建应被拒绝。")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
