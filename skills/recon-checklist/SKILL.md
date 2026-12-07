---
name: recon-checklist
description: Passive-first recon checklist for authorized bug bounty targets: asset inventory, tech fingerprinting from public signals, and attack-surface ranking without intrusive scanning. Use after scope-contract.
---

# recon-checklist

## When to use
You have a signed-off scope contract and need a ranked map of where to look first.

## Inputs
- Scope contract
- Public URLs / repos in scope

## Steps
1. Inventory assets from the program page and public sources only; tag each with its scope line.
2. Fingerprint stack from headers, public JS bundle names, and docs already served to you; do not brute-force paths.
3. Rank surfaces by data sensitivity x reachability x recent change; state the reason for each rank.
4. Record what you deliberately did not probe and why.

## Output format
```markdown
## Recon map
| Asset | Scope line | Stack signals | Rank | Why |
|---|---|---|---|---|

Not probed (and why):
```

## Guardrails
- Authorized targets only: work inside a written scope contract; if scope is unclear, stop and ask.
- Evidence over adjectives: every claim needs an observed artifact or is labelled inference.
- Never submit, send, or publish from this skill; it prepares a decision for a human to approve.
