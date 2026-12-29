#!/usr/bin/env python3
"""PreToolUse guard for MCP tools (matcher: mcp__.*).

Blocks destructive SQL mutations (DROP, TRUNCATE, ALTER, unbounded DELETE/UPDATE)
unless explicitly reviewed outside MCP. Exits 0 to allow, 2 to block.
"""
import json
import re
import sys

BLOCK_RULES = [
    ("sql_drop", re.compile(r"\bDROP\s+(?:TABLE|DATABASE|SCHEMA|INDEX|VIEW)\b", re.I)),
    ("sql_truncate", re.compile(r"\bTRUNCATE\s+(?:TABLE\s+)?\w+", re.I)),
    ("sql_alter", re.compile(r"\bALTER\s+(?:TABLE|DATABASE|SCHEMA)\b", re.I)),
    ("sql_delete_no_where", re.compile(r"\bDELETE\s+FROM\s+\w+(?!.*\bWHERE\b)", re.I | re.S)),
    ("sql_update_no_where", re.compile(r"\bUPDATE\s+\w+\s+SET\b(?!.*\bWHERE\b)", re.I | re.S)),
]


def collect_strings(obj):
    out = []
    if isinstance(obj, str):
        out.append(obj)
    elif isinstance(obj, dict):
        for v in obj.values():
            out.extend(collect_strings(v))
    elif isinstance(obj, list):
        for item in obj:
            out.extend(collect_strings(item))
    return out


def main():
    raw = sys.stdin.read().strip()
    if not raw:
        return 0
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        return 0

    tool_name = str(payload.get("tool_name", "")) if isinstance(payload, dict) else ""
    if tool_name and not tool_name.startswith("mcp__"):
        return 0

    texts = collect_strings(payload.get("tool_input", {})) if isinstance(payload, dict) else []
    hits = []
    for txt in texts:
        for rule_name, pat in BLOCK_RULES:
            if pat.search(txt):
                hits.append(rule_name)

    if hits:
        uniq = sorted(set(hits))
        sys.stderr.write(f"MCP_READONLY_GUARD_BLOCKED tool={tool_name} rules={','.join(uniq)}\n")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
