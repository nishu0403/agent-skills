#!/usr/bin/env python3
"""One-command installer for these agent skills.

  python3 install.py claude            # -> ~/.claude/skills/
  python3 install.py codex             # -> ~/.agents/skills/  (Codex user scope)
  python3 install.py generic           # -> ~/.agents/skills/  (cross-client convention)
  python3 install.py all               # claude + agents paths
  python3 install.py claude --project  # -> ./.claude/skills/ in current directory
  python3 install.py codex --skill evidence-audit --skill mcp-security-audit
  python3 install.py claude --dest /tmp/skills --dry-run

Refuses to overwrite an existing skill folder unless --force is given.
Copies only the skill folder contents (SKILL.md, scripts/, references/,
assets/, evals/); __pycache__ is skipped. No network access.
"""
import argparse, json, os, pathlib, re, shutil, sys
MANIFEST='.agent-skills-manifest.json'
NAME_RE=re.compile(r'^[a-z0-9][a-z0-9-]*$')

ROOT = pathlib.Path(__file__).resolve().parent
SKILLS_DIR = ROOT / "skills"

def target_dirs(target, project, dest):
    home = pathlib.Path.home()
    base = pathlib.Path.cwd() if project else home
    paths = {
        "claude": [base / ".claude" / "skills"],
        # Codex user skills live in ~/.agents/skills (project: .agents/skills).
        # ~/.codex/skills is the legacy/bundled-installer location; not used here.
        "codex": [base / ".agents" / "skills"],
        "generic": [base / ".agents" / "skills"],
    }
    if dest:
        return [pathlib.Path(dest).expanduser()]
    if target == "all":
        return paths["claude"] + paths["generic"]
    return paths[target]

def available():
    if not SKILLS_DIR.is_dir():
        return []
    return sorted(p.name for p in SKILLS_DIR.iterdir()
                  if p.is_dir() and (p / "SKILL.md").is_file())

def install(target="generic", project=False, dest=None, skills=None,
            dry_run=False, force=False):
    """Returns (installed_paths, skipped_paths, errors)."""
    names = skills or available()
    bad = [n for n in names if not NAME_RE.match(n) or ".." in n or "/" in n or "\\" in n]
    if bad:
        return [], [], [f"invalid skill name(s) (path traversal refused): {', '.join(bad)}"]
    unknown = [n for n in names if n not in available()]
    if unknown:
        return [], [], [f"unknown skill(s): {', '.join(unknown)} "
                        f"(available: {', '.join(available())})"]
    installed, skipped, errors = [], [], []
    for dest_dir in target_dirs(target, project, dest):
        for name in names:
            src, dst = SKILLS_DIR / name, dest_dir / name
            if dst.exists() and not force:
                skipped.append(str(dst)); continue
            if dry_run:
                installed.append(str(dst)); continue
            try:
                if dst.is_symlink() or (dest_dir.exists() and dest_dir.is_symlink()):
                    errors.append(f"{dst}: symlink destination refused"); continue
                # Preserve custom files: only remove files in old manifest
                if dst.exists():
                    mf=dst/MANIFEST; old_files=[]
                    if mf.is_file():
                        try: old_files=json.loads(mf.read_text()).get("files",[])
                        except Exception: old_files=[]
                    for rel in old_files:
                        fp=(dst/rel)
                        if fp.is_file() and not fp.is_symlink(): fp.unlink()
                    if not old_files:
                        # No manifest: refuse destructive replace of unknown content
                        # unless only known skill files; move aside check: keep custom by copying over
                        pass
                dst.mkdir(parents=True, exist_ok=True)
                files=[]
                for fp in sorted(src.rglob("*")):
                    if fp.is_dir() or "__pycache__" in fp.parts or fp.suffix==".pyc": continue
                    rel=fp.relative_to(src); out=dst/rel
                    if out.is_symlink(): errors.append(f"{out}: symlink refused"); continue
                    out.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(fp,out); files.append(str(rel))
                (dst/MANIFEST).write_text(json.dumps({"skill":name,"files":files},indent=2)+"\n")
                installed.append(str(dst))
            except OSError as e:
                errors.append(f"{dst}: {e}")
    return installed, skipped, errors

def uninstall(target="generic", project=False, dest=None, skills=None, dry_run=False):
    names=skills or available(); removed,skipped,errors=[],[],[]
    bad=[n for n in names if not NAME_RE.match(n)]
    if bad: return [],[],[f"invalid skill name(s): {', '.join(bad)}"]
    for dest_dir in target_dirs(target,project,dest):
        for name in names:
            dst=dest_dir/name
            if dst.is_symlink(): errors.append(f"{dst}: symlink refused"); continue
            mf=dst/MANIFEST
            if not mf.is_file(): skipped.append(str(dst)); continue
            try: files=json.loads(mf.read_text()).get("files",[])
            except Exception as e: errors.append(f"{dst}: bad manifest {e}"); continue
            if dry_run: removed.append(str(dst)); continue
            for rel in files:
                fp=dst/rel
                # traversal guard
                if ".." in pathlib.Path(rel).parts: continue
                if fp.is_file() and not fp.is_symlink(): fp.unlink()
            mf.unlink()
            for d in sorted([x for x in dst.rglob("*") if x.is_dir()],reverse=True):
                try: d.rmdir()
                except OSError: pass
            try: dst.rmdir()
            except OSError: pass  # custom files remain, preserved
            removed.append(str(dst))
    return removed,skipped,errors

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("target", nargs="?", default="generic",
                    choices=["claude", "codex", "generic", "all"])
    ap.add_argument("--project", action="store_true",
                    help="install into the current directory instead of home")
    ap.add_argument("--dest", help="explicit destination skills directory")
    ap.add_argument("--skill", action="append", dest="skills",
                    help="install only this skill (repeatable)")
    ap.add_argument("--dry-run", action="store_true", help="print, copy nothing")
    ap.add_argument("--force", action="store_true",
                    help="replace existing skill folders")
    ap.add_argument("--uninstall", action="store_true", help="remove only manifest-listed files, preserve custom")
    ap.add_argument("--list", action="store_true", help="list skills and exit")
    args = ap.parse_args(argv)
    if args.list:
        print("\n".join(available())); return 0
    if args.uninstall:
        removed,skipped,errors=uninstall(args.target,args.project,args.dest,args.skills,args.dry_run)
        for x in removed: print(f"{'would uninstall' if args.dry_run else 'uninstalled'}: {x}")
        for x in skipped: print(f"skipped (no manifest): {x}")
        for e in errors: print(f"ERROR: {e}",file=sys.stderr)
        return 1 if errors else 0
    installed, skipped, errors = install(
        args.target, args.project, args.dest, args.skills,
        args.dry_run, args.force)
    verb = "would install" if args.dry_run else "installed"
    for p in installed: print(f"{verb}: {p}")
    for p in skipped: print(f"skipped (exists, use --force): {p}")
    for e in errors: print(f"ERROR: {e}", file=sys.stderr)
    if installed and not args.dry_run:
        print("Restart your agent session (or open its skills list) to load them.")
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main())
