# Contributing

One skill per PR. A new skill needs: spec-valid frontmatter
(`python3 tools/validate_skills.py skills` passes), a helper script or a
stated reason it has none, a test for the helper, an example in
`assets/`, and an eval set in `evals/` (at least 5 trigger and 5
non-trigger prompts; `python3 tools/check_evals.py skills` enforces it). Claims in the README need evidence or they get cut. That rule
applies to me too.
