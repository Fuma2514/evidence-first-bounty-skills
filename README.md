# Evidence-First Bounty Skills

**Ten small agent skills that stop bug bounty findings from dying on weak evidence, duplicates, and bad submissions.**

Most skill collections teach an agent to hunt more. This one teaches it to *prove* more: scope contracts, evidence-first triage, duplicate checks, severity calibration, and a submit gate that verifies the channel before anything is sent. No payload arsenals, no autonomous exploitation, no scanner spam — just the discipline layer between a candidate bug and a paid report.

Works with any agent that reads `SKILL.md` folders (Claude Code, Codex, Cursor, and similar). Each skill is one self-contained file; copy only the ones you need.

## The workflow

```
program-picker -> scope-contract -> recon-checklist -> evidence-first-triage
      -> duplicate-check -> minimal-poc -> severity-calibration
      -> bounty-report-writing -> submit-gate
hunt-session-log wraps every session so work resumes cold.
```

## Skills

| Skill | What it does |
|---|---|
| [`scope-contract`](skills/scope-contract/SKILL.md) | Turn a bug bounty program page into a testable scope contract. |
| [`recon-checklist`](skills/recon-checklist/SKILL.md) | Passive-first recon checklist for authorized bug bounty targets. |
| [`evidence-first-triage`](skills/evidence-first-triage/SKILL.md) | Decide whether a candidate bug is real using evidence before prose. |
| [`duplicate-check`](skills/duplicate-check/SKILL.md) | Check whether a proven finding is likely a duplicate before submitting. |
| [`submit-gate`](skills/submit-gate/SKILL.md) | Final pre-submission gate. |
| [`bounty-report-writing`](skills/bounty-report-writing/SKILL.md) | Write a triager-ready bug bounty report. |
| [`minimal-poc`](skills/minimal-poc/SKILL.md) | Shrink a proof of concept to the smallest safe artifact that still proves impact. |
| [`severity-calibration`](skills/severity-calibration/SKILL.md) | Calibrate severity from observed impact instead of bug-class reputation. |
| [`program-picker`](skills/program-picker/SKILL.md) | Rank bug bounty programs by expected value. |
| [`hunt-session-log`](skills/hunt-session-log/SKILL.md) | Keep a hunt session log an agent or human can resume cold. |

## Install

Copy the skill folders you want into your agent's skills directory:

```bash
git clone https://github.com/Fuma2514/evidence-first-bounty-skills.git
cp -r evidence-first-bounty-skills/skills/* ~/.claude/skills/   # Claude Code example
```

Adjust the destination for your agent (for example `.agents/skills/` in a project). A single skill also works alone: copy just `skills/submit-gate/` and nothing else is required.

## Example prompts

- "Use scope-contract on this program page before we touch anything."
- "Run evidence-first-triage on this candidate; I want a PROVEN / WEAK / DEAD verdict."
- "Duplicate-check this finding against disclosed reports and the current release."
- "Submit-gate this draft: verify the channel from the program page first."

See [`examples/triage-verdict.md`](examples/triage-verdict.md) for a filled-in output.

## Validate

```bash
python3 scripts/validate_skills.py
# OK: 10 skills valid
```

The validator (Python standard library only) checks frontmatter, kebab-case names matching folders, description length, required sections, and duplicate names.

## Principles

1. **Evidence before prose.** A claim without a reproduction and a control is a hypothesis.
2. **Current version or it didn't happen.** PoCs against stale releases prove nothing.
3. **Never guess a submission channel.** Verify it from the program's own page, the day you send.
4. **Humans approve submissions.** These skills prepare decisions; they never send reports.
5. **Authorized targets only.** No scope contract, no testing.

## Contributing

New skills must pass `scripts/validate_skills.py`, stay self-contained in one `SKILL.md`, and teach a decision — not a payload list. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT — see [LICENSE](LICENSE).

## Go further

- **TriageDesk** ($19, coming soon) — the full offline bounty ops desk:
  pipeline, EV scoring, stale flags, follow-up reminders, and SubmitGate
  built in. One HTML file, no account. No similar product found in our
  research. The listing is still a draft and not live yet, so it cannot be
  bought today: https://fuma251.gumroad.com/l/vyndbk — this section will be
  updated once it opens.
- **Sponsor** — if these skills saved you a bounced report, sponsorship
  keeps them maintained: https://github.com/sponsors/Fuma2514 (visible once
  GitHub Sponsors is active for the account).
