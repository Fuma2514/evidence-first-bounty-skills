---
name: bounty-report-writing
description: Write a triager-ready bug bounty report: impact-first title, minimal reproduction, bounded impact, and a concrete fix. Use only after a finding is PROVEN.
---

# bounty-report-writing

## When to use
Triage verdict is PROVEN, duplicate risk is known, and the report needs writing.

## Inputs
- Triage verdict block
- Duplicate check block
- PoC artifacts

## Steps
1. Title: [bug class] in [exact component] allows [attacker] to [bounded impact].
2. Open with impact, then reproduction steps a triager can run in under five minutes.
3. Separate observed facts from inference; label every inference as such.
4. Close with a specific fix at the root cause, not a generic hardening list.
5. Cut any sentence that does not help the triager reproduce, judge severity, or fix.

## Output format
```markdown
# [Title]
## Impact
## Steps to reproduce
## Evidence
## Root cause
## Suggested fix
```

## Guardrails
- Authorized targets only: work inside a written scope contract; if scope is unclear, stop and ask.
- Evidence over adjectives: every claim needs an observed artifact or is labelled inference.
- Never submit, send, or publish from this skill; it prepares a decision for a human to approve.
