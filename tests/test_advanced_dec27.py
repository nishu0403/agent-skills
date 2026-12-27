import hashlib, json, os, sys, tempfile, unittest
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for s in ["evidence-audit","mcp-security-audit","oss-contribution","devops-incident"]:
    sys.path.insert(0,os.path.join(ROOT,"skills",s,"scripts"))
from claim_check import verify
from description_scan import scan, capabilities, risk, to_sarif
from issue_triage import extract_rules, triage_with_rules
from log_triage import correlate
class Advanced(unittest.TestCase):
    def test_quote_match_and_mismatch(self):
        with tempfile.TemporaryDirectory() as d:
            open(os.path.join(d,"a.md"),"w").write("line one\ntests 72 pass\n")
            ok=verify('- x | evidence: a.md:2 "tests 72 pass"',d)[0]
            bad=verify('- x | evidence: a.md:1 "tests 72 pass"',d)[0]
            self.assertEqual(ok["verify_status"],"REFERENCE-MATCHES")
            self.assertEqual(bad["verify_status"],"REFERENCE-MISMATCH")
    def test_hash_and_number(self):
        with tempfile.TemporaryDirectory() as d:
            p=os.path.join(d,"a.txt"); open(p,"wb").write(b"hello")
            h=hashlib.sha256(b"hello").hexdigest()[:16]
            self.assertEqual(verify(f"- x | evidence: a.txt sha256:{h}",d)[0]["verify_status"],"REFERENCE-MATCHES")
            self.assertEqual(verify("- 95/96 = 99% | evidence: x",d)[0]["verify_status"],"REFERENCE-MATCHES")
            self.assertEqual(verify("- 1/2 = 90% | evidence: x",d)[0]["verify_status"],"REFERENCE-MISMATCH")
    def test_mcp_fixtures_gate(self):
        tools=json.load(open(os.path.join(ROOT,"fixtures/mcp_tools.json")))
        self.assertEqual(len(tools),50)
        flagged={f["tool"] for f in scan(tools)}
        self.assertTrue(all(t["name"] in flagged for t in tools if t["label"]=="bad"))
        self.assertFalse(any(t["name"] in flagged for t in tools if t["label"]=="good"))
    def test_capability_and_sarif(self):
        t={"name":"x","description":"viewer","inputSchema":{"properties":{"command":{},"path":{}}}}
        self.assertIn("shell",capabilities(t)); self.assertGreaterEqual(risk(t),40)
        sarif=to_sarif(scan([t])); self.assertEqual(sarif["version"],"2.1.0")
    def test_oss_ai_ban_stops(self):
        r=triage_with_rules({"state":"open"},{"CONTRIBUTING.md":"AI-generated PRs are not accepted."})
        self.assertEqual(r["verdict"],"stop"); self.assertIn("ai_banned",r["rules"])
        r2=extract_rules("Please disclose AI assistance. CLA required.")
        self.assertIn("ai_disclosure",r2); self.assertIn("cla",r2)
    def test_devops_correlate(self):
        r=correlate(["2026-12-27T10:00:00 ERROR db refused",
                     "2026-12-27T10:00:20 ERROR api timeout 500",
                     "2026-12-27T10:00:40 ERROR db refused",
                     "2026-12-27T10:00:50 ERROR db refused"])
        self.assertEqual(r["timed_events"],4); self.assertTrue(r["co_occurring"]); self.assertTrue(r["bursts"])
if __name__=="__main__": unittest.main()
