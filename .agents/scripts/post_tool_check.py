#!/usr/bin/env python3
"""
PostToolUse fast syntax/format check (.agents/hooks.json).
Supports both `toolCall` (Antigravity) and `tool_name`/`tool_input` (generic hook) payloads.
Outputs `{}` on stdout per PostToolUse hook contract.
"""

import json
import os
import py_compile
import shutil
import subprocess
import sys

FILE_TOOLS = {"write_file", "edit_file", "write", "edit", "multi_edit", "create_file"}


def extract_call(data: dict) -> tuple[str, dict]:
    if isinstance(data.get("toolCall"), dict):
        tc = data["toolCall"]
        return str(tc.get("name") or "").lower(), tc.get("args") or {}
    return str(data.get("tool_name") or data.get("name") or "").lower(), (
        data.get("tool_input") or data.get("args") or {}
    )


def main() -> int:
    try:
        data = json.load(sys.stdin)
    except Exception:
        sys.stdout.write("{}")
        return 0

    name, args = extract_call(data)

    if name in FILE_TOOLS:
        path = str(args.get("Path") or args.get("file_path") or args.get("path") or "")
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
