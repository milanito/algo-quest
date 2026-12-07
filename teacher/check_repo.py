"""Integrity checks for the whole repo (teacher tool): python teacher/check_repo.py

 * every relative markdown link resolves
 * every `previous(n, "name")` points to a function that exists in exercise n
 * every "ex NN" mention in the statements is an existing exercise
 * starters import cleanly and every function is a TODO stub
"""
import ast
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
errors = []

# 1. markdown links
for md in list(ROOT.glob("*.md")) + list((ROOT / "exercises").glob("*/README.md")):
    text = md.read_text(encoding="utf-8")
    for target in re.findall(r"\]\(([^)#\s]+)\)", text):
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        if not (md.parent / target).exists():
            errors.append("%s: broken link %s" % (md.relative_to(ROOT), target))

# 2. previous(n, "name")
defs = {}
for f in (ROOT / "exercises").glob("ex*/ex*.py"):
    n = int(f.name[2:4])
    defs[n] = set(re.findall(r"^def (\w+)\(", f.read_text(encoding="utf-8"), flags=re.M))
for f in (ROOT / "exercises").glob("ex*/ex*.py"):
    for n, name in re.findall(r'previous\((\d+),\s*"(\w+)"\)', f.read_text(encoding="utf-8")):
        if int(n) not in defs or name not in defs[int(n)]:
            errors.append("%s: previous(%s, %r) does not exist" % (f.name, n, name))
        if int(n) >= int(f.name[2:4]):
            errors.append("%s: previous(%s, ...) points forward" % (f.name, n))

# 3. "ex NN" mentions
ids = set(defs)
for md in (ROOT / "exercises").glob("*/README.md"):
    me = int(md.parent.name[2:4])
    for n in re.findall(r"\bex(?:ercise)?s? (\d{2})\b", md.read_text(encoding="utf-8")):
        if int(n) not in ids:
            errors.append("%s mentions unknown exercise %s" % (md.parent.name, n))

# 4. starters are clean stubs
for f in sorted((ROOT / "exercises").glob("ex*/ex*.py")):
    tree = ast.parse(f.read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            if "NotImplementedError" not in ast.dump(node):
                errors.append("%s: %s is not a TODO stub" % (f.name, node.name))

# 5. reference solutions never get a toolbox warning
from algo_quest import toolbox, vault  # noqa: E402
for ex in vault.ids():
    for line, msg in toolbox.check_source(vault.entry(ex)["solution"]):
        errors.append("ex%02d reference solution, line %d: toolbox warning: %s" % (ex, line, msg))

# 6. vault texts keep their indentation (hint / debrief / solution printed by algo.py)
import textwrap  # noqa: E402
for ex in vault.ids():
    for k, h in enumerate(vault.entry(ex)["hints"]):
        if textwrap.dedent(h) != h or h != h.strip("\n").rstrip():
            errors.append("ex%02d hint %d is not dedented/trimmed" % (ex, k + 1))

print("%d problem(s)" % len(errors))
for e in errors:
    print(" -", e)
sys.exit(1 if errors else 0)
