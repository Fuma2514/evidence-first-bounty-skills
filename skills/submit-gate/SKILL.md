---
name: submit-gate
description: Final pre-submission gate: verify channel, address, attachments, severity claim, and report completeness so a proven finding is not lost to a bounced email or wrong form. Use immediately before sending.
---

# submit-gate

## When to use
Report draft is done and you are about to click submit or send email.

## Inputs
- Final report draft
- Intended submission channel

## Steps
1. Verify the channel from the program's own page or SECURITY.md today; never guess an address or reuse a stale one.
2. Confirm the destination resolves and accepts submissions (form open, mailbox domain live) before sending anything.
3. Check attachments open, contain no session tokens or third-party PII, and use file types the channel accepts.
4. Re-read severity against observed impact; downgrade any claim your evidence does not carry.
5. One finding per submission unless the program says otherwise; record where and when it was sent.

## Output format
```markdown
## Submit gate: PASS | HOLD
- Channel verified from:
- Destination live: yes/no
- Attachments checked:
- Severity matches evidence: yes/no
- Hold reason (if any):
```

## Guardrails
- Authorized targets only: work inside a written scope contract; if scope is unclear, stop and ask.
- Evidence over adjectives: every claim needs an observed artifact or is labelled inference.
- Never submit, send, or publish from this skill; it prepares a decision for a human to approve.
