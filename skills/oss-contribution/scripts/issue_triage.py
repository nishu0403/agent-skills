#!/usr/bin/env python3
"""Triage a GitHub issue JSON before claiming it."""
import json, sys
def triage(issue):
    flags=[]; score=50
    if str(issue.get("state","")).lower()=="closed":
        return {"score":0,"flags":["issue is closed"],"verdict":"walk away or ask first"}
    if issue.get("assignees") or issue.get("assignee"): flags.append("already assigned"); score-=40
    if issue.get("linked_prs"): flags.append("linked PR exists"); score-=40
    labels=[str(l.get("name","") if isinstance(l,dict) else l).lower() for l in (issue.get("labels") or [])]
    if any("good first" in l or "help wanted" in l for l in labels): score+=20; flags.append("labelled for contributors")
    ncomments=issue.get("comments") or 0; ncomments=len(ncomments) if isinstance(ncomments,list) else ncomments
    if ncomments>20: flags.append("long thread: read all comments"); score-=10
    body=(issue.get("body") or "").lower()
    if "i'll work on" in body or "i will work on" in body: flags.append("someone claimed in thread"); score-=30
    return {"score":max(0,min(100,score)),"flags":flags,
            "verdict":"go" if score>=50 else "walk away or ask first"}
if __name__=="__main__":
    print(json.dumps(triage(json.load(open(sys.argv[1]))),indent=2))

import re as _re
RULE_PATTERNS={
 "ai_banned":r"(no|not|never|ban(ned)?|prohibit\w*|forbid\w*)[^.]{0,60}\b(ai|llm|chatgpt|generated)\b|\bai[- ]generated (code|prs?|contributions?) (is|are) not (accepted|allowed|welcome)",
 "ai_disclosure":r"(disclose|declare|label)[^.]{0,60}\b(ai|llm)\b|ai (use|assistance) (must|should) be (disclosed|declared)",
 "dco_signoff":r"signed-off-by|developer certificate of origin|\bdco\b|sign your commits|signed commits",
 "cla":r"\bcla\b|contributor license agreement",
 "tests_required":r"(add|include|write) (a |an )?(regression )?tests?|tests? (are|is) required|run the (full )?test suite",
 "format_lint":r"\b(lint|formatter|prettier|black|gofmt|rustfmt|eslint)\b",
 "claim_first":r"(comment|ask) (first|before)|wait to be assigned|get assigned before",
 "no_fix_others":r"do not (open|submit) (fix )?prs? for (other|someone)",
}
def extract_rules(texts):
    """texts: dict filename->content or plain string. Returns rule->evidence snippets."""
    if isinstance(texts,str): texts={"text":texts}
    found={}
    for name,content in texts.items():
        for rule,pat in RULE_PATTERNS.items():
            for m in _re.finditer(pat,content or "",_re.I):
                start=max(0,m.start()-40); snippet=(content[start:m.end()+40]).replace("\n"," ").strip()
                found.setdefault(rule,[]).append({"file":name,"snippet":snippet})
    return found
def triage_with_rules(issue,repo_texts):
    base=triage(issue); rules=extract_rules(repo_texts)
    flags=list(base["flags"]); score=base["score"]
    if "ai_banned" in rules: flags.append("AI contributions banned: STOP, do not use agent"); score=0
    if "ai_disclosure" in rules: flags.append("AI disclosure required")
    if "dco_signoff" in rules: flags.append("DCO/signed commits required")
    if "cla" in rules: flags.append("CLA required")
    if "claim_first" in rules: flags.append("claim/assignment required before PR")
    verdict="stop" if "ai_banned" in rules else base["verdict"]
    return {**base,"score":score,"flags":flags,"verdict":verdict,"rules":sorted(rules)}
