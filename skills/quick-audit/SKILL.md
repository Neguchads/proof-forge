---
name: quick-audit
description: Use when the user requests a structured read-only audit of an existing system, representative flow, or change - inspect relevant architecture, behavior, security, and licensing dimensions, report evidence, and stop without fixing unless asked
---

# Quick Audit

Focused, read-only assessment of existing work. Start with the requested area or the highest-impact changed entry point; inspect one representative flow when the request concerns a system or behavior. For a document or procedure clarity review, inspect the requested text and its immediate context only. Check security boundaries only when the flow touches them, and licensing only when publishing, redistributing, or adding third-party material. Keep product files unchanged unless fixes were explicitly requested. Use a durable verification record only for a formal audit or when project rules require it; otherwise report scope and evidence inline.

Full procedure: `quick-audit.md` in this directory. Summary of the contract:

## Inspect the chosen flow

- **Architecture/organization:** entry point → state change/result; responsibility, dependency direction, naming vs project rules; docs vs code that actually runs. Where a rule has an automated check, confirm the scanner found the expected files/cases before accepting green.
- **Code/tests:** concrete failure risk in the path (unchecked input, invalid state, swallowed errors, duplicated divergent rules); verify a representative success and failure path when practical; prefer existing checks against the shipping mechanism; confirm discovery/rebuild when stale output could explain a pass.
- **Security:** the trust boundary the flow touches — input validation, authorization, sensitive data in logs. Prefer safe local rejection checks; sanitized fixtures; follow task authorization for live/sensitive systems.
- **Licensing:** when publishing/redistributing/adding third-party material — declared license, license file, third-party notices; report gaps/conflicts with sources; preserve upstream notices; escalate unclear licensing to the owner.

## Report and stop

Findings with impact, file/symbol, supporting evidence, smallest correction or next check. List actual scope, executed checks, and anything unverified. Use `../proof-records/` when a durable record is required by a formal audit or project rule; otherwise report evidence inline. No findings → report the scope tested. Escalate to a specialist review only on a concrete finding or explicit request. Canonical record in English; PT-BR summary alongside when useful to the owner.
