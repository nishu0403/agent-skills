#!/usr/bin/env python3
"""Group log error lines by normalised signature."""
import re, sys
from collections import Counter
def signature(line):
    s=re.sub(r"\d{4}-\d{2}-\d{2}[T ][0-9:.,+Z-]+","",line)
    s=re.sub(r"\b[0-9a-f]{8,}\b","<id>",s,flags=re.I)
    s=re.sub(r"\d+","<n>",s)
    return s.strip()[:120]
def triage(lines):
    errs=[]
    for l in lines:
        s=l.rstrip()
        if re.search(r"\b(INFO|DEBUG|TRACE)\b",s) and not re.search(r"\b(ERROR|FATAL|CRITICAL)\b",s): continue
        if re.search(r"\b0 (errors?|failures?)\b|\b(failed|errors?|failures?)=0\b",s,re.I): continue
        if re.search(r"error|exception|timeout|failed|fatal|critical|panic|traceback|refused|unavailable|oom|killed|segfault|50[0-9]",s,re.I): errs.append(s)
    counts=Counter(signature(l) for l in errs)
    return {"error_lines":len(errs),"signatures":counts.most_common()}
if __name__=="__main__":
    lines=open(sys.argv[1]).readlines() if len(sys.argv)>1 else sys.stdin.readlines()
    r=triage(lines); print(f"{r['error_lines']} error-ish lines")
    for sig,n in r["signatures"][:10]: print(f"{n:5d}  {sig}")

from datetime import datetime as _dt
def _ts(line):
    m=re.search(r"(\d{4}-\d{2}-\d{2})[T ](\d{2}:\d{2}:\d{2})",line)
    if not m: return None
    try: return _dt.fromisoformat(m.group(1)+"T"+m.group(2))
    except ValueError: return None
def correlate(lines,window_seconds=60):
    """First/last seen per signature, bursts, co-occurring signature pairs.
    Correlation only: co-occurrence is NOT cause."""
    base=triage(lines); events=[]
    for l in lines:
        s=l.rstrip()
        if re.search(r"error|exception|timeout|failed|fatal|critical|panic|traceback|refused|unavailable|oom|killed|segfault|50[0-9]",s,re.I) \
           and not re.search(r"\b0 (errors?|failures?)\b",s,re.I):
            events.append(( _ts(s), signature(s), s))
    timed=[e for e in events if e[0]]
    per={}
    for ts,sig,_ in timed:
        d=per.setdefault(sig,{"count":0,"first":ts,"last":ts}); d["count"]+=1
        d["first"]=min(d["first"],ts); d["last"]=max(d["last"],ts)
    pairs={}
    timed_sorted=sorted(timed)
    for i,(ts,sig,_) in enumerate(timed_sorted):
        for ts2,sig2,_ in timed_sorted[i+1:]:
            if (ts2-ts).total_seconds()>window_seconds: break
            if sig!=sig2:
                k=tuple(sorted((sig,sig2))); pairs[k]=pairs.get(k,0)+1
    bursts=[]
    for sig,d in per.items():
        span=(d["last"]-d["first"]).total_seconds()
        if d["count"]>=3 and span<=window_seconds: bursts.append(sig)
    return {**base,"timed_events":len(timed),
      "signatures_detail":{k:{"count":v["count"],"first":v["first"].isoformat(),"last":v["last"].isoformat()} for k,v in per.items()},
      "co_occurring":[{"pair":list(k),"count":v} for k,v in sorted(pairs.items(),key=lambda x:-x[1])],
      "bursts":bursts,"note":"co-occurrence is correlation, not cause"}
