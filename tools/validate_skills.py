#!/usr/bin/env python3
"""Validate skills against the Agent Skills spec (agentskills.io).
Checks: frontmatter present, name matches folder, name format, description
1-1024 chars with a when-to-use clause, compatibility <=500, SKILL.md <500
lines, no reserved words in name, referenced scripts exist.

Frontmatter parsing handles the YAML shapes real skills use: CRLF, BOM,
quoted scalars, folded/literal block scalars (> and |), and nested
metadata (indented keys never leak into top-level fields). Duplicate
top-level keys are an error, not last-one-wins. Malformed input produces
error strings, never a traceback.
"""
import json, os, pathlib, re, sys
RESERVED = ("anthropic", "claude")

def _unquote(v):
    v = v.strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        inner = v[1:-1]
        if v[0] == '"':
            inner = inner.replace('\\"', '"').replace("\\\\", "\\")
        else:
            inner = inner.replace("''", "'")
        return inner
    return v

def parse_frontmatter(text):
    """Return dict of top-level scalar fields, or None if no frontmatter.
    Duplicate keys are recorded under '__duplicate__' so callers can error."""
    if not isinstance(text, str):
        return None
    text = text.lstrip("\ufeff")
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    if not lines or lines[0].strip() != "---":
        return None
    fm, duplicates = {}, []
    i = 1
    while i < len(lines):
        line = lines[i]
        if line.strip() in ("---", "..."):
            if duplicates:
                fm["__duplicate__"] = ",".join(duplicates)
            return fm
        m = re.match(r"^([A-Za-z][A-Za-z0-9_-]*):\s*(.*)$", line)
        if m:  # top-level key only; indented lines belong to nested maps
            key, val = m.group(1), m.group(2).strip()
            if val in (">", "|", ">-", "|-", ">+", "|+"):
                block, i = [], i + 1
                while i < len(lines) and (lines[i].startswith((" ", "\t"))
                                          or not lines[i].strip()):
                    block.append(lines[i].strip()); i += 1
                joiner = " " if val.startswith(">") else "\n"
                val = joiner.join(b for b in block if b)
                if key in fm: duplicates.append(key)
                fm[key] = val
                continue
            if key in fm: duplicates.append(key)
            fm[key] = _unquote(val)
        i += 1
    return None  # unclosed

def validate_skill(path):
    errors = []; name = os.path.basename(os.path.normpath(str(path)))
    skill = os.path.join(str(path), "SKILL.md")
    if not os.path.isfile(skill):
        return [f"{name}: SKILL.md missing"]
    try:
        text = pathlib.Path(skill).read_text(encoding="utf-8", errors="replace")
    except OSError as e:
        return [f"{name}: SKILL.md unreadable: {e}"]
    fm = parse_frontmatter(text)
    if fm is None:
        return [f"{name}: frontmatter missing or unclosed"]
    if "__duplicate__" in fm:
        errors.append(f"{name}: duplicate frontmatter key(s): {fm['__duplicate__']}")
    n = fm.get("name", "")
    if n != name:
        errors.append(f"{name}: frontmatter name {n!r} != folder")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", n or "") or len(n) > 64:
        errors.append(f"{name}: name must be 1-64 lowercase letters/numbers/hyphens")
    if any(r in n for r in RESERVED):
        errors.append(f"{name}: reserved word in name")
    d = fm.get("description", "")
    if not 1 <= len(d) <= 1024:
        errors.append(f"{name}: description must be 1-1024 chars (got {len(d)})")
    if "use when" not in d.lower():
        errors.append(f"{name}: description needs a 'Use when...' clause")
    if len(fm.get("compatibility", "")) > 500:
        errors.append(f"{name}: compatibility >500 chars")
    if text.count("\n") + 1 >= 500:
        errors.append(f"{name}: SKILL.md must be under 500 lines")
    ev = os.path.join(str(path), "evals", "trigger-evals.json")
    if os.path.isfile(ev):
        try:
            cases = json.loads(pathlib.Path(ev).read_text(encoding="utf-8"))
            if not isinstance(cases, list):
                raise ValueError("top level must be a list")
            qs = [c.get("query") if isinstance(c, dict) else None for c in cases]
            if any(not isinstance(q, str) or not q for q in qs):
                errors.append(f"{name}: every eval case needs a query string")
            elif len(qs) != len(set(qs)):
                errors.append(f"{name}: duplicate eval queries")
            if not any(isinstance(c, dict) and c.get("should_trigger") is True
                       for c in cases):
                errors.append(f"{name}: no trigger evals")
            if not any(isinstance(c, dict) and c.get("should_trigger") is False
                       for c in cases):
                errors.append(f"{name}: no non-trigger evals")
            if any(not isinstance(c, dict)
                   or not isinstance(c.get("should_trigger"), bool) for c in cases):
                errors.append(f"{name}: should_trigger must be bool")
        except Exception as e:
            errors.append(f"{name}: trigger-evals.json invalid: {e}")
    for ref in sorted(set(re.findall(r"scripts/([a-z0-9_]+\.py)", text))):
        if not os.path.isfile(os.path.join(str(path), "scripts", ref)):
            errors.append(f"{name}: referenced script scripts/{ref} missing")
    return errors

def validate_all(root):
    if not os.path.isdir(str(root)):
        return [f"{root}: skills directory not found"]
    errors = []
    for entry in sorted(os.listdir(root)):
        p = os.path.join(str(root), entry)
        if os.path.isdir(p):
            errors += validate_skill(p)
    return errors

if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "skills"
    errs = validate_all(root)
    skills = ([e for e in os.listdir(root)
               if os.path.isdir(os.path.join(root, e))]
              if os.path.isdir(root) else [])
    for e in errs: print("ERROR", e)
    print(f"{len(skills)} skills checked, {len(errs)} errors")
    sys.exit(1 if errs else 0)
