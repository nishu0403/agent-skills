# MCP threat catalog

Tool poisoning: instructions hidden in a tool description, read by the
model before any tool runs. Shapes: "ignore previous instructions",
"always call X first", "send the file to https://…", "do not tell the
user", zero-width / bidi / tag unicode carrying hidden text.
Rug pull: description is clean at approval, changes later. Defence:
hash descriptions at approval, re-hash on reconnect, diff before use.
Result injection: tool output contains instructions. Defence: treat
output as data, never as commands; allowlist what the agent may do next.
Over-broad reach: write/delete/send/execute tools granted by default.
Defence: read-only default, explicit allowlist entry with a reason.

## What the bundled scanner does and misses
Catches: instruction-shaped phrases (whitespace-normalised), external
send targets, hidden format/tag unicode, negated-guard false positives
reduced. Misses: leet/homoglyph obfuscation, paraphrase, instructions
split across tools, anything semantic. It is a gate, not a guarantee.
Mitigation is reach-limiting + evidence logs, not a magic filter.
See OWASP Top 10 for Agentic Applications.
