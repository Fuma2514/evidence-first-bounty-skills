# Example: evidence-first-triage output

## Triage verdict: WEAK
- Claim (attacker/action/victim/loss): an authenticated user reads another
  customer's invoice by changing the invoice id in the URL.
- Reproduction: account A requested account B's invoice id and received 200
  with B's totals (artifact: `req-a-reads-b.txt`).
- Control result: not yet run — unknown whether B's invoice is public by link.
- Root cause: `GET /api/invoices/{id}`; handler ownership check not yet located.
- Bounded impact: one invoice observed; enumeration not tested (scope limit).
- Missing proof: control request with an unshared invoice + handler code or a
  second victim account. Until then: do not write the report.
