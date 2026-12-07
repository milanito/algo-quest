"""Toolbox check: warns when you use tools the exam would not allow.

The goal of this course is to train ALGORITHMS, not Python tricks, so the exams
only give you a small set of tools.  This checker is advisory: it never stops
you from passing an exercise, it just tells you what the exam would reject.
"""
import ast
import builtins

ALLOWED_CALLS = {"len", "range", "print", "ord", "chr", "abs", "Exception", "NotImplementedError", "previous", "counted"}
ALLOWED_METHODS = {"append", "pop"}
LIST_LIKE = (ast.List, ast.ListComp, ast.Tuple)


def _bound_names(tree):
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            names.add(node.name)
            if isinstance(node, ast.FunctionDef):
                for a in node.args.args + node.args.kwonlyargs:
                    names.add(a.arg)
        elif isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
            names.add(node.id)
    return names


def check_source(source, extra_allowed=()):
    """Returns a list of (line, message)."""
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return []
    allowed = ALLOWED_CALLS | set(extra_allowed)
    bound = _bound_names(tree)
    problems = []

    def add(node, msg):
        problems.append((getattr(node, "lineno", 0), msg))

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            add(node, "import is not allowed in the exam")
        elif isinstance(node, ast.ImportFrom):
            if (node.module or "") != "algo_quest":
                add(node, "import is not allowed in the exam")
        elif isinstance(node, ast.Call):
            f = node.func
            if isinstance(f, ast.Name):
                if f.id in dir(builtins) and f.id not in allowed and f.id not in bound:
                    add(node, "`%s()` is not in the toolbox" % f.id)
            elif isinstance(f, ast.Attribute):
                if f.attr not in ALLOWED_METHODS and f.attr not in allowed:
                    add(node, "`.%s()` is not in the toolbox" % f.attr)
                elif f.attr == "pop" and (node.args or node.keywords):
                    add(node, "`pop(index)` is not allowed: only `pop()` with no argument")
        elif isinstance(node, ast.Subscript):
            sl = node.slice
            if isinstance(sl, ast.Slice):
                add(node, "slicing `L[a:b]` is not allowed (it hides a loop)")
        elif isinstance(node, ast.Compare):
            for op, right in zip(node.ops, node.comparators):
                if isinstance(op, (ast.In, ast.NotIn)):
                    add(node, "`in` on a list/string is not allowed: write the search loop yourself")
            operands = [node.left] + list(node.comparators)
            if any(isinstance(o, ast.List) for o in operands) and any(
                isinstance(op, (ast.Eq, ast.NotEq)) for op in node.ops
            ):
                add(node, "comparing lists with ==/!= is not allowed")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Mult)):
            if isinstance(node.left, LIST_LIKE) or isinstance(node.right, LIST_LIKE):
                add(node, "operators (+, *) on lists are not allowed")
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, (ast.Add, ast.Mult)):
            if isinstance(node.value, LIST_LIKE):
                add(node, "operators (+=, *=) on lists are not allowed")
        elif isinstance(node, (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)):
            add(node, "comprehensions are not allowed (write the loop)")
        elif isinstance(node, (ast.Lambda, ast.Dict, ast.Set)):
            add(node, "lambda / dict / set are not part of the course toolbox")
        elif isinstance(node, ast.Delete):
            add(node, "`del` is not allowed")

    seen = set()
    unique = []
    for p in sorted(problems):
        if p not in seen:
            seen.add(p)
            unique.append(p)
    return unique


def check_file(path, extra_allowed=()):
    with open(path, encoding="utf-8") as f:
        return check_source(f.read(), extra_allowed)
