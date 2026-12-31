# Publish pack (prepared Dec 27, 2026 — published since)

Historical record of the publish steps. The repo is public at
github.com/nishu0403/agent-skills and CI went green Dec 29, 2026
(Python 3.9/3.11/3.13). Still experimental, still zero users.

## Repo settings

- **Name:** `agent-skills` (owner `nishu0403`)
- **Description:** Evidence-first skills for AI coding agents: claim audits,
  MCP security, code review, OSS contribution, hackathon shipping, incident
  triage. Deterministic helpers, evals, honest not-done list.
- **Visibility:** Public. **License:** MIT (already in repo).
- **Topics:** `agent-skills`, `ai-agents`, `claude-code`, `codex`, `mcp`,
  `mcp-security`, `code-review`, `developer-tools`, `evals`
- Do NOT initialise with README/.gitignore/license on GitHub — the local
  folder already has them; an initialised repo creates a merge conflict
  on first push.

## Exact steps (Chrome + laptop terminal)

1. Chrome, signed in as nishu0403: github.com/new → name `agent-skills`,
   description above, Public, no initialise options → Create repository.
2. Repo page → gear icon next to About → paste description, add topics
   above → Save.
3. Laptop terminal, in this folder:
   ```
   git init
   git add -A
   git commit -m "Six evidence-first agent skills with helpers, evals and installer"
   git branch -M main
   git remote add origin https://github.com/nishu0403/agent-skills.git
   git push -u origin main
   ```
4. Wait for the Actions tab: CI (Python 3.9/3.11/3.13) runs for the first
   time ever. If red, fix before announcing anything. Green CI is the
   first claim that becomes provable.
5. Releases → Draft a new release → tag `v0.3.0`, title and notes below →
   Publish release.
6. Profile: pin `agent-skills` alongside DeadlineDai and Chowkidar, and
   update the profile README line to link it (claim-audited, no star/user
   numbers until they exist).
7. Optional after CI green: try `npx skills add nishu0403/agent-skills`
   in a temp folder and record whether it works before putting that
   command in the README as tested.

## First release notes (v0.3.0)

Six skills for AI coding agents, in the open Agent Skills format. Each is
instructions plus a deterministic Python helper, because a skill that only
talks is a prompt with a folder around it.

- **evidence-audit** — every public claim labelled proven / unproven /
  contradicted / unknown against primary sources. Built after my brother
  caught claims in my own hackathon repo that the logs did not back.
- **mcp-security-audit** — scan MCP tool descriptions for poisoning and
  rug pulls, read-only by default.
- **code-review, oss-contribution, hackathon-shipping, devops-incident** —
  the same evidence discipline applied to diffs, maintainer time,
  deadlines and outages.
- One-command installer (`./install.sh claude|codex|generic|all`),
  validator, and eval sets: 48 trigger + 48 non-trigger + 18 task cases.
- Blind trigger simulation (independent agent, descriptions + prompts
  only, no file access) scored in docs/eval-simulation.md. That is a
  simulation, not a live product agent; trigger accuracy in Claude Code
  or Codex is still unmeasured and I will not quote it as otherwise.
- 78 tests including adversarial trials (66 at first publish; count
  updated Dec 31, 2026 to match the current suite). Known misses are listed in the
  README, not hidden: leet/homoglyph MCP text, fake evidence URLs,
  paraphrased injection.

Written with AI assistance (Muse / POOKIE), reviewed against my own
project history. MIT licensed. If a skill gives your agent bad advice,
open an issue with the transcript.
