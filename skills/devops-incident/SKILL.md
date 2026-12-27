---
name: devops-incident
description: Triage a production incident or failing deploy with evidence, not guesses. Use when a site is down, health endpoint returns 503, CI is red, a deploy broke, logs show errors or need grouping by signature, or you must decide rollback vs root-cause and write an incident timeline with unknown cause marked.
license: MIT
compatibility: Requires Python 3.9+ for the bundled helper script; no network needed.
metadata:
  author: nishu0403
  version: "0.2.0"
---

# DevOps Incident
The first story you tell about an outage is usually wrong. Mine was: timeouts
I called a "cold start" with no evidence. This skill keeps observed, flagged
and cause-unknown separate until proof arrives.
## Procedure
1. State impact in one line: what is down, for whom, since when (with timezone).
2. Check the live surface yourself: health endpoint, status code, response time. Quote numbers.
3. Read logs around the first failure, not the loudest one. Group errors by signature; find the first occurrence.
4. Correlate with changes: last deploy, config change, dependency, quota, certificate, DNS. One variable at a time.
5. Mitigate before root-causing if users are affected: rollback, flag off, scale, failover. Note exactly what you changed and when.
6. Write the timeline with UNKNOWN where cause is unconfirmed. Never upgrade a timeout to a cause.
## Helper
`python3 scripts/log_triage.py app.log` groups error lines by normalised
signature and prints counts plus first/last occurrence.
## Output format
Impact, timeline, evidence (status codes, log lines), mitigation taken,
root cause or UNKNOWN, follow-ups with owners.
## Edge cases
- Free-tier sleep/cold start is a hypothesis until timing data proves it.
- Green CI with a broken live site means your check is wrong, not the user.
## Boundaries / handoffs
- Owns: live impact, mitigation, timeline, unknown cause. Not post-hoc claim wording -> evidence-audit; not fixing code diff -> code-review; not tool trust -> mcp-security-audit.
- Hard negative: planned maintenance, capacity planning, or a local dev error with no users affected is not this skill.
- Handoff: mitigated -> code-review for fix, evidence-audit for public postmortem claims.
