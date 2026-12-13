#!/usr/bin/env python3
"""
PreToolUse deterministic safety & governance guard (.agents/hooks.json).
Supports both `toolCall` (Antigravity) and `tool_name`/`tool_input` (generic hook) payloads.
Reads hook JSON from stdin and emits {"decision": "allow"|"deny"|"ask", "reason": ...}.
"""

import json
import re
import sys

DESTRUCTIVE_PATTERNS = [
    r"(?i)\brm\s+-rf\s+[/\\.]",
    r"(?i)\bgit\s+push\s+(--force|-f)\b",
    r"(?i)\bDROP\s+(TABLE|DATABASE|SCHEMA)\b",
    r"(?i)\bTRUNCATE\s+TABLE\b",
]

PROTECTED_PATH_PATTERNS = [
    r"(^|[\\/])db[\\/]migrations[\\/]",
    r"(^|[\\/])\.github[\\/]workflows[\\/]",
    r"(^|[\\/])docs[\\/]security[\\/]",
    r"(^|[\\/])baseline\.json$",
    r"(^|[\\/])tests[\\/]",
]

SUPPRESSION_RE = re.compile(r"(nosemgrep|gitleaks:allow|trivy:ignore)", re.IGNORECASE)
VULN_ID_RE = re.compile(r"VULN-\d{4}-\d{4}")


CMD_TOOLS = {"run_command", "bash", "execute_command", "terminal"}
FILE_TOOLS = {"write_file", "edit_file", "write", "edit", "multi_edit", "create_file"}


def out(decision: str, reason: str = "") -> int:
    payload = {"decision": decision}
    if reason:
        payload["reason"] = reason
    sys.stdout.write(json.dumps(payload))
    return 0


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
        return out("allow")

    name, args = extract_call(data)

    if name in CMD_TOOLS:
        cmd = str(args.get("CommandLine") or args.get("command") or args.get("cmd") or "")
        for pat in DESTRUCTIVE_PATTERNS:
            if re.search(pat, cmd):
                return out("deny", f"Blocked destructive command matching `{pat}` per .agents/hooks.json")
        # Enforce Conventional Commit format on inline `git commit -m "..."`
        m = re.search(r"""\bgit\s+commit\b[^;\n]*?\s-m\s+(?:"([^"]+)"|'([^']+)')""", cmd)
        if m:
            msg = (m.group(1) or m.group(2) or "").strip()
            first_line = msg.splitlines()[0] if msg else ""
            if not re.match(r"^(feat|fix|test|refactor|chore|docs|ci|build|perf)(\([a-z0-9._/-]+\))?!?:\s+\S+", first_line):
                return out(
                    "deny",
                    "Commit message must follow Conventional Commits: <type>(<scope>): <summary> (feat|fix|test|refactor|chore|docs|ci|build|perf).",
                )
        return out("allow")

    if name in FILE_TOOLS:
        path = str(args.get("Path") or args.get("file_path") or args.get("path") or "")
        norm_path = path.replace("/", "\\")

        # Block .env and .env.* writes (allow .env.example)
        if re.search(r"(^|[\\/])\.env(\.[^\\/]+)?$", norm_path, re.IGNORECASE) and not norm_path.lower().endswith(".env.example"):
            return out("deny", "Blocked write to .env* secret file per .agents/hooks.json")

        # Check inline suppressions without a linked VULN-YYYY-NNNN ID
        text_blobs = [
            str(args.get("Content") or args.get("content") or ""),
            str(args.get("Replacement") or args.get("new_string") or ""),
        ]
        for edit in args.get("Edits") or args.get("edits") or []:
            if isinstance(edit, dict):
                text_blobs.append(str(edit.get("Replacement") or edit.get("new_string") or ""))
        combined = "\n".join(text_blobs)
        if SUPPRESSION_RE.search(combined) and not VULN_ID_RE.search(combined):
            return out(
                "deny",
                "Inline scanner suppressions require a linked VULN-YYYY-NNNN ID and docs/security/waivers.json entry.",
            )

        # Require explicit authorization for protected governance/test/migration paths
        for pat in PROTECTED_PATH_PATTERNS:
            if re.search(pat, norm_path, re.IGNORECASE):
                return out("ask", f"Protected path edit ({norm_path}) requires explicit authorization.")

    return out("allow")


if __name__ == "__main__":
    sys.exit(main())
