---
name: hunt-session-log
description: Keep a hunt session log an agent or human can resume cold: hypotheses tried, evidence kept, dead ends, and next actions with owners. Use at the end of every session and when handing work between agents.
---

# hunt-session-log

## When to use
Ending a session, switching targets, or handing a hunt to another agent or person.

## Inputs
- Session notes
- Triage verdicts from the session

## Steps
1. Log hypotheses as TESTED-DEAD, TESTED-WEAK, or PROVEN with the killing or proving fact; never log a vibe.
2. Link every kept artifact (request, script, screenshot) to the hypothesis it supports.
3. Write next actions as verbs with an owner and a done-condition.
4. Note scope or program changes noticed during the session.

## Output format
```markdown
## Session log YYYY-MM-DD
- Target / scope checked:
- Hypotheses (verdict + fact):
- Artifacts kept:
- Next actions (owner, done when):
```

## Guardrails
- Authorized targets only: work inside a written scope contract; if scope is unclear, stop and ask.
- Evidence over adjectives: every claim needs an observed artifact or is labelled inference.
- Never submit, send, or publish from this skill; it prepares a decision for a human to approve.
