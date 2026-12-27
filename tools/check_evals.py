#!/usr/bin/env python3
"""Check eval sets are complete and balanced. This does NOT run an agent:
it cannot prove a skill triggers correctly in a live model. It proves the
eval files exist, parse, cover trigger and non-trigger cases, and that task
evals carry assertions. Run the prompts through your agent to score them.

Malformed files (bad JSON, wrong types, missing keys) are reported as
problems with the skill name attached, never as a traceback.
"""
import json, os, sys

def _load(path, name, problems):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError) as e:
        problems.append(f"{name}: {os.path.basename(path)} invalid: {e}")
        return None

def check(root):
    problems, totals = [], {"trigger": 0, "non_trigger": 0, "task": 0, "hard_negative": 0}
    if not os.path.isdir(str(root)):
        return [f"{root}: skills directory not found"], totals
    for name in sorted(os.listdir(root)):
        path = os.path.join(str(root), name)
        if not os.path.isdir(path):
            continue
        trig_file = os.path.join(path, "evals", "trigger-evals.json")
        task_file = os.path.join(path, "evals", "evals.json")
        missing = False
        for f in (trig_file, task_file):
            if not os.path.isfile(f):
                problems.append(f"{name}: missing {os.path.relpath(f, root)}")
                missing = True
        if missing:
            continue
        cases = _load(trig_file, name, problems)
        if cases is not None:
            if not isinstance(cases, list):
                problems.append(f"{name}: trigger-evals.json must be a list")
            else:
                valid = []
                for c in cases:
                    if (not isinstance(c, dict)
                            or not isinstance(c.get("query"), str)
                            or not isinstance(c.get("should_trigger"), bool)):
                        problems.append(
                            f"{name}: eval case needs query string + "
                            f"should_trigger bool, got {c!r}")
                    else:
                        valid.append(c)
                t = sum(1 for c in valid if c["should_trigger"])
                n = len(valid) - t
                totals["trigger"] += t; totals["non_trigger"] += n
                if t < 5 or n < 5:
                    problems.append(
                        f"{name}: need >=5 trigger and >=5 non-trigger, got {t}/{n}")
                trig_q = {c["query"].lower() for c in valid if c["should_trigger"]}
                for c in valid:
                    if not c["should_trigger"] and c["query"].lower() in trig_q:
                        problems.append(
                            f"{name}: query in both sets: {c['query']!r}")
        tasks = _load(task_file, name, problems)
        if tasks is not None:
            if not isinstance(tasks, dict):
                problems.append(f"{name}: evals.json must be an object")
            else:
                if tasks.get("skill_name") != name:
                    problems.append(f"{name}: evals.json skill_name mismatch")
                evals = tasks.get("evals")
                if not isinstance(evals, list) or not evals:
                    problems.append(f"{name}: evals.json needs a non-empty evals list")
                else:
                    for e in evals:
                        totals["task"] += 1
                        if (not isinstance(e, dict) or not e.get("prompt")
                                or not e.get("assertions")):
                            problems.append(
                                f"{name}: task eval "
                                f"{e.get('id') if isinstance(e, dict) else e!r} "
                                f"missing prompt/assertions")
        hard_file = os.path.join(path, "evals", "hard-negatives.json")
        if not os.path.isfile(hard_file):
            problems.append(f"{name}: missing evals/hard-negatives.json")
        else:
            hard = _load(hard_file, name, problems)
            if isinstance(hard, list):
                if len(hard) < 4: problems.append(f"{name}: need >=4 hard negatives")
                for c in hard:
                    if not isinstance(c,dict) or c.get("should_trigger") is not False or not c.get("query"):
                        problems.append(f"{name}: hard negative must be should_trigger=false with query")
                    else: totals["hard_negative"] += 1
    return problems, totals

if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "skills"
    problems, totals = check(root)
    for p in problems:
        print("ERROR", p)
    print(f"{totals['trigger']} trigger + {totals['non_trigger']} non-trigger "
          f"+ {totals['task']} task + {totals.get('hard_negative',0)} hard-negative evals, {len(problems)} problems")
    print("Note: structure check only. No live agent was run.")
    sys.exit(1 if problems else 0)
