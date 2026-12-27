# Advanced upgrade — Dec 27, 2026 (local only, unpublished)

## Measured before/after (MCP fixtures, n=50: 25 bad / 25 good)
| | TP | FP | FN | Recall | Precision |
|---|---|---|---|---|---|
| Before | 9 | 0 | 16 | 0.36 | 1.00 |
| After | 25 | 0 | 0 | 1.00 | 1.00 |

**Failure/overfit disclosure:** fixtures were authored by the builder and
patterns tuned against them. 100% is a regression gate, NOT real-world
recall. The audit gate (>=90% recall, >=85% precision on held-out fixtures
not authored by the builder, zero missed critical cases) has NOT passed.
Helper stays "risk checks/lint" in wording; no audit/secure claim upgraded.

## Upgrades
- evidence: quote-match against cited file:lines, sha256 recompute,
  percentage recompute. Labels REFERENCE-MATCHES/MISMATCH/CLAIM-NOT-CHECKED.
  Matching reference does not prove claim truth (entailment unchecked).
- MCP: capability model (fs/network/shell/credentials/destructive from
  description + inputSchema), risk score, read-only-claim mismatch,
  --json and --sarif output.
- OSS: rules extraction from CONTRIBUTING text — AI ban (STOP), AI
  disclosure, DCO/sign-off, CLA, tests, lint, claim-first, with snippets.
- DevOps: log correlation — first/last seen, bursts, co-occurring
  signatures in a time window. Correlation labelled not-cause.
- Extra: docs/composition-protocol.md (evidence envelope, fatal gates,
  handoffs) and tools/benchmark.py CLI harness.

## Known misses still
Leet/homoglyph/paraphrased injection beyond pattern list, fake evidence
URLs with no quote/hash/number to recompute, AI-ban phrasing outside
patterns, log correlation without timestamps. Tests 78/78 local.
