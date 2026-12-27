# Blind trigger simulation — Dec 27, 2026

## What this is, and is not

An independent agent was given ONLY the six skill names + descriptions and
the 96 trigger-eval prompts (48 should-trigger, 48 should-not), shuffled,
with no file, workspace or web access, and asked which one skill should
load per prompt, or none. Three rounds, reshuffled each time, descriptions
improved between rounds based on the misses.

This is a **simulation by one model**, not a live Claude Code or Codex
session. Real products add system prompts, other installed skills and
their own routing. Do not quote these numbers as product trigger accuracy.

## Results

| Round | Exact per-skill label | Trigger recall | Routed right* |
|---|---|---|---|
| 1 | 75/96 (78%) | 45/48 | 93/96 |
| 2 | 75/96 (78%) | 45/48 | 93/96 |
| 3 | 78/96 (81%) | 47/48 | 95/96 |

\* "Routed right" counts a prompt as correct when it was sent to the skill
it actually belongs to. The exact-label score understates routing because
many non-trigger cases are deliberately cross-skill: e.g. "Triage a
production outage" is a non-trigger case for hackathon-shipping, and
routing it to devops-incident is correct behaviour scored as a miss
against the hackathon label. 17–18 of the ~21 exact-label misses each
round were this. The remaining true misses were context-free prompts
whose skill was not obvious from the description alone.

## What changed because of it

- Round 1 misses were all hackathon-shipping prompts with no hackathon
  word in them ("When should I freeze features?", timezone/sleep
  planning, solo fallback). Description now names feature-freeze timing,
  deadline timezone conversion + sleep blocks, and teammate-dropout solo
  fallback explicitly.
- Round 2 misses: log grouping by signature, demo script/display order,
  picking the demo moment. devops-incident and hackathon-shipping
  descriptions now name those.
- Round 3's only trigger miss: "Is this issue actually a bug or
  intentional?" routed to none. Left as is — one miss is variance, and
  stuffing every eval phrase into descriptions would overfit the eval
  set instead of describing the skill. Round-to-round variance (same
  45/48, different misses in rounds 1–2) is itself the warning: treat
  ±2 prompts as noise.

## Still unmeasured

Triggering inside a live product agent, task-eval quality (18 task evals
exist with assertions; none run), and behaviour when these six compete
with a user's other installed skills.
