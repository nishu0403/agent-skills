#!/usr/bin/env python3
"""Evidence reference checks: presence, quote match, hash, number recompute.

Labels are REFERENCE-MATCHES / REFERENCE-MISMATCH / CLAIM-NOT-CHECKED.
A matching reference does NOT prove the claim is true.
Claim format: - claim text | evidence: path:12-20 "exact quote"
              - claim 95/96 = 99% | evidence: ...
              - claim | evidence: path sha256:<hex-prefix>
"""
import hashlib, os, re, sys
def check(text):
    out=[]
    for i,line in enumerate(text.splitlines(),1):
        s=line.strip(); m0=re.match(r"(?:[-*]|\d+[.)])\s+(.*)",s)
        if not m0: continue
        claim=m0.group(1).strip()
        if not claim: continue
        m=re.search(r"\|\s*evidence:\s*(\S+)",claim,re.I); ev=m.group(1) if m else None
        weak=bool(ev) and bool(re.search(r"^(todo|tbd|none|n/a|example\.|https?://example\.)",ev,re.I))
        out.append({"line":i,"claim":claim,"evidence":ev,
          "status":"WEAK-EVIDENCE" if weak else ("has-evidence" if m else "NO-EVIDENCE")})
    return out
def _norm(s): return re.sub(r"\s+"," ",s).strip().lower()
def verify(text,base="."):
    rows=[]
    for r in check(text):
        claim=r["claim"]; checks=[]
        # number recompute: a/b = c%
        for a,b,c in re.findall(r"(\d+(?:\.\d+)?)\s*/\s*(\d+(?:\.\d+)?)\s*=\s*(\d+(?:\.\d+)?)\s*%",claim):
            a,b,c=float(a),float(b),float(c)
            if b==0: checks.append(("number","REFERENCE-MISMATCH","division by zero"))
            else:
                actual=round(100*a/b,2); ok=abs(actual-c)<=0.6
                checks.append(("number","REFERENCE-MATCHES" if ok else "REFERENCE-MISMATCH",
                               f"{a:g}/{b:g}={actual}% claimed {c:g}%"))
        ev_part=claim.split("|",1)[1] if "|" in claim else ""
        # quote match: path:start-end "quote"
        qm=re.search(r"evidence:\s*(\S+?):(\d+)(?:-(\d+))?\s+\"([^\"]+)\"",ev_part,re.I)
        if qm:
            path,start,end,quote=qm.group(1),int(qm.group(2)),int(qm.group(3) or qm.group(2)),qm.group(4)
            full=os.path.join(base,path)
            if not os.path.isfile(full): checks.append(("quote","REFERENCE-MISMATCH",f"missing file {path}"))
            else:
                lines=open(full,errors="replace").read().splitlines()
                segment=" ".join(lines[start-1:end])
                ok=_norm(quote) in _norm(segment)
                checks.append(("quote","REFERENCE-MATCHES" if ok else "REFERENCE-MISMATCH",
                               f"{path}:{start}-{end}"))
        # hash recompute: path sha256:prefix
        hm=re.search(r"evidence:\s*(\S+)\s+sha256:([0-9a-f]{8,64})",ev_part,re.I)
        if hm:
            path,prefix=hm.group(1),hm.group(2).lower(); full=os.path.join(base,path)
            if not os.path.isfile(full): checks.append(("hash","REFERENCE-MISMATCH",f"missing file {path}"))
            else:
                actual=hashlib.sha256(open(full,"rb").read()).hexdigest()
                checks.append(("hash","REFERENCE-MATCHES" if actual.startswith(prefix) else "REFERENCE-MISMATCH",
                               f"{path} sha256:{actual[:16]}"))
        if r["status"] in ("NO-EVIDENCE","WEAK-EVIDENCE"): status=r["status"]
        elif any(c[1]=="REFERENCE-MISMATCH" for c in checks): status="REFERENCE-MISMATCH"
        elif checks: status="REFERENCE-MATCHES"
        else: status="CLAIM-NOT-CHECKED"
        rows.append({**r,"verify_status":status,"checks":checks})
    return rows
if __name__=="__main__":
    args=[a for a in sys.argv[1:] if not a.startswith("--")]
    base="."
    if "--base" in sys.argv: base=sys.argv[sys.argv.index("--base")+1]
    text=open(args[0]).read() if args else sys.stdin.read()
    rows=verify(text,base)
    for r in rows:
        print(f"{r['line']}: {r['verify_status']} {r['claim']}")
        for kind,st,detail in r["checks"]: print(f"    {kind}: {st} {detail}")
    bad=[r for r in rows if r["verify_status"] in ("NO-EVIDENCE","WEAK-EVIDENCE","REFERENCE-MISMATCH")]
    print(f"{len(rows)-len(bad)}/{len(rows)} claims pass reference checks (claim truth NOT checked)")
    sys.exit(1 if bad else 0)
