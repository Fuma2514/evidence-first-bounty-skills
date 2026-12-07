---
name: duplicate-check
description: Check whether a proven finding is likely a duplicate before submitting: search disclosed reports, changelogs, advisories, and recent fixes for the same root cause. Use after evidence-first-triage, before submit-gate.
---

# duplicate-check

## When to use
A finding is PROVEN and you want duplicate risk before spending a submission.

## Inputs
- Root cause + affected component
- Program name / repo

## Steps
1. Search disclosed reports and advisories by root cause and component, not by your title words.
2. Check recent commits, releases, and changelogs: was this already fixed, or fixed in a version the target no longer runs?
3. Confirm the flaw exists in the current deployed version; a PoC against an old release proves nothing about today.
4. Rate duplicate risk LOW / MEDIUM / HIGH with the closest prior item cited.

## Output format
```markdown
## Duplicate check
- Searched:
- Closest prior item:
- Current-version confirmed: yes/no + how
- Duplicate risk: LOW | MEDIUM | HIGH
```

## Guardrails
- Authorized targets only: work inside a written scope contract; if scope is unclear, stop and ask.
- Evidence over adjectives: every claim needs an observed artifact or is labelled inference.
- Never submit, send, or publish from this skill; it prepares a decision for a human to approve.
