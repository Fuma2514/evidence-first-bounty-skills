---
name: program-picker
description: Rank bug bounty programs by expected value: payout table, scope freshness, submission friction, and your skill fit, so hunting time goes where it can pay. Use when choosing the next target.
---

# program-picker

## When to use
Choosing between programs, or a current target has gone dry.

## Inputs
- Candidate program list
- Your skills and available hours

## Steps
1. For each program record: max/typical payout, scope size, last scope change, submission requirements (KYC, fees, reputation gates).
2. Penalize friction you cannot clear today: paid submission, invite-only, identity checks you cannot complete.
3. Score fit against techniques you can actually execute and prove, not techniques you admire.
4. Pick one primary and one fallback; state what result would make you switch.

## Output format
```markdown
## Program ranking
| Program | Payout | Friction | Fit | Verdict |
|---|---|---|---|---|

Primary / fallback / switch trigger:
```

## Guardrails
- Authorized targets only: work inside a written scope contract; if scope is unclear, stop and ask.
- Evidence over adjectives: every claim needs an observed artifact or is labelled inference.
- Never submit, send, or publish from this skill; it prepares a decision for a human to approve.
