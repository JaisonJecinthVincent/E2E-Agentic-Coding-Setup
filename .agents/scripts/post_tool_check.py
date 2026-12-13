#!/usr/bin/env python3
"""
PostToolUse fast syntax/format check for Antigravity (.agents/hooks.json).
Outputs `{}` on stdout per Antigravity PostToolUse hook contract.
"""

import json
import os
import py_compile
import shutil
import subprocess
import sys


def main() -> int:
    try:
        data = json.load(sys.stdin)
    except Exception:
        sys.stdout.write("{}")
        return 0

    tool_call = data.get("toolCall") or {}
    name = tool_call.get("name", "")
    args = tool_call.get("args") or {}

    if name in ("write_file", "edit_file"):
        path = str(args.get("Path") or "")
        if path and os.path.isfile(path):
            lower = path.lower()
            if lower.endswith(".py"):
                try:
                    py_compile.compile(path, doraise=True)
                except py_compile.PyCompileError as exc:
                    sys.stderr.write(f"[post-tool-check] Python syntax error: {exc}\n")
                ruff = shutil.which("ruff")
                if ruff:
                    subprocess.run([ruff, "check", "--quiet", path], check=False)
            elif lower.endswith(".go"):
                gofmt = shutil.which("gofmt")
                if gofmt:
                    subprocess.run([gofmt, "-w", path], check=False)
            elif lower.endswith(".json"):
                try:
                    with open(path, "r", encoding="utf-8") as fh:
                        json.load(fh)
                except Exception as exc:
                    sys.stderr.write(f"[post-tool-check] JSON validation error in {path}: {exc}\n")

    sys.stdout.write("{}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
