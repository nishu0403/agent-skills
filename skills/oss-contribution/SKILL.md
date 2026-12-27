---
name: oss-contribution
description: Find, claim and land a real open-source contribution without wasting maintainer time. Use when choosing an issue, before claiming, preparing a PR, or responding to review on someone else's repo.
license: MIT
compatibility: Requires Python 3.9+ for the bundled helper script; no network needed.
metadata:
  author: nishu0403
  version: "0.2.0"
---

# OSS Contribution
Maintainers remember the contributor who read the issue properly. Most failed
first PRs were decided before any code: issue already claimed, fix already
proposed, or the "bug" was intentional.
## Procedure
1. Verify the issue is open, unassigned, and has no linked PR. Read every comment; a competing claim or a maintainer saying "intentional" ends it. Step back graciously, offer review.
2. Check the repo's AI-use and contribution policy before writing code. Some repos require disclosure, signed commits, or discourage fix PRs for other people's bug reports. Follow theirs, not your habits.
3. Reproduce the bug first. No reproduction, no PR.
4. Smallest fix that passes existing tests. Add a regression test that fails without your change.
5. Claim in your own words, briefly: what you reproduced, what you plan. Never paste generated text verbatim where policy or honesty forbids it.
6. PR description: what changed, how tested (exact commands), what was NOT tested. Respond to review by fixing, not arguing; disclose gaps straight.
## Helper
`python3 scripts/issue_triage.py issue.json` scores a GitHub issue JSON
(title, body, labels, assignees, comments count, linked PR flag) and flags
already-claimed / policy-check-needed signals.
## Output format
Go / no-go with reasons, reproduction result, policy notes, claim draft in your
words, test evidence.
## Edge cases
- Maintainer-planted test issues exist. If it smells like a trap for drive-by PRs, walk away.
- Closed as not-planned happens to good fixes. Thank them, keep the lesson, move on.
## Boundaries / handoffs
- Owns: issue choice, policy, claim, maintainer interaction. Not diff quality -> code-review; not claim proof -> evidence-audit.
- Hard negative: contributing to your own repo, or a coding question with no external maintainer, is not this skill.
- Handoff: fix ready -> code-review, then evidence-audit on PR description.
