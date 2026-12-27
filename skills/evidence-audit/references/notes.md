# Claim labels and worked audit

PROVEN: you opened the primary source and it matches the claim exactly.
UNPROVEN: no source found. Not "probably true" — unproven.
CONTRADICTED: the source says something else. Quote it.
UNKNOWN: source unreachable (deploy sleeping, log rotated, page behind auth).
Unknown is a real answer. Never upgrade it to success.

## Worked example (real, Dec 2026)
Claim: "The checker UI is live." Evidence offered: a commit hash.
Audit: opened the commit diff — it changed 0 files. Label: CONTRADICTED.
Fix shipped later and verified on the live page with a sample input;
only then did the claim become PROVEN. A green test run proves a push,
not a shipped feature.

Claim: "Overnight run caught 2 real problems." Evidence: pass logs.
Audit: logs show 2 passes flagged (a failed request, two timeouts),
causes unconfirmed. Label: CONTRADICTED as worded. Honest version:
"2 of 24 passes flagged problems, causes unknown."

## Traps
- Evidence presence is not evidence truth. claim_check.py flags missing
  or placeholder evidence; a fake URL passes it. Open the link.
- Numbers need a date and a commit/run. "67/67 tests" without either
  rots silently.
- Authorship claims ("built with X") need a timeline, not a vibe.
