---
name: hackathon-shipping
description: Plan and ship a hackathon project inside a fixed deadline with honest scope cuts. Use when a hackathon starts, scope creeps mid-build, deciding feature-freeze timing, converting the deadline across timezones and planning sleep blocks, a teammate goes silent and you need a solo fallback, picking the demo moment, or preparing the demo script, pitch and submission.
license: MIT
compatibility: Requires Python 3.9+ for the bundled helper script; no network needed.
metadata:
  author: nishu0403
  version: "0.2.0"
---

# Hackathon Shipping
A 41-hour hackathon is not 41 hours. Sleep, food, submission forms and the
demo recording eat a third of it. Plan for the real number.
## Procedure
1. Convert the deadline to your timezone first. Write opening, submission, and your sleep blocks in local time.
2. Pick the demo moment before the architecture: the one live action judges will remember (a block, a catch, a proof). Build backwards from it.
3. Scope to one user, one flow, deterministic core first. LLM calls only where rules cannot decide, with a fallback when the API dies on stage.
4. Freeze features at 60% of remaining time. After that: tests, demo data, recording, submission text.
5. Disclose AI assistance exactly as the rules require. Check eligibility rules (solo, theme, pre-written code) at opening, not at submission.
6. Record the demo early with the real build. A script with exact display order beats improvising.
## Helper
`python3 scripts/countdown.py 2027-01-10T22:45+05:45` prints hours left and
the phase you should be in (build / freeze / demo / submit).
## Output format
Local-time schedule, demo moment, cut list (what you are NOT building),
freeze time, submission checklist.
## Edge cases
- Secret theme announced at opening: keep the core theme-flexible, skin it after.
- Teammate silent: set a lock date for solo plan before the event, not during.
## Boundaries / handoffs
- Owns: deadline, scope, demo, submission. Not claim truth -> evidence-audit before submit; not code quality -> code-review at freeze; not outage -> devops-incident.
- Hard negative: general project planning with no fixed external deadline is not this skill.
- Handoff: freeze -> code-review; submission text -> evidence-audit.
