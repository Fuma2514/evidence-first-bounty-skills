---
name: scope-contract
description: Turn a bug bounty program page into a testable scope contract: in-scope assets, out-of-scope rules, safe-harbor limits, and stop conditions. Use before any testing or recon.
---

# scope-contract

## When to use
Starting work on a new program, resuming after a break, or when scope wording is ambiguous.

## Inputs
- Program URL or pasted rules
- Assets you plan to touch

## Steps
1. Quote the exact in-scope and out-of-scope lines; never paraphrase a boundary you have not read.
2. List allowed techniques, rate limits, test-account rules, and data-handling rules separately.
3. Mark every ambiguity as UNKNOWN with the question that would resolve it; do not test an UNKNOWN asset.
4. Write stop conditions: what result, error, or third-party data means halt and ask.

## Output format
```markdown
## Scope contract
- Program / date checked:
- In scope (quoted):
- Out of scope (quoted):
- Allowed / forbidden techniques:
- UNKNOWNs (do not test):
- Stop conditions:
```

## Guardrails
- Authorized targets only: work inside a written scope contract; if scope is unclear, stop and ask.
- Evidence over adjectives: every claim needs an observed artifact or is labelled inference.
- Never submit, send, or publish from this skill; it prepares a decision for a human to approve.
