#!/usr/bin/env python3
"""Summarise a unified diff: size, tests touched, TODOs, secret-shaped strings."""
import re, sys
SECRET=re.compile(r"(api[_-]?key|secret|password|token)\s*[:=]\s*\(?\s*['\"][^'\"]{8,}",re.I)
def analyse(diff):
    files=re.findall(r"^\+\+\+ b/(.+)$",diff,re.M)
    if not files: files=re.findall(r"^rename to (.+)$",diff,re.M)
    added=[l[1:] for l in diff.splitlines() if l.startswith("+") and not re.match(r"\+\+\+ (b/|/dev/null)",l)]
    removed=[l for l in diff.splitlines() if l.startswith("-") and not re.match(r"--- (a/|/dev/null)",l)]
    files=[f for f in files if f!="/dev/null"]
    tests=[f for f in files if re.search(r"(^|/)(tests?|specs?)(/|_)|(_test|_spec|\.test|\.spec)\.|(^|/)conftest\.py$",f,re.I)]
    return {"files":files,"added":len(added),"removed":len(removed),"test_files":tests,
      "todos":[a.strip() for a in added if re.search(r"\b(todo|fixme)\b",a,re.I)],
      "secrets":list(dict.fromkeys(a.strip()[:60] for a in added+[" ".join(added)] if SECRET.search(a) and not re.search(r"(your[-_]|example|placeholder|changeme|xxx+|environ|getenv|process\.env|\$\{|<[^>]+>)",a,re.I)))}
if __name__=="__main__":
    r=analyse(sys.stdin.read())
    print(f"{len(r['files'])} files, +{r['added']} -{r['removed']}, test files: {r['test_files'] or 'NONE'}")
    for t in r["todos"]: print("TODO added:",t)
    for s in r["secrets"]: print("SECRET-SHAPED:",s)
    sys.exit(1 if r["secrets"] else 0)
