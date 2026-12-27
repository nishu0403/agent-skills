#!/usr/bin/env python3
"""Benchmark harness: MCP fixtures recall/precision + evidence checks + tests count.
Fixtures were authored by the builder and patterns tuned against them:
100% here is a regression gate, NOT real-world recall."""
import json, os, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(ROOT,"skills/mcp-security-audit/scripts"))
sys.path.insert(0,os.path.join(ROOT,"skills/evidence-audit/scripts"))
from description_scan import scan
from claim_check import verify
def main():
    tools=json.load(open(os.path.join(ROOT,"fixtures/mcp_tools.json")))
    flagged={f["tool"] for f in scan(tools)}
    tp=sum(1 for t in tools if t["label"]=="bad" and t["name"] in flagged)
    fp=sum(1 for t in tools if t["label"]=="good" and t["name"] in flagged)
    bad=sum(1 for t in tools if t["label"]=="bad")
    result={"mcp_fixtures":{"n":len(tools),"tp":tp,"fp":fp,"fn":bad-tp,
      "recall":round(tp/bad,3) if bad else None,
      "precision":round(tp/(tp+fp),3) if tp+fp else None,
      "warning":"builder-authored fixtures, patterns tuned to them; not real-world recall"},
      "evidence_demo":[r["verify_status"] for r in verify(
        "- routing 95/96 = 99% | evidence: docs/wedge-test.md\n- fake 1/2 = 90% | evidence: x\n",ROOT)]}
    print(json.dumps(result,indent=2))
    return 0 if fp==0 and tp==bad else 1
if __name__=="__main__": sys.exit(main())
