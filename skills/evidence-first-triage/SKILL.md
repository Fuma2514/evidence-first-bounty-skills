---
name: evidence-first-triage
description: Decide whether a candidate bug is real using evidence before prose: reproduce, isolate root cause, bound impact, and kill weak findings early. Use on every candidate before writing a report.
---

# evidence-first-triage

## When to use
A scanner, agent, or manual test produced a candidate finding and you must decide: real, weak, or dead.

## Inputs
- Candidate description
- Raw request/response or code location
- Scope contract

## Steps
1. Restate the claim in one sentence: attacker, action, victim, loss. If any slot is empty, that is the first gap.
2. Reproduce once cleanly and once with a control (patched input, other account, or feature off) to show the difference is caused by the bug.
3. Pin root cause to a file:line or exact endpoint+parameter; a symptom without a cause is not ready.
4. Bound the impact with numbers you observed, not adjectives: records, amount, privilege gained.
5. Verdict: PROVEN / WEAK (name missing proof) / DEAD (name the killing fact).

## Output format
```markdown
## Triage verdict: PROVEN | WEAK | DEAD
- Claim (attacker/action/victim/loss):
- Reproduction:
- Control result:
- Root cause:
- Bounded impact:
- Missing proof (if WEAK):
```

## Guardrails
- Authorized targets only: work inside a written scope contract; if scope is unclear, stop and ask.
- Evidence over adjectives: every claim needs an observed artifact or is labelled inference.
- Never submit, send, or publish from this skill; it prepares a decision for a human to approve.
