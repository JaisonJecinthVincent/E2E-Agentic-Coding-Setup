#!/usr/bin/env python3
"""
PreToolUse deterministic safety & governance guard for Antigravity (.agents/hooks.json).
Reads hook JSON from stdin and emits protojson {"decision": "allow"|"deny"|"ask", "reason": ...}.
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


def out(decision: str, reason: str = "") -> int:
    payload = {"decision": decision}
    if reason:
        payload["reason"] = reason
    sys.stdout.write(json.dumps(payload))
    return 0


def main() -> int:
    try:
        data = json.load(sys.stdin)
    except Exception:
        return out("allow")

    tool_call = data.get("toolCall") or {}
    name = tool_call.get("name", "")
    args = tool_call.get("args") or {}

    if name == "run_command":
        cmd = str(args.get("CommandLine") or "")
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

    if name in ("write_file", "edit_file"):
        path = str(args.get("Path") or "")
        norm_path = path.replace("/", "\\")

        # Block .env and .env.* writes (allow .env.example)
        if re.search(r"(^|[\\/])\.env(\.[^\\/]+)?$", norm_path, re.IGNORECASE) and not norm_path.lower().endswith(".env.example"):
            return out("deny", "Blocked write to .env* secret file per .agents/hooks.json")

        # Check inline suppressions without a linked VULN-YYYY-NNNN ID
        text_blobs = [str(args.get("Content") or ""), str(args.get("Replacement") or "")]
        for edit in args.get("Edits") or []:
            if isinstance(edit, dict):
                text_blobs.append(str(edit.get("Replacement") or ""))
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
