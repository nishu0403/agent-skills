---
name: evidence-audit
description: Audit claims in READMEs, PR descriptions, demos and submissions against primary evidence. Use when publishing, submitting, or reviewing any claim about tests, features, users, performance, changelog announcements or what actually shipped; flag unproven claims and claims without a source.
license: MIT
compatibility: Requires Python 3.9+ for the bundled helper script; no network needed.
metadata:
  author: nishu0403
  version: "0.2.0"
---

# Evidence Audit
Claims are cheap. Evidence is the product. This skill exists because my own
project claims got checked by a reviewer who opened the repo, and several did
not survive. Run this before anything public goes out in your name.
## Procedure
1. Extract every factual claim: numbers, "live", "passing", "users", dates, who built what.
2. For each claim, open the primary source yourself: the commit diff, the raw log, the live page, the test output. A summary, a worker report, or your memory is not evidence.
3. Label each claim exactly one of: PROVEN (source opened, matches), UNPROVEN (no source found), CONTRADICTED (source says otherwise), UNKNOWN (source unreachable; say so, never upgrade it).
4. Check the live surface a user would actually see, and exercise the feature with a sample input. A green test run proves a push, not a shipped feature.
5. Check authorship and tooling claims against the timeline: who wrote what, when each tool entered.
6. Rewrite or delete every claim that is not PROVEN. Propagate the fix to every surface that repeated it: README, profile, demo script, submission text.
## Helper
Run `python3 scripts/claim_check.py claims.md` where each line is
`- claim text | evidence: <path-or-url>`. Lines without evidence are flagged.
It checks presence of evidence links, not their truth. You still open them.
## Output format
A table: claim | label | source opened | fix applied. End with the banned
phrases list for this project (claims you must not repeat).
## Edge cases
- Empty commit or 0-file diff behind a "shipped" claim: CONTRADICTED.
- Timeout with unconfirmed cause: UNKNOWN cause. Never rename it "cold start".
- Removed file still in git history: say removed from tree, not erased.
## Boundaries / handoffs
- Owns: truth of claims. Not code correctness -> code-review; not tool safety -> mcp-security-audit; not incident cause -> devops-incident (take its UNKNOWN as input).
- Hard negative: rewriting copy for style, or verifying a fact with no claim being published, is not this skill.
- Handoff: after audit, code-review owns fixing code; you own fixing claim text everywhere it repeats.
