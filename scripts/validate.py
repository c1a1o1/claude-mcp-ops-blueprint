#!/usr/bin/env python3
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def check_json(rel):
    with open(os.path.join(ROOT, rel), "r", encoding="utf-8") as f:
        data = json.load(f)
    assert isinstance(data, dict)


def check_fm(rel):
    with open(os.path.join(ROOT, rel), "r", encoding="utf-8") as f:
        txt = f.read()
    m = re.match(r"^---\n(.*?)\n---\n", txt, re.S)
    assert m and "name:" in m.group(1) and "description:" in m.group(1), f"Bad frontmatter: {rel}"


def main():
    check_json(".mcp.json")
    check_json(".claude/settings.json")
    for p in [
        ".claude/agents/code-reviewer.md",
        ".claude/agents/security-auditor.md",
        ".claude/agents/migration-planner.md",
        "skills/mcp-ops-triage/SKILL.md",
    ]:
        check_fm(p)

    guard = os.path.join(ROOT, "hooks/mcp-readonly-guard.py")
    allow = subprocess.run(
        [sys.executable, guard],
        input=json.dumps({"tool_name": "mcp__postgres__query", "tool_input": {"sql": "SELECT id FROM users LIMIT 10;"}}),
        text=True, capture_output=True,
    )
    assert allow.returncode == 0, f"SELECT should be allowed: {allow.stderr}"

    block_drop = subprocess.run(
        [sys.executable, guard],
        input=json.dumps({"tool_name": "mcp__postgres__query", "tool_input": {"sql": "DROP TABLE users;"}}),
        text=True, capture_output=True,
    )
    assert block_drop.returncode == 2 and "sql_drop" in block_drop.stderr, f"DROP should be blocked: {block_drop.returncode} {block_drop.stderr}"

    block_del = subprocess.run(
        [sys.executable, guard],
        input=json.dumps({"tool_name": "mcp__postgres__query", "tool_input": {"sql": "DELETE FROM orders;"}}),
        text=True, capture_output=True,
    )
    assert block_del.returncode == 2 and "sql_delete_no_where" in block_del.stderr, f"unbounded DELETE should be blocked: {block_del.returncode} {block_del.stderr}"
    print("claude-mcp-ops-blueprint: ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
