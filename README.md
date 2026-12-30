# Claude MCP Ops Blueprint

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Validator](https://img.shields.io/badge/self--test-python%20scripts%2Fvalidate.py-blue)](#verify)
[![Directory](https://img.shields.io/badge/Directory-freeclaudeskills.top-c85a32)](https://www.freeclaudeskills.top)

A **compositional Claude Code MCP & subagent blueprint** bundling a valid comment-free `.mcp.json` preset, a `PreToolUse` SQL/shell safety guard for `mcp__*` calls, three role-separated subagents, and an incident triage skill.

> Curated alongside the [Free Claude Skills Directory](https://www.freeclaudeskills.top) — explore verified MCP servers, subagents, and `CLAUDE.md` patterns.

## What's Inside

| Component | Path | Problem Solved |
|---|---|---|
| Clean MCP Preset | [`.mcp.json`](.mcp.json) | Valid RFC 8259 JSON preset for docs (Context7), browser (Playwright), and read-only Postgres using env vars |
| MCP Read-Only Guard | [`hooks/mcp-readonly-guard.py`](hooks/mcp-readonly-guard.py) | Blocks destructive SQL (`DROP`, `TRUNCATE`, unbounded `DELETE`, `ALTER`) before execution |
| Code Reviewer Subagent | [`.claude/agents/code-reviewer.md`](.claude/agents/code-reviewer.md) | Diff-focused review agent restricted to read-only inspection |
| Security Auditor Subagent | [`.claude/agents/security-auditor.md`](.claude/agents/security-auditor.md) | Auth, HMAC webhook, SQL injection, and secret boundary auditor |
| Migration Planner Subagent | [`.claude/agents/migration-planner.md`](.claude/agents/migration-planner.md) | Expand-contract schema change planner with rollback steps |
| MCP Ops Triage Skill | [`skills/mcp-ops-triage/SKILL.md`](skills/mcp-ops-triage/SKILL.md) | Structured incident triage playbook using read-only MCP queries |

## Quick Install

```bash
git clone https://github.com/c1a1o1/claude-mcp-ops-blueprint.git
cd claude-mcp-ops-blueprint
python3 scripts/validate.py
```

Set required environment variables before enabling Postgres MCP:

```bash
export READONLY_POSTGRES_URL="postgresql://readonly_user:PASSWORD@localhost:5432/app"
```

> **More in this category:** Browse **105+ free Claude MCP Servers** (848+ total in the directory) on [Free Claude Skills](https://www.freeclaudeskills.top/category/mcp-servers).

## Verify

```bash
python3 scripts/validate.py
```

## Live Setup Guide, Interactive Tools & More

- **Setup Guide & Overview**: [Free Claude Skills — claude-mcp-ops-blueprint](https://www.freeclaudeskills.top/tool/claude-mcp-ops-blueprint)
- **Browse Category**: [MCP Servers on Free Claude Skills](https://www.freeclaudeskills.top/category/mcp-servers)
- **Free Interactive Tools**: [Token Calculator, Config Generator & Quota Reset Estimator](https://www.freeclaudeskills.top/tools)
- **Guides & Playbooks**: [Practical setup guides on Free Claude Skills](https://www.freeclaudeskills.top/guides)
- **Submit or Request Custom Work**: [Submit a skill](https://www.freeclaudeskills.top/submit) · [Custom engineering & integrations](https://www.freeclaudeskills.top/custom-dev)
