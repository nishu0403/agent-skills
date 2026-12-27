---
name: code-review
description: Review a diff for correctness, missing tests, secret leaks and claim mismatches before merge. Use when reviewing a pull request, your own changes before pushing, or AI-written code you did not write line by line.
license: MIT
compatibility: Requires Python 3.9+ for the bundled helper script; no network needed.
metadata:
  author: nishu0403
  version: "0.2.0"
---

# Code Review
AI-written PRs wait longer for review because reviewers cannot tell what was
actually verified. This skill attaches proof to the review instead of vibes.
## Procedure
1. Read the PR description first. List its claims. You will check them last (see evidence-audit).
2. Get the diff stats: files, lines, test files touched. Code changed with no test change needs a stated reason.
3. Read changed code for: wrong-branch logic, unhandled errors, auth/permission checks removed, input validation gaps, N+1 or unbounded loops, secrets or tokens in code/logs.
4. Run the test suite yourself. Quote the exact command and result. "CI green" from the description is a claim, not a result.
5. Exercise the changed behavior once with a real input if it is user-facing.
6. Write findings by severity with file:line and a concrete failing case. No style nits dressed as blockers.
## Helper
`git diff main...HEAD | python3 scripts/diff_stats.py` reports files, +/- lines,
test-file coverage of the change, TODO/FIXME added, and secret-shaped strings.
## Output format
Verdict (approve / request changes / blocked-unknown), findings, tests run with
output, claims proven vs unproven, what you did not check.
## Edge cases
- Mocks agreeing with invented imports: run against the real dependency once.
- Huge diff: review by risk order (auth, data, money, then the rest), say what you skipped.
## Boundaries / handoffs
- Owns: diff correctness/tests/secrets. Not PR-description truth -> evidence-audit (run after); not issue selection -> oss-contribution; not MCP trust -> mcp-security-audit.
- Hard negative: explaining code, refactoring on request, or style-only linting is not this skill.
- Handoff: findings fixed -> evidence-audit on updated PR text.
