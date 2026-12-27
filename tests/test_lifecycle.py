import importlib.util, pathlib, tempfile, unittest, os
spec=importlib.util.spec_from_file_location("install", pathlib.Path(__file__).parent.parent/"install.py")
install=importlib.util.module_from_spec(spec); spec.loader.exec_module(install)
class Lifecycle(unittest.TestCase):
    def setUp(self): self.tmp=tempfile.TemporaryDirectory(); self.dest=self.tmp.name
    def tearDown(self): self.tmp.cleanup()
    def test_upgrade_preserves_custom(self):
        install.install(dest=self.dest,skills=["evidence-audit"])
        custom=pathlib.Path(self.dest)/"evidence-audit"/"my-notes.md"; custom.write_text("mine")
        installed,skipped,errors=install.install(dest=self.dest,skills=["evidence-audit"],force=True)
        self.assertEqual(errors,[]); self.assertTrue(custom.exists()); self.assertEqual(custom.read_text(),"mine")
    def test_uninstall_preserves_custom(self):
        install.install(dest=self.dest,skills=["evidence-audit"])
        custom=pathlib.Path(self.dest)/"evidence-audit"/"my-notes.md"; custom.write_text("mine")
        removed,skipped,errors=install.uninstall(dest=self.dest,skills=["evidence-audit"])
        self.assertEqual(errors,[]); self.assertTrue(custom.exists())
        self.assertFalse((pathlib.Path(self.dest)/"evidence-audit"/"SKILL.md").exists())
    def test_uninstall_clean_removes_dir(self):
        install.install(dest=self.dest,skills=["evidence-audit"])
        install.uninstall(dest=self.dest,skills=["evidence-audit"])
        self.assertFalse((pathlib.Path(self.dest)/"evidence-audit").exists())
    def test_symlink_refused(self):
        target=pathlib.Path(self.dest)/"elsewhere"; target.mkdir()
        link=pathlib.Path(self.dest)/"evidence-audit"; link.symlink_to(target)
        installed,skipped,errors=install.install(dest=self.dest,skills=["evidence-audit"],force=True)
        self.assertTrue(errors)
    def test_path_traversal_refused(self):
        for bad in ["../evidence-audit","a/b","..","Evidence-Audit"]:
            installed,skipped,errors=install.install(dest=self.dest,skills=[bad])
            self.assertTrue(errors,bad)
    def test_manifest_written(self):
        install.install(dest=self.dest,skills=["evidence-audit"])
        self.assertTrue((pathlib.Path(self.dest)/"evidence-audit"/install.MANIFEST).exists())
if __name__=="__main__": unittest.main()
