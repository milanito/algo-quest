#!/usr/bin/env python3
"""Teacher build script.

Reads  teacher/src/exNN.py  (one authoring file per exercise) and generates:

    exercises/exNN_slug/README.md   the statement of the exercise
    exercises/exNN_slug/exNN_slug.py  the starter file students edit
    tests/test_exNN.py              the tests
    teacher/solutions/exNN_slug.py  the reference solution (plain text, for you)
    algo_quest/vault.dat            sealed hints + debriefs + solutions + starters
    teacher/TEACHER_GUIDE.md        exam mapping, levels, timings
    README.md                       exercise table (between the markers)

Run from the repository root:   python teacher/build.py
"""
import importlib.util
import re
import shutil
import sys
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from algo_quest import vault  # noqa: E402

CHAPTERS = {
    1: ("The Reading Room", "scan, count, swap: your first steps"),
    2: ("The Pattern Hall", "shapes hidden in a sequence"),
    3: ("The Counting Desk", "histograms and the art of counting"),
    4: ("The Numbers Wing", "digits, sequences and cycles"),
    5: ("The Sorting Guild", "put order on the shelves, one card at a time"),
    6: ("The Fast Corridor", "dichotomy, merging and divide and conquer"),
    7: ("The Map Room", "matrices"),
    8: ("The Forbidden Wing", "where the big ideas hide"),
}

TOOLBOX = """\
🧰 Toolbox (same spirit as the exams): len(), range(), L.append(x), L.pop() with no
   argument, tuples, if / while / for, raise Exception("...").
   ✘ no sorted/min/max/sum..., no slicing L[a:b], no list operators (+ * ==),
   ✘ no `x in L`, no comprehensions, no dict/set, no imports.
   The point is the ALGORITHM, not Python tricks. `python algo.py test N` warns you
   if you drift away from the toolbox (it never blocks you).{extra}"""

REQUIRED = ["ID", "SLUG", "TITLE", "CHAPTER", "STORY", "MISSION", "EXAMPLES", "LINK", "TEAM", "SOLO",
            "STARTER", "SOLUTION", "TESTS", "HINTS", "DEBRIEF", "TEACHER"]


