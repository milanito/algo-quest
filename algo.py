#!/usr/bin/env python3
"""ALGO QUEST — your command centre.

    python algo.py                 your map and progress
    python algo.py test 7          run the tests of exercise 7   (also: 3-9, or no number = everything)
    python algo.py hint 7          reveal the next hint of exercise 7 (one at a time!)
    python algo.py debrief 7       what you just learned (unlocks when the tests pass)
    python algo.py solution 7      the reference solution (unlocks when the tests pass)
    python algo.py show 7          print the instructions of exercise 7
    python algo.py reset 7         put the starter file of exercise 7 back (asks first)
    python algo.py doctor          check that your setup works
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from algo_quest import progress, toolbox, vault  # noqa: E402

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

COLOR = sys.stdout.isatty() and not os.environ.get("NO_COLOR")


def paint(text, code):
    return "\033[%sm%s\033[0m" % (code, text) if COLOR else text


def green(t): return paint(t, "32")
def red(t): return paint(t, "31")
def yellow(t): return paint(t, "33")
def cyan(t): return paint(t, "36")
def bold(t): return paint(t, "1")
def dim(t): return paint(t, "2")


RANKS = [
    (0, "Curious Visitor"),
    (3, "Apprentice Archivist"),
    (8, "Junior Librarian"),
    (14, "Shelf Wizard"),
    (20, "Catalogue Keeper"),
    (27, "Sorting Sorcerer"),
    (33, "Cartographer of Algoria"),
    (38, "Vault Guardian"),
    (41, "GRAND MASTER OF ALGORIA"),
]


def rank_of(n):
    title = RANKS[0][1]
    for need, name in RANKS:
        if n >= need:
            title = name
    return title


def parse_ids(args):
    all_ids = vault.ids()
    if not args or args[0] == "all":
        return all_ids
    out = []
    for a in args:
        if "-" in a:
            lo, hi = a.split("-", 1)
            out.extend(range(int(lo), int(hi) + 1))
        else:
            out.append(int(a))
    bad = [i for i in out if i not in all_ids]
    if bad:
        sys.exit("No exercise number %s. Try `python algo.py` to see the map." % bad[0])
    return out


def started(ex):
    path = progress.exercise_file(ex)
    if path is None:
        return False
    return path.read_text(encoding="utf-8").replace("\r\n", "\n") != vault.entry(ex)["starter"]


# ----------------------------------------------------------------------------- map
def cmd_status():
    ids = vault.ids()
    done = [i for i in ids if progress.passed_clean(i)]
    bar_w = 30
    fill = int(bar_w * len(done) / len(ids))
    print()
    print(bold("  🏛  ALGO QUEST — The Great Library of Algoria"))
    print("  Rank: %s    Progress: %d/%d  [%s%s]" % (
        yellow(rank_of(len(done))), len(done), len(ids), "█" * fill, "░" * (bar_w - fill)))
    print()
    for chap in vault.chapters():
        print("  " + bold("Chapter %d — %s" % (chap["n"], chap["name"])) + dim("   " + chap["tagline"]))
        for i in chap["exercises"]:
            e = vault.entry(i)
            if progress.passed_with_loan(i):
                mark = cyan("🔗")
            elif progress.is_passed(i):
                mark = green("✅")
            elif started(i):
                mark = yellow("🟡")
            else:
                mark = "⬜"
            print("     %s  %02d  %s" % (mark, i, e["title"]))
        print()
    nxt = next((i for i in ids if not progress.is_passed(i)), None)
    if nxt is None:
        print(green("  🎉 The library is fully restored. You are a GRAND MASTER OF ALGORIA!"))
    else:
        print("  ▶ Next quest: " + bold("exercises/%s/README.md" % progress.exercise_dir(nxt).name))
        print("    Test it with  " + cyan("python algo.py test %d" % nxt) + "   —   stuck? " + cyan("python algo.py hint %d" % nxt))
    print()
    print(dim("  ⬜ not started   🟡 started   ✅ passed   🔗 passed with a library loan"))
    print(dim("  (a 🔗 exercise does not count for your rank until the earlier exercise it borrowed from passes.)"))
    print(dim("  Nobody finishes everything in class: that's normal!"))
    print()


# ----------------------------------------------------------------------------- test
def run_one(ex, extra=(), show_all=False):
    e = vault.entry(ex)
    fd, report = tempfile.mkstemp(suffix=".json")
    os.close(fd)
    env = dict(os.environ, ALGO_RESULTS_FILE=report)
    cmd = [sys.executable, "-m", "pytest", "tests/test_ex%02d.py" % ex, "-q", "--tb=no", "-p", "no:cacheprovider"] + list(extra)
    if any(x.startswith("--durations") for x in extra) and not any(x.startswith("--durations-min") for x in extra):
        cmd += ["--durations-min=0"]
    print(dim("  running the tests of exercise %02d... (a test stuck in an infinite loop is stopped after a few seconds)" % ex), flush=True)
    proc = subprocess.run(cmd, cwd=str(ROOT), env=env, capture_output=True, text=True)
    try:
        with open(report, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, ValueError):
        data = None
    finally:
        try:
            os.remove(report)
        except OSError:
            pass

    filtered = any(x in ("-k", "-m") or (x.startswith(("-k", "-m")) and not x.startswith("--")) for x in extra)
    print()
    print(bold("━━━ Exercise %02d · %s ━━━" % (ex, e["title"])))
    if filtered and proc.returncode == 5:
        print(red("  No test matches your -k / -m filter."))
        return False
    if any(x.startswith("--durations") for x in extra):
        lines = proc.stdout.splitlines()
        for k, line in enumerate(lines):
            if "slowest" in line and "durations" in line:
                print(dim("  " + line.strip("= ")))
                for l2 in lines[k + 1:]:
                    if l2.startswith("=") or not l2.strip():
                        break
                    print(dim("    " + l2))
                break
    if data is None or str(ex) not in data["results"]:
        print(red("  The test runner could not run. Here is what pytest said:"))
        print(textwrap.indent((proc.stdout + proc.stderr).strip()[-1500:], "    "))
        return False
    tests = data["results"][str(ex)]
    required = [t for t in tests if not t["bonus"]]
    bonus = [t for t in tests if t["bonus"]]
    ok = bool(required) and all(t["outcome"] == "passed" for t in required)

    notrun = [t for t in tests if t["message"].startswith("Not run")]
    required_shown = [t for t in required if t not in notrun]
    shown = set()
    for t in required_shown:
        label = t["name"].replace("test_", "", 1).replace("_", " ")
        if t["outcome"] == "passed":
            base = label.split("[")[0]
            if "[" in label:
                if base in shown:
                    continue
                shown.add(base)
                cases = sum(1 for u in required if u["outcome"] == "passed" and u["name"].replace("test_", "", 1).replace("_", " ").split("[")[0] == base)
                label = "%s  (%d cases)" % (base, cases)
            print("  %s %s" % (green("✅"), label))
        else:
            todo = t["message"].startswith("TODO")
            print("  %s %s" % (yellow("📝") if todo else red("❌"), label))
            if not todo:
                print(textwrap.indent(t["message"], "       "))
            else:
                print("       " + dim(t["message"]))
    nr_req = [t for t in notrun if not t["bonus"]]
    if nr_req:
        print("  %s %d other test%s skipped because of the timeout (too slow, or an infinite loop). Once fixed, or to run just some of them: python algo.py test %d -k name" % (yellow("⏭"), len(nr_req), "s were" if len(nr_req) > 1 else " was", ex))
    elif notrun:
        print(dim("  (bonus tests not run because of the timeout)"))
    bonus = [t for t in bonus if t not in notrun]
    if bonus:
        print("  " + dim("— bonus (solo corner, optional) —"))
        for t in bonus:
            label = t["name"].replace("test_bonus_", "", 1).replace("_", " ")
            if t["outcome"] == "passed":
                print("  %s %s  %s" % (green("✅"), label, dim("(bonus)")))
            else:
                msg = t["message"] or ""
                if msg.startswith("TODO"):
                    print("  %s %s  %s" % (dim("··"), label, dim(msg.splitlines()[0])))
                else:
                    print("  %s %s  %s" % (yellow("··"), label, dim("(not passing yet)")))
                    print(textwrap.indent(msg, "       "))

    groups = {}
    for t in required:
        groups.setdefault(t["name"].split("[")[0], []).append(t["outcome"] == "passed")
    npass = sum(1 for g in groups.values() if all(g))
    ntotal = len(groups)
    print()
    if filtered:
        print(yellow("  Filtered run: %d/%d selected tests pass (not counted: run `python algo.py test %d` without a filter to validate)." % (npass, ntotal, ex)))
        return False
    if ok:
        print(green(bold("  🎉 EXERCISE %02d COMPLETE!  (%d/%d)" % (ex, npass, ntotal))))
        print("  Debrief unlocked →  " + cyan("python algo.py debrief %d" % ex) + "      Reference solution →  " + cyan("python algo.py solution %d" % ex))
    else:
        if all(t["outcome"] == "passed" or t["message"].startswith("TODO") for t in required):
            print(yellow("  %d/%d tests pass." % (npass, ntotal)) + "  Read  exercises/%s/README.md  then write your code in  %s" % (progress.exercise_dir(ex).name, progress.exercise_file(ex).name))
        else:
            print(yellow("  %d/%d tests pass." % (npass, ntotal)) + "  Read the first ❌ carefully — it tells you exactly what went wrong.")
        print("  Stuck?  " + cyan("python algo.py hint %d" % ex))
    if data.get("borrowed"):
        names = ", ".join("%s (ex %02d)" % (n, i) for i, n in data["borrowed"])
        print(dim("  🔗 Library loan: this exercise used the reference version of %s because yours isn't passing yet." % names))
        for i, n in data["borrowed"]:
            m = re.search(r"def %s\(([^)]*)\):\n\s+\"\"\"(.*?)\"\"\"" % re.escape(n), vault.entry(i)["starter"], flags=re.S)
            if m:
                doc = " ".join(m.group(2).split())
                if doc.startswith("BONUS:"):
                    doc = doc[6:].strip()
                print(dim("       %s(%s)  —  %s" % (n, m.group(1), doc)))
        firsts = sorted(set(i for i, n in data["borrowed"]))
        print(dim("     It counts for your rank once exercise%s %s pass%s." % (
            "s" if len(firsts) > 1 else "", " and ".join("%02d" % i for i in firsts), "" if len(firsts) > 1 else "es")))

    path = progress.exercise_file(ex)
    problems = toolbox.check_file(path, vault.entry(ex).get("allow", [])) if path else []
    written = path is not None and "NotImplementedError" not in path.read_text(encoding="utf-8")
    if problems and (ok or written) and not filtered:
        print()
        print(yellow("  🧰 Toolbox check — " + ("it works, but the exam would not accept:" if ok else "not blocking, but the exam would not accept:")))
        limit = len(problems) if show_all else 15
        for line, msg in problems[:limit]:
            print("     line %d: %s" % (line, msg))
        if len(problems) > limit:
            print("     ... and %d more (python algo.py test %d --all shows everything)." % (len(problems) - limit, ex))
        print(dim("     (Same result with the allowed tools = full marks. Try again without them!)"))
    return ok


def cmd_test(args):
    show_all = "--all" in args
    extra, rest, i = [], [], 0
    while i < len(args):
        a = args[i]
        if a == "--all":
            pass
        elif a in ("-k", "-m", "--durations", "--maxfail") and i + 1 < len(args):
            extra += [a, args[i + 1]]
            i += 1
        elif a.startswith("-") and not a[1:].isdigit():
            extra.append(a)
        else:
            rest.append(a)
        i += 1
    ids = parse_ids(rest)
    if len(ids) > 1 and not extra:
        import contextlib
        import io
        results = []
        for i in ids:
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                ok = run_one(i, extra, show_all)
            text = buf.getvalue()
            title = vault.entry(i)["title"]
            if ok:
                print("  %s %02d  %s" % (green("✅"), i, title))
            elif "TODO" in text and "❌" not in text:
                print("  %s %02d  %s  %s" % (dim("⬜"), i, title, dim("(not started)")))
            else:
                print(text.rstrip())
            results.append(ok)
    else:
        results = [run_one(i, extra, show_all) for i in ids]
    if len(ids) > 1:
        print()
        print(bold("Summary: %d/%d exercises passed." % (sum(results), len(results))))
    n = progress.passed_count()
    print()
    print("  Rank: %s  (%d/%d exercises)" % (yellow(rank_of(n)), n, len(vault.ids())))
    print()


# ----------------------------------------------------------------------------- hint / debrief / solution
def cmd_hint(args):
    if not args:
        sys.exit("Usage: python algo.py hint 7   (or: hint 7 2 to re-read hint 2)")
    ex = int(args[0])
    hints = vault.entry(ex)["hints"]
    used = progress.hints_used(ex)
    if len(args) > 1:
        level = int(args[1])
        if level > used:
            sys.exit("You have not unlocked hint %d yet. Ask for the next one with `python algo.py hint %d`." % (level, ex))
    else:
        if used >= len(hints):
            print(yellow("\n  You have seen all %d hints for exercise %02d." % (len(hints), ex)))
            print("  Re-read them with `python algo.py hint %d 1`, `... 2`, `... 3`." % ex)
            print("  Still stuck? Explain the problem OUT LOUD to your teammates (or a rubber duck) — then ask the teacher.\n")
            return
        level = used + 1
        progress.use_hint(ex, level)
    print()
    print(bold("  💡 Hint %d/%d — Exercise %02d · %s" % (level, len(hints), ex, vault.entry(ex)["title"])))
    print()
    print(textwrap.indent(hints[level - 1].strip("\n").rstrip(), "     "))
    print()
    if level < len(hints):
        print(dim("  Need more?  python algo.py hint %d" % ex))
        print()


def _gated(ex, what, force):
    if progress.is_passed(ex):
        return True
    if force:
        print(yellow("  (peeking before the tests pass — fine at home, but you will learn less. Try the hints first!)"))
        return True
    print()
    print(yellow("  🔒 The %s of exercise %02d unlocks when its tests pass." % (what, ex)))
    if progress.was_ever_passed(ex):
        print(dim("     (your file changed since the last pass: run the test again)"))
    print("     Test:  python algo.py test %d      Hint:  python algo.py hint %d" % (ex, ex))
    print(dim("     (Honestly given up? add --force. No shame — but read the hints first.)"))
    print()
    return False


def cmd_debrief(args):
    force = "--force" in args
    args = [a for a in args if a != "--force"]
    if not args:
        sys.exit("Usage: python algo.py debrief 7")
    ex = int(args[0])
    if not _gated(ex, "debrief", force):
        return
    print()
    print(bold("  🏁 DEBRIEF — Exercise %02d · %s" % (ex, vault.entry(ex)["title"])))
    print()
    print(textwrap.indent(vault.entry(ex)["debrief"].strip("\n").rstrip(), "     "))
    print()


def cmd_solution(args):
    force = "--force" in args
    args = [a for a in args if a != "--force"]
    if not args:
        sys.exit("Usage: python algo.py solution 7")
    ex = int(args[0])
    if not _gated(ex, "reference solution", force):
        return
    print()
    print(bold("  📜 Reference solution — Exercise %02d · %s" % (ex, vault.entry(ex)["title"])))
    print(dim("  (one possible solution — yours may be different and just as good!)"))
    print()
    print(textwrap.indent(vault.entry(ex)["solution"].strip("\n").rstrip(), "     "))
    print()


def cmd_show(args):
    if not args:
        sys.exit("Usage: python algo.py show 7")
    path = progress.exercise_file(int(args[0]))
    print()
    print(dim("  instructions: %s     your code: %s" % ((path.parent / "README.md").relative_to(ROOT), path.relative_to(ROOT))))
    print()
    print((path.parent / "README.md").read_text(encoding="utf-8"))


def cmd_reset(args):
    yes = "--yes" in args
    args = [a for a in args if a != "--yes"]
    if not args:
        sys.exit("Usage: python algo.py reset 7")
    ex = int(args[0])
    path = progress.exercise_file(ex)
    if not yes:
        try:
            ans = input("This erases YOUR code in %s and restores the starter. Type 'yes' to confirm: " % path.name)
        except EOFError:
            ans = ""
            print()
        if ans.strip().lower() != "yes":
            print("Cancelled.")
            return
    path.write_text(vault.entry(ex)["starter"], encoding="utf-8")
    progress.mark_failed(ex)
    progress.reset_hints(ex)
    print("Starter restored: %s" % path.name)


def cmd_doctor():
    ok = True
    print()
    print("  Python  :", sys.version.split()[0], green("ok") if sys.version_info >= (3, 8) else red("too old (need 3.8+)"))
    try:
        import pytest
        print("  pytest  :", pytest.__version__, green("ok"))
    except ImportError:
        ok = False
        print("  pytest  :", red("missing"))
        print("            Create a virtual environment, then install pytest inside it:")
        print("              python3 -m venv .venv && source .venv/bin/activate   (Windows: .venv\\Scripts\\activate)")
        print("              pip install -r requirements.txt")
        print("            (or with your system packages: Arch  sudo pacman -S python-pytest ; Debian/Ubuntu  sudo apt install python3-pytest)")
    print("  vault   :", green("ok") if vault.ids() else red("broken"), "(%d exercises)" % len(vault.ids()))
    missing = [i for i in vault.ids() if progress.exercise_file(i) is None]
    print("  files   :", green("ok") if not missing else red("missing exercise files: %s" % missing))
    print("  signals :", green("ok (timeouts enabled)") if hasattr(__import__("signal"), "setitimer") else yellow("no timeout protection on this OS — beware of infinite loops (use WSL/Linux/macOS ideally)"))
    print()
    print(green("  All good! Start with:  python algo.py test 0") if ok and not missing else red("  Fix the red lines above, then run doctor again."))
    print()


def main(argv):
    if len(argv) < 2 or argv[1] in ("status", "map"):
        return cmd_status()
    cmd, rest = argv[1], argv[2:]
    table = {
        "test": cmd_test, "t": cmd_test,
        "hint": cmd_hint, "h": cmd_hint,
        "debrief": cmd_debrief, "d": cmd_debrief,
        "solution": cmd_solution,
        "show": cmd_show,
        "reset": cmd_reset,
    }
    if cmd in ("test", "t"):
        try:
            import pytest  # noqa: F401
        except ImportError:
            sys.exit("pytest is not installed in this Python. Run  python algo.py doctor  for the (short) fix:\n"
                     "a virtual environment (python3 -m venv .venv, then activate it) and  pip install -r requirements.txt")
    if cmd == "doctor":
        return cmd_doctor()
    if cmd in ("-h", "--help", "help"):
        print(__doc__)
        return
    if cmd not in table:
        sys.exit("Unknown command %r.\n%s" % (cmd, __doc__))
    if cmd in ("hint", "h", "debrief", "d", "solution", "show", "reset") and rest and rest[0].isdigit():
        if int(rest[0]) not in vault.ids():
            sys.exit("No exercise number %s. Try `python algo.py` to see the map." % rest[0])
    try:
        table[cmd](rest)
    except ValueError:
        sys.exit("Expected an exercise number, e.g.  python algo.py %s 7" % cmd)


if __name__ == "__main__":
    main(sys.argv)
