# First testers: a 15-minute test

This repo was published on Dec 27, 2026. As of Dec 29 it has no known users
outside me and no tester reports yet (Discussion #1 has no replies;
CI went green Dec 29 on Python 3.9/3.11/3.13, which only proves the
helpers pass their own tests), and it has never been loaded inside a
live Claude Code or Codex session by anyone I know of. The routing
numbers in the README come from a blind simulation by one model, not
from a real product. I am saying that first because the whole point of
these skills is not claiming more than the evidence shows.

So I don't need stars. I need five people to try one skill on real work
and tell me where it misfired. A report that says "it fired when it
shouldn't have and wasted ten minutes" is worth more to me than praise.

## Pick one skill, not six

Start with a lead skill. Installing all six at once makes it impossible
to tell which one helped or annoyed you.

- **evidence-audit** if you are about to publish a README, a PR
  description, a demo script, or a submission with numbers in it.
- **mcp-security-audit** if you are about to connect an MCP server or
  give an agent write access to something.

The other four are there, but they are not the test. If a supporting
skill is the one you actually need, test that instead and say so.

## Install just that one

From a clone of this repo:

```bash
git clone https://github.com/nishu0403/agent-skills.git
cd agent-skills
./install.sh claude --skill evidence-audit   # Claude Code
./install.sh codex --skill evidence-audit    # Codex / cross-client
```

Swap in `mcp-security-audit` if that is your pick. Windows:
`.\install.ps1 claude --skill evidence-audit`. The installer will not
overwrite an existing skill folder unless you pass `--force`. Full
paths and options are in [install.md](install.md), including what was
tested (copying into temp folders) and what was not (a live session
loading these exact folders — that might be you).

Then restart your agent session and check the skill is listed. In
Claude Code, `/evidence-audit` invokes it directly; in Codex, `/skills`
shows what loaded. If it does not show up, that is already a useful
report — tell me your client, version, and where the folder landed.

## The test itself

Two tasks. One where the skill should fire, one where it should stay
quiet. The second one matters as much as the first.

**evidence-audit**

1. Should fire: paste a real README or PR text of yours that contains a
   number — tests passing, users, performance, "live", "shipped" — and
   ask your agent to check it before you publish. Watch whether it
   opens the actual source for each claim or just takes your word for
   it. A claim it labels proven without opening anything is a bug.
2. Should stay quiet: ask for a plain style rewrite of the same text,
   or a factual lookup with nothing being published. If the audit
   procedure kicks in anyway, that is a misfire worth reporting.

**mcp-security-audit**

1. Should fire: point it at an MCP server you were actually about to
   connect, before you grant write access. Watch whether it inventories
   read vs write tools, quotes the exact description text it flags, and
   ends with what it did not check. A clean scan that gets reported as
   "safe" is a bug — the skill is supposed to refuse that word.
2. Should stay quiet: ask it to review normal API docs or a README with
   no agent tools in it. If the full audit runs anyway, report it.

If you have a real task of your own that fits better, use that instead.
Real work beats my script. Just note what the task was.

## Report back

Reply in
[Discussion #1](https://github.com/nishu0403/agent-skills/discussions/1)
or open an issue with the tester-report template. Copy this and fill in
what you can; half-filled is fine, guessed is not.

```text
Skill tested:
Client (Claude Code / Codex / other) and version:
Install: worked first try? If not, what happened:
Real task I used it on:
Did it trigger when it should? Did it fire when it shouldn't?
One place it changed what I shipped, or caught something:
One place it was wrong, noisy, or slowed me down:
Would I keep it installed next week? Why / why not:
```

Redact secrets, tokens, and anything private before pasting a
transcript. I want the shape of the failure, not your credentials. If a
transcript is too sensitive to share, describe the moment in your own
words — that still counts.

## What I will do with reports

Fix misfires before adding skills. If testers like the idea but routing
breaks in live clients, the descriptions and eval sets get the work,
not a seventh skill. If nobody keeps a skill installed after a week,
this stays a portfolio piece with that written on it, and I move on to
other work. Either outcome gets recorded in the changelog, including
the unflattering one.

Written with AI assistance (Muse, my agent POOKIE), same as the rest of
this repo. The Dec 2026 review that started it — my brother opening my
hackathon repo and finding claims the logs did not back — was real, and
it is why the first question above is about misfires, not praise.
