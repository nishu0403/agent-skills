"""Installer + validator/eval-checker robustness (Dec 27 gap-closing pass).
Pins the DeepSeek-flagged items after reproducing them: check_evals crashed
on bad JSON / missing keys / non-list; frontmatter parser failed CRLF, BOM,
quoted and folded scalars, silently took duplicate keys last-one-wins, and
validate_all crashed on a missing root."""
import json, pathlib, sys, tempfile, unittest
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "tools"))
import check_evals, install, validate_skills

class Frontmatter(unittest.TestCase):
    def test_crlf_and_bom(self):
        fm = validate_skills.parse_frontmatter(
            "\ufeff---\r\nname: x\r\ndescription: Use when y\r\n---\r\nbody")
        self.assertEqual(fm["name"], "x")
    def test_quoted_scalar_with_colon(self):
        fm = validate_skills.parse_frontmatter(
            '---\nname: "x"\ndescription: "Use when: y"\n---\n')
        self.assertEqual((fm["name"], fm["description"]), ("x", "Use when: y"))
    def test_folded_block_scalar(self):
        fm = validate_skills.parse_frontmatter(
            "---\nname: x\ndescription: >\n  Use when y\n  and z\n---\n")
        self.assertEqual(fm["description"], "Use when y and z")
    def test_duplicate_key_flagged_not_last_wins_silently(self):
        fm = validate_skills.parse_frontmatter(
            "---\nname: x\nname: evil\ndescription: Use when y\n---\n")
        self.assertIn("name", fm["__duplicate__"])
    def test_nested_metadata_does_not_leak(self):
        fm = validate_skills.parse_frontmatter(
            "---\nname: x\ndescription: Use when y\nmetadata:\n  name: evil\n---\n")
        self.assertEqual(fm["name"], "x")
    def test_missing_root_is_error_not_crash(self):
        self.assertTrue(validate_skills.validate_all("/nonexistent-xyz"))
        problems, _ = check_evals.check("/nonexistent-xyz")
        self.assertTrue(problems)

class EvalCheckerRobustness(unittest.TestCase):
    def _run(self, trig, task=None):
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d) / "s1" / "evals"; p.mkdir(parents=True)
            (p / "trigger-evals.json").write_text(trig)
            (p / "evals.json").write_text(task or json.dumps(
                {"skill_name": "s1", "evals": [
                    {"id": 1, "prompt": "p", "assertions": ["a"]}]}))
            return check_evals.check(d)
    def test_bad_json_reported(self):
        problems, _ = self._run("{oops"); self.assertTrue(problems)
    def test_missing_keys_reported(self):
        problems, _ = self._run(json.dumps([{"query": "x"}]))
        self.assertTrue(any("should_trigger" in p for p in problems))
    def test_non_list_reported(self):
        problems, _ = self._run(json.dumps({"a": 1})); self.assertTrue(problems)
    def test_non_dict_task_reported(self):
        good = json.dumps([{"query": f"q{i}", "should_trigger": i < 5}
                           for i in range(10)])
        problems, _ = self._run(good, task=json.dumps(["nope"]))
        self.assertTrue(problems)

class Installer(unittest.TestCase):
    def test_install_all_to_temp_dest(self):
        with tempfile.TemporaryDirectory() as d:
            installed, skipped, errors = install.install(dest=d)
            self.assertEqual((len(installed), skipped, errors), (6, [], []))
            for name in install.available():
                self.assertTrue((pathlib.Path(d) / name / "SKILL.md").is_file())
                self.assertFalse((pathlib.Path(d) / name / "scripts"
                                  / "__pycache__").exists())
    def test_no_overwrite_without_force_then_force(self):
        with tempfile.TemporaryDirectory() as d:
            install.install(dest=d)
            _, skipped, _ = install.install(dest=d)
            self.assertEqual(len(skipped), 6)
            installed, skipped, _ = install.install(dest=d, force=True)
            self.assertEqual((len(installed), skipped), (6, []))
    def test_single_skill_and_unknown(self):
        with tempfile.TemporaryDirectory() as d:
            installed, _, errors = install.install(
                dest=d, skills=["evidence-audit"])
            self.assertEqual((len(installed), errors), (1, []))
            _, _, errors = install.install(dest=d, skills=["nope"])
            self.assertTrue(errors)
    def test_dry_run_copies_nothing(self):
        with tempfile.TemporaryDirectory() as d:
            dest = str(pathlib.Path(d) / "skills")
            installed, _, _ = install.install(dest=dest, dry_run=True)
            self.assertEqual(len(installed), 6)
            self.assertFalse(pathlib.Path(dest).exists())
    def test_target_paths(self):
        self.assertTrue(str(install.target_dirs("claude", False, None)[0])
                        .endswith(".claude/skills"))
        self.assertTrue(str(install.target_dirs("codex", False, None)[0])
                        .endswith(".agents/skills"))
        self.assertEqual(len(install.target_dirs("all", False, None)), 2)

if __name__ == "__main__":
    unittest.main()
