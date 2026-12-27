# Changelog

## Unreleased (local, not published)
- Gap-closing Dec 27, 2026: one-command installer (install.sh/.ps1/.py,
  Claude/Codex/generic/all, project/subset/dry-run/force), install docs,
  blind trigger simulation x3 rounds (docs/eval-simulation.md) with
  hackathon/devops description fixes, validator + eval-checker robustness
  (CRLF/BOM/quoted/folded frontmatter, duplicate keys, malformed JSON no
  longer crashes), publish pack (docs/publish-pack.md). Tests 51 -> 66.
- Adversarial trials Dec 27, 2026: MCP whitespace/bidi/tag-char bypasses,
  None-input crashes, label case-sensitivity, FATAL/traceback log misses,
  split-line secrets, countdown timezone warning. Each fix has a regression
  test in tests/test_trials_dec27.py. Tests 38 -> 48.
- Trigger descriptions enriched for devops-incident and evidence-audit after
  a keyword-proxy simulation scored 81/96 (proxy only, not a live agent).

## 0.2.0 — Dec 27, 2026 (local)
- Eval sets per skill (8 trigger / 8 non-trigger / 3 task), eval checker,
  false-positive fixes, CI workflow ready (never run on GitHub).

## 0.1.0 — Dec 27, 2026 (local)
- Six skills with deterministic helpers, validator, 9 tests.