def load_src(path):
    spec = importlib.util.spec_from_file_location(path.stem, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    missing = [k for k in REQUIRED if not hasattr(mod, k)]
    if missing:
        sys.exit("%s: missing fields %s" % (path.name, missing))
    mod.STARTER = bootstrap(mod.STARTER)
    mod.SOLUTION = bootstrap(mod.SOLUTION)
    return mod


BOOTSTRAP = (
    "import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)\n"
    "sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), \"..\", \"..\"))\n"
    "from algo_quest import previous")


def bootstrap(text):
    if "from algo_quest import previous" in text and "import os, sys" not in text:
        text = text.replace("from algo_quest import previous", BOOTSTRAP, 1)
    return text


def block(text):
    return "\n".join(("   " + l) if l.strip() else "" for l in text.strip("\n").split("\n"))


def banner(m):
    extra = getattr(m, "RULES", "").strip()
    extra = ("\n" + block(extra)) if extra else ""
    tb = TOOLBOX.format(extra=extra)
    chap = CHAPTERS[m.CHAPTER]
    n = m.ID
    parts = [
        "╔" + "═" * 70 + "╗",
        "   EXERCISE %02d — %s" % (n, m.TITLE),
        "   Chapter %d · %s" % (m.CHAPTER, chap[0]),
        "╚" + "═" * 70 + "╝",
        "",
        "📖 STORY",
        block(m.STORY),
        "",
        "🎯 MISSION",
        block(m.MISSION),
        "",
        "🧪 EXAMPLES",
        block(m.EXAMPLES),
        "",
        "📏 RULES",
        "   " + tb,
        "",
        "🔗 LINK WITH WHAT YOU ALREADY BUILT",
        block(m.LINK),
        "",
        "🗣  TEAM TALK — 3 minutes, BEFORE anyone touches the keyboard",
        block(m.TEAM),
        "",
        "🧍 SOLO CORNER — on your own, at home, after the debrief",
        block(m.SOLO),
        "",
        "▶  Test it    : python algo.py test %d" % n,
        "💡 Stuck?     : python algo.py hint %d        (hints arrive one at a time)" % n,
        "🏁 Passed?    : python algo.py debrief %d     (unlocks when the tests pass)" % n,
    ]
    text = "\n".join(parts)
    assert '"""' not in text, "triple quotes inside banner of ex%02d" % n
    return '"""\n' + text + '\n"""\n'


def short_header(m):
    n = m.ID
    text = "\n".join([
        "EXERCISE %02d - %s" % (n, m.TITLE),
        "",
        "Instructions : README.md (in this folder)   or   python algo.py show %d" % n,
        "Test it      : python algo.py test %d" % n,
        "Stuck?       : python algo.py hint %d        (one hint at a time)" % n,
        "Passed?      : python algo.py debrief %d     (unlocks when the tests pass)" % n,
        "Toolbox      : len, range, append, pop(), tuples, raise Exception (see README.md)",
    ])
    assert '"""' not in text
    return '"""\n' + text + '\n"""\n'


def paragraphs(text):
    return textwrap.dedent(text).strip("\n")


MODS = {}


def borrowed_box(m):
    """List of the functions imported from earlier exercises, with their signature and one line."""
    lines = []
    for ex, name in re.findall(r'previous\((\d+), "(\w+)"\)', m.STARTER):
        src = MODS[int(ex)].STARTER
        mm = re.search(r"def %s\(([^)]*)\):\n\s+\"\"\"(.*?)\"\"\"" % name, src, flags=re.S)
        doc = " ".join(mm.group(2).split()) if mm else ""
        if doc.startswith("BONUS:"):
            doc = doc[6:].strip()
        sig = "%s(%s)" % (name, mm.group(1) if mm else "...")
        lines.append("- `%s` (exercise %02d): %s" % (sig, int(ex), doc))
    if not lines:
        return ""
    return ("**Functions borrowed from earlier exercises** (the file imports them for you; "
            "if yours does not pass yet, the reference version is lent to you):\n\n" + "\n".join(lines))


def readme_md(m):
    n = m.ID
    chap = CHAPTERS[m.CHAPTER]
    extra = getattr(m, "RULES", "").strip()
    rules = [
        "- Allowed: `len`, `range`, `append`, `pop()` with no argument, tuples, `raise Exception(\"...\")`, `print`"
        + ", `ord`, `chr`, `abs`.",
        "- Not allowed: `sorted`/`min`/`max`/`sum`, `.index()`/`.count()`/`.split()` and other methods, slicing `L[a:b]`,",
        "  list operators (`+`, `*`, `==`), `x in L`, comprehensions, dictionaries, sets, imports, one-line `a if c else b`,",
        "  chained comparisons (`a < b < c`: write `a < b and b < c`), `*` unpacking.",
        "  The point is the **algorithm**, not Python tricks.",
        "  `python algo.py test %d` warns you if you drift away from the toolbox (it never blocks you)." % n,
    ]
    if extra:
        rules.append("")
        rules.append(paragraphs(extra))
    parts = [
        "# Exercise %02d — %s" % (n, m.TITLE),
        "",
        "_Chapter %d · %s_ &nbsp;|&nbsp; code to write: [`ex%02d_%s.py`](ex%02d_%s.py)" % (m.CHAPTER, chap[0], n, m.SLUG, n, m.SLUG),
        "",
        "## 📖 Story", "", paragraphs(m.STORY), "",
        "## 🎯 Mission", "", "```text", paragraphs(m.MISSION), "```", "",
        "## 🧪 Examples", "", "```text", paragraphs(m.EXAMPLES), "```", "",
        "## 📏 Rules", "", "\n".join(rules), "",
        "## 🔗 Link with what you already built", "", paragraphs(m.LINK), "", borrowed_box(m), "",
        "## 🗣️ Team talk — 3 minutes, BEFORE anyone touches the keyboard", "", paragraphs(m.TEAM), "",
        "## 🎒 Solo corner — on your own, at home, after the debrief", "", paragraphs(m.SOLO), "",
        "---", "",
        "```bash",
        "python algo.py test %d      # run the tests" % n,
        "python algo.py hint %d      # a tip (one at a time, 3 in total)" % n,
        "python algo.py debrief %d   # unlocked when the tests pass" % n,
        "```", "",
    ]
    return "\n".join(parts)


def func_names(code):
    return set(n for n in re.findall(r"^def (\w+)\(", code, flags=re.M) if not n.startswith("_"))


def main():
    srcs = sorted((ROOT / "teacher" / "src").glob("ex*.py"))
    mods = [load_src(p) for p in srcs]
    MODS.update({m.ID: m for m in mods})
    ids = [m.ID for m in mods]
    assert ids == sorted(set(ids)), "duplicate or unsorted ids: %s" % ids
    for old in (ROOT / "exercises").glob("ex*"):
        if old.is_dir():
            shutil.rmtree(old)
        else:
            old.unlink()
    for old in (ROOT / "tests").glob("test_ex*.py"):
        old.unlink()
    for old in (ROOT / "teacher" / "solutions").glob("ex*.py"):
        old.unlink()
    (ROOT / "exercises" / "__init__.py").write_text('"""Your exercises live here. Edit them, then run: python algo.py test N"""\n', encoding="utf-8")

    data = {"chapters": [], "ex": {}}
    by_chapter = {}
    for m in mods:
        assert func_names(m.STARTER) == func_names(m.SOLUTION), "ex%02d: starter/solution functions differ: %s vs %s" % (
            m.ID, sorted(func_names(m.STARTER)), sorted(func_names(m.SOLUTION)))
        names = func_names(m.STARTER)
        bonus = re.search(r"BONUS\s+(\w+)\(", m.SOLO)
        if bonus:
            assert bonus.group(1) in names, "ex%02d: SOLO names %s() which is not in the starter" % (m.ID, bonus.group(1))
        for line in m.MISSION.split("\n"):
            mo = re.match(r"^\s{0,4}(\w+)\(\w*(?:, ?\w+)*\)\s{2,}", line)
            if mo:
                assert mo.group(1) in names or mo.group(1) in ("ord", "chr"), "ex%02d: MISSION names %s() which is not in the starter" % (m.ID, mo.group(1))
        assert len(m.HINTS) == 3, "ex%02d needs exactly 3 hints" % m.ID
        fname = "ex%02d_%s.py" % (m.ID, m.SLUG)
        starter = short_header(m) + "\n" + m.STARTER.strip("\n") + "\n"
        edir = ROOT / "exercises" / ("ex%02d_%s" % (m.ID, m.SLUG))
        edir.mkdir(parents=True, exist_ok=True)
        (edir / fname).write_text(starter, encoding="utf-8")
        (edir / "README.md").write_text(readme_md(m), encoding="utf-8")
        header = (
            '"""Tests for exercise %02d - %s.\n\nRun them with:  python algo.py test %d\n"""\n'
            "import pytest  # noqa: F401\n"
            "from algo_quest.testkit import (  # noqa: F401\n"
            "    fn, eq, is_none, check, fits, unchanged, module_of, raises, Spy, counted, plain,\n"
            "    calls_in, creates_list, pops_with_argument, loops_over,\n)\n\n"
            "EX = %d\n\n\n" % (m.ID, m.TITLE, m.ID, m.ID)
        )
        (ROOT / "tests" / ("test_ex%02d.py" % m.ID)).write_text(header + m.TESTS.strip("\n") + "\n", encoding="utf-8")
        (ROOT / "teacher" / "solutions" / fname).write_text(m.SOLUTION.strip("\n") + "\n", encoding="utf-8")
        data["ex"]["%02d" % m.ID] = {
            "slug": m.SLUG, "title": m.TITLE, "chapter": m.CHAPTER,
            "hints": [textwrap.dedent(h).strip("\n").rstrip() for h in m.HINTS], "debrief": m.DEBRIEF.strip(),
            "solution": m.SOLUTION.strip("\n") + "\n", "starter": starter,
            "allow": list(getattr(m, "ALLOW", [])),
        }
        by_chapter.setdefault(m.CHAPTER, []).append(m.ID)

    for n in sorted(by_chapter):
        data["chapters"].append({"n": n, "name": CHAPTERS[n][0], "tagline": CHAPTERS[n][1], "exercises": by_chapter[n]})
    (ROOT / "algo_quest" / "vault.dat").write_bytes(vault.seal(data))

    # ---- README table
    rows = []
    for ch in data["chapters"]:
        rows.append("\n**Chapter %d — %s** · _%s_\n" % (ch["n"], ch["name"], ch["tagline"]))
        rows.append("| # | Exercise | Folder |\n|---|----------|--------|")
        for i in ch["exercises"]:
            e = data["ex"]["%02d" % i]
            rows.append("| %02d | %s | [`exercises/ex%02d_%s/`](exercises/ex%02d_%s/README.md) |" % (i, e["title"], i, e["slug"], i, e["slug"]))
    table = "\n".join(rows)
    readme = ROOT / "README.md"
    if readme.exists():
        text = readme.read_text(encoding="utf-8")
        text = re.sub(r"<!-- EXERCISES:START -->.*<!-- EXERCISES:END -->",
                      lambda _: "<!-- EXERCISES:START -->\n" + table + "\n<!-- EXERCISES:END -->", text, flags=re.S)
        readme.write_text(text, encoding="utf-8")

    # ---- teacher guide
    lines = ["# Teacher guide\n",
             "Level: 1 (warm-up) → 10 (research-grade for first-years). Minutes = expected time for a *group of 4*.\n",
             "| # | Exercise | Level | ~min | Inspired by | What it really trains |",
             "|---|----------|:-----:|:----:|-------------|-----------------------|"]
    for m in mods:
        t = m.TEACHER
        lines.append("| %02d | %s | %s | %s | %s | %s |" % (m.ID, m.TITLE, t["level"], t["minutes"], t["source"], t["trains"]))
    lines.append("\n## Notes per exercise\n")
    for m in mods:
        lines.append("### %02d · %s\n\n%s\n" % (m.ID, m.TITLE, m.TEACHER["notes"].strip()))
    (ROOT / "teacher" / "TEACHER_GUIDE.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("built %d exercises" % len(mods))


if __name__ == "__main__":
    main()
