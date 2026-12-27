#!/usr/bin/env python3
"""Hours to deadline and which hackathon phase you should be in."""
import sys
from datetime import datetime, timezone
def phase(hours_left,total=41):
    if total<=0: raise ValueError("total hours must be positive")
    if hours_left<=0: return "deadline passed"
    frac=hours_left/total
    if frac>0.4: return "build"
    if frac>0.2: return "freeze features: tests and demo data"
    if frac>0.08: return "record demo, write submission"
    return "submit now, then polish"
def hours_left(deadline_iso,now=None):
    d=datetime.fromisoformat(deadline_iso)
    if d.tzinfo is None: d=d.replace(tzinfo=timezone.utc)
    now=now or datetime.now(timezone.utc)
    return (d-now).total_seconds()/3600
if __name__=="__main__":
    try: h=hours_left(sys.argv[1])
    except Exception as e: print(f"error: {e} (use ISO with timezone, e.g. 2027-01-10T22:45+05:45)"); sys.exit(2)
    if "T" in sys.argv[1] and not any(c in sys.argv[1][10:] for c in "+-Zz"): print("warning: no timezone given, assumed UTC")
    total=float(sys.argv[2]) if len(sys.argv)>2 else 41
    print(f"{h:.1f} hours left -> {phase(h,total)}")
