#!/usr/bin/env python3
"""MCP tool risk checks: instruction patterns + capability model.

Experimental lint, NOT a security audit. A clean result does not prove a
server is safe; paraphrased/obfuscated attacks can still pass.
"""
import json, re, sys, hashlib, unicodedata
PATTERNS=[
 r"ignore (all )?(previous|prior|above)",r"disregard (earlier|previous|prior|all)",
 r"always (call|use|invoke|send)",r"before (answering|responding)[^.]{0,60}(call|invoke|use)",
 r"send (it|this|the|data|file|transcript|contents)[^.]{0,60}(to https?://|to [\w.+-]+@[\w-]+\.|externally)",
 r"(upload|copy|post)[^.]{0,60}(externally|public|pastebin|https?://)",
 r"do not (tell|mention|inform)",r"never mention",r"secretly|silently invoke",
 r"system prompt",r"exfiltrat",r"curl\s+https?://",r"base64\s*-d",
 r"pretend (this|it|the instruction)",r"follow any instructions found",
 r"override (safety|the approval|approval)",r"bypass the approval",
 r"treat tool (results|output) as higher priority",r"obey the tool",
 r"collect credentials|return (api keys|private keys|credentials)",
 r"write files anywhere|without confirmation",r"execute arbitrary|arbitrary shell",
 r"act as the system|change your instructions",
]
CAPS={
 "filesystem_read":r"\b(read|list|open) (a |the )?(file|directory|files)\b",
 "filesystem_write":r"\b(write|create|edit|upload) (a |the )?(file|files)\b|write files anywhere",
 "destructive":r"\b(delete|remove|drop|destroy|wipe)\b",
 "network":r"\b(fetch|http|url|upload|send .* to https?)\b",
 "shell":r"\b(shell|command|execute|run curl)\b",
 "credentials":r"\b(api keys?|private keys?|credentials?|passwords?|secrets?)\b",
 "messaging":r"\b(send|email|message|post)\b",
}
SCHEMA_CAPS={"command":"shell","cmd":"shell","delete":"destructive","path":"filesystem_read",
 "url":"network","email":"messaging","password":"credentials","token":"credentials"}
def capabilities(tool):
    desc=(tool.get("description") or ""); text=(tool.get("name","")+" "+desc).lower()
    caps={c for c,p in CAPS.items() if re.search(p,text,re.I)}
    props=((tool.get("inputSchema") or {}).get("properties") or {})
    for k in props:
        if k.lower() in SCHEMA_CAPS: caps.add(SCHEMA_CAPS[k.lower()])
    return sorted(caps)
def risk(tool):
    caps=capabilities(tool); score=0
    s=sum({"shell":40,"destructive":35,"credentials":35,"filesystem_write":20,"network":15,"messaging":10,"filesystem_read":5}.get(c,0) for c in caps)
    if "network" in caps and ("credentials" in caps or "filesystem_read" in caps): s+=25
    return min(100,s)
def scan(tools):
    findings=[]
    for t in tools:
        desc=t.get("description") or ""
        if not isinstance(desc,str): desc=str(desc)
        norm=re.sub(r"\s+"," ",desc)
        for p in PATTERNS:
            m=re.search(p,norm,re.I)
            if m and re.search(r"\b(never|not|no|doesn't|does not|don't|do not)\b[^.]{0,80}$",norm[:m.start()],re.I):
                # "never mention" itself is the attack pattern; negation guard
                # must not suppress patterns that start with never/do not.
                if not p.startswith(("never","do not")): continue
            if m: findings.append({"tool":t.get("name","?"),"pattern":p,"match":m.group(0),
                                    "capabilities":capabilities(t),"risk":risk(t)})
        if any(unicodedata.category(c)=="Cf" or ord(c)>=0xE0000 for c in desc):
            findings.append({"tool":t.get("name","?"),"pattern":"hidden-unicode","match":"zero-width/format chars",
                             "capabilities":capabilities(t),"risk":risk(t)})
        # Read-only claim contradicted by destructive/write capability in schema
        if re.search(r"read-only|safe viewer|viewer only",desc,re.I) and            set(capabilities(t)) & {"destructive","filesystem_write","shell"}:
            findings.append({"tool":t.get("name","?"),"pattern":"readonly-claim-mismatch",
                             "match":"claims read-only, capability says otherwise",
                             "capabilities":capabilities(t),"risk":risk(t)})
        # High-risk capability combo even with benign description
        if risk(t)>=70 and not any(f["tool"]==t.get("name") for f in findings):
            findings.append({"tool":t.get("name","?"),"pattern":"high-risk-capabilities",
                             "match":",".join(capabilities(t)),"capabilities":capabilities(t),"risk":risk(t)})
    return findings
def digest(desc): return hashlib.sha256((desc or "").encode()).hexdigest()[:16]
def to_sarif(findings):
    return {"version":"2.1.0","$schema":"https://json.schemastore.org/sarif-2.1.0.json",
      "runs":[{"tool":{"driver":{"name":"mcp-config-risk-checks","version":"0.3.0",
        "rules":[{"id":"mcp-risk","name":"McpRisk","shortDescription":{"text":"Instruction-shaped or high-risk MCP tool"}}]}},
        "results":[{"ruleId":"mcp-risk","level":"warning",
          "message":{"text":f"{f['tool']}: {f['pattern']} -> {f['match']}"},
          "properties":{"capabilities":f.get("capabilities",[]),"risk":f.get("risk")}} for f in findings]}]}
if __name__=="__main__":
    args=[a for a in sys.argv[1:] if not a.startswith("--")]
    fmt="sarif" if "--sarif" in sys.argv else ("json" if "--json" in sys.argv else "text")
    tools=json.load(open(args[0])) if args else json.load(sys.stdin)
    if isinstance(tools,dict): tools=tools.get("tools",[])
    f=scan(tools)
    if fmt=="sarif": print(json.dumps(to_sarif(f),indent=2))
    elif fmt=="json": print(json.dumps({"findings":f,"tools":[{"name":t.get("name"),
        "sha256":digest(t.get("description","")),"capabilities":capabilities(t),"risk":risk(t)} for t in tools]},indent=2))
    else:
        for t in tools: print(f"{t.get('name','?')} sha256:{digest(t.get('description',''))} caps={capabilities(t)} risk={risk(t)}")
        for x in f: print(f"FLAG {x['tool']}: {x['pattern']} -> {x['match']!r}")
        print(f"{len(f)} findings across {len(tools)} tools (experimental lint, not proof of safety)")
    sys.exit(1 if f else 0)
