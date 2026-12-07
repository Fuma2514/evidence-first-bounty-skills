---
name: minimal-poc
description: Shrink a proof of concept to the smallest safe artifact that still proves impact: one script or request set, a control case, and redacted output. Use when a PoC is noisy, fragile, or over-privileged.
---

# minimal-poc

## When to use
A PoC works but is long, flaky, touches real data, or proves more than the claim needs.

## Inputs
- Working PoC
- Claim from triage

## Steps
1. Remove every step not required for the claimed impact; keep the control case that shows normal behavior.
2. Use your own test accounts and synthetic data; never exfiltrate or display third-party records.
3. Make it deterministic: fixed inputs, printed verdict line, non-zero exit when the bug is absent.
4. Redact tokens, cookies, and personal data from code and output before sharing.

## Output format
```markdown
## Minimal PoC
- Claim proven:
- Run command:
- Expected output (bug present):
- Control output (bug absent):
- Redactions applied:
```

## Guardrails
- Authorized targets only: work inside a written scope contract; if scope is unclear, stop and ask.
- Evidence over adjectives: every claim needs an observed artifact or is labelled inference.
- Never submit, send, or publish from this skill; it prepares a decision for a human to approve.
