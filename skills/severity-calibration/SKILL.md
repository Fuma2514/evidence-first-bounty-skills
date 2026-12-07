---
name: severity-calibration
description: Calibrate severity from observed impact instead of bug-class reputation: privilege required, victim interaction, scope of loss, and program payout table. Use before submit-gate.
---

# severity-calibration

## When to use
You must pick a severity or payout tier and want it defensible under triager pushback.

## Inputs
- Bounded impact from triage
- Program severity/payout table

## Steps
1. Score what you proved, not what a chain might someday reach; list unproven chain steps separately.
2. Apply discounts honestly: auth required, user interaction, narrow preconditions, self-only impact.
3. Map the result to the program's own table and quote the row you claim.
4. Write the downgrade counter: the strongest reason a triager would lower it, and your evidence against it.

## Output format
```markdown
## Severity
- Claimed:
- Program row quoted:
- Discounts applied:
- Likely downgrade argument:
- Evidence against it:
```

## Guardrails
- Authorized targets only: work inside a written scope contract; if scope is unclear, stop and ask.
- Evidence over adjectives: every claim needs an observed artifact or is labelled inference.
- Never submit, send, or publish from this skill; it prepares a decision for a human to approve.
