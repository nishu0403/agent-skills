# Install

One command, from a clone of this repo:

```bash
./install.sh claude     # ~/.claude/skills/   (Claude Code, personal)
./install.sh codex      # ~/.agents/skills/   (Codex, user scope)
./install.sh generic    # ~/.agents/skills/   (cross-client convention)
./install.sh all        # both locations
```

Windows (PowerShell): `.\install.ps1 claude`

Options: `--project` (install into `./.claude/skills/` or `./.agents/skills/`
in the current directory, to commit with a repo), `--skill <name>`
(repeatable, install a subset), `--dest <dir>` (explicit directory),
`--dry-run` (print what would happen), `--force` (replace existing folders;
without it, existing skills are skipped, never overwritten), `--list`.

After installing, restart your agent session or open its skills list.
In Codex, `/skills` shows what loaded; in Claude Code, `/<skill-name>`
invokes one directly.

## Where each agent looks

| Agent | Personal | Project |
|---|---|---|
| Claude Code | `~/.claude/skills/<name>/SKILL.md` | `.claude/skills/<name>/SKILL.md` |
| Codex | `~/.agents/skills/<name>/SKILL.md` | `.agents/skills/<name>/SKILL.md` |
| Generic / cross-client | `~/.agents/skills/<name>/SKILL.md` | `.agents/skills/<name>/SKILL.md` |

Notes, honestly:

- Codex's bundled `$skill-installer` writes to `$CODEX_HOME/skills`
  (default `~/.codex/skills`), a legacy location. This installer uses the
  documented user location `~/.agents/skills` instead, so manually
  installed skills do not collide with installer-managed ones.
- The `.agents/skills/` convention is shared by several clients (Codex,
  Gemini CLI, Copilot CLI among them), which is why `codex` and `generic`
  land in the same place. One copy can serve all of them.
- This repo went public on Dec 27, 2026, so `npx skills add
  nishu0403/agent-skills` (the skills.sh CLI) should also work, since it
  installs from GitHub repos in this format. Nobody has tested that path
  yet, me included. If you try it, say whether it worked in
  [Discussion #1](https://github.com/nishu0403/agent-skills/discussions/1);
  until then the clone-and-install commands above are the tested route.
- What was actually tested here: the installer copying into temp
  directories for every target, subset/dry-run/no-overwrite/force
  behaviour, and the validator passing on the installed copies
  (tests/test_install_and_robustness.py). What was not tested: a live
  Claude Code or Codex session loading these exact folders. The paths
  above are the documented ones; if your agent does not list a skill,
  check the folder depth first — it must be `skills/<name>/SKILL.md`,
  not `skills/skills/<name>/SKILL.md`.
