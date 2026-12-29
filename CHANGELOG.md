# Changelog

## Unreleased
- CI landed Dec 29, 2026: workflow added, first run failed only
  Python 3.9 on ubuntu-latest, pinned ubuntu-22.04, run #2 green
  (3.9/3.11/3.13). README and docs/testers.md updated the same day —
  both still said "no GitHub CI yet", which stopped being true.
  Discussion #1 still has no replies and there are no issues;
  still no known users, still no live-session evidence.
- Tester-ready docs Dec 28, 2026: docs/testers.md (one lead skill, a
  15-minute test with a should-fire and a should-stay-quiet task, and a
  copy-paste report format), a tester-report issue template, and a
  "Testers: start here" section in the README pointing at Discussion #1.
  Still experimental, still no users, still no benefit claimed — the
  point is to find misfires in live clients, which simulation cannot.
- Fixed stale wording that said this repo was not published yet
  (docs/install.md, this changelog). It went public Dec 27, 2026; the
  `npx skills add` path remains untested by anyone.

## Published Dec 27, 2026 (initial release, commit 0181e25)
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

## 0.2.0 — Dec 27, 2026 (local milestone, included in the initial release)
- Eval sets per skill (8 trigger / 8 non-trigger / 3 task), eval checker,
  false-positive fixes, CI workflow ready (never run on GitHub).

## 0.1.0 — Dec 27, 2026 (local milestone, included in the initial release)
- Six skills with deterministic helpers, validator, 9 tests.
