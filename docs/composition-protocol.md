# Skill composition / handoff protocol

Skills compose through a shared evidence envelope, not shared vibes.

## Envelope (every skill output)
```json
{"skill":"evidence-audit","verdict":"REFERENCE-MATCHES|UNKNOWN|STOP|...",
 "evidence":[{"kind":"quote|hash|number|log|diff","ref":"path:line","detail":"..."}],
 "not_checked":["..."],"cost":{"output_ratio_vs_baseline":null},
 "handoff_to":null,"fatal":false}
```
Rules:
1. `not_checked` is mandatory. Empty means you are claiming completeness; prove it.
2. UNKNOWN never upgrades downstream. A receiving skill inherits the label.
3. Fatal gates stop composition: AI-ban detected (oss), secret exposure,
   destructive action without approval, fabricated evidence.
4. Handoffs: code-review -> evidence-audit (PR claims); oss-contribution ->
   code-review (own diff) -> evidence-audit (PR text); devops-incident ->
   evidence-audit (incident report); mcp risk checks -> evidence-audit
   (any public "safe/audited" wording is blocked until gates pass).
5. One skill owns the final verdict; others contribute evidence only.
6. Cost is reported: longer output without outcome gain is a negative.

## Gates before stronger claims
- MCP helper may be called an "audit" only after >=90% recall and >=85%
  precision on held-out fixtures NOT authored/tuned by the builder, zero
  missed critical credential/destructive cases. Until then: risk checks/lint.
- Evidence helper labels stay REFERENCE-*; "verified/proven" needs a human
  or agent opening the source and judging entailment.
