# Security

Helpers in this repo are Python 3.9+ standard library only. They make no
network calls, read only the file or stdin you pass them, and write nothing.
Read any helper before running it — they are short on purpose.

The mcp-security-audit scanner is a gate, not a guarantee: it misses leet /
homoglyph obfuscation and clever paraphrase, and flags some benign text.
Reach-limiting (read-only by default, allowlists) is the real mitigation.

Report a problem by opening an issue with the input that fooled a helper.
Do not paste real secrets, tokens, or private logs into an issue.
