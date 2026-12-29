---
name: mcp-ops-triage
description: Safely investigate production incidents and database anomalies using read-only MCP queries and subagents.
---

# MCP Ops Triage

1. **Scope impact**: Confirm exact affected URL, API endpoint, time window, and error signature before querying data.
2. **Read-only inspection**: Use `postgres-readonly` MCP with bounded `LIMIT` queries and `EXPLAIN` when checking slow paths.
3. **Verify library behavior**: Use Context7 MCP to fetch current SDK docs instead of guessing versioned flags.
4. **Cross-check UI**: Use Playwright MCP to reproduce client-side errors and inspect console/network failures.
5. **Escalate mutations**: Never run schema or bulk data mutations through MCP; emit a reviewed migration plan with backup and rollback steps.

---
*Reference & setup guide: [Free Claude Skills](https://www.freeclaudeskills.top/tool/claude-mcp-ops-blueprint)*
