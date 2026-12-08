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
        elif isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
            names.add(node.id)
    return names


LIST_CAPITALS = set("LABCMGHTPQRUVW")  # course habit: these capital letters name lists (N, K, S, I, J are numbers)
LIST_MAKERS = {"new_list", "new_matrix", "list", "extract"}


def _list_names(tree):
    """Names that clearly hold a list: assigned a list literal / new_list(...) or used with append."""
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            v = node.value
            maker = isinstance(v, (ast.List, ast.ListComp)) or (
                isinstance(v, ast.Call) and isinstance(v.func, ast.Name) and v.func.id in LIST_MAKERS)
            if maker:
                for t in node.targets:
                    if isinstance(t, ast.Name):
                        names.add(t.id)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "append":
            if isinstance(node.func.value, ast.Name):
                names.add(node.func.value.id)
    # aliases: M = L  (L being a list) makes M a list too
    for _ in range(2):
        for node in ast.walk(tree):
            if isinstance(node, ast.Assign) and isinstance(node.value, ast.Name) and node.value.id in names:
                for t in node.targets:
                    if isinstance(t, ast.Name):
                        names.add(t.id)
    # parameters that are used like lists: A[i] or len(A) (but not text[i] given to ord / chr)
    if isinstance(tree, ast.FunctionDef):
        params = set(a.arg for a in tree.args.args)
        numeric = set()  # parameters used as numbers: range(.. N ..), N - 1, N // 2, N < x ...
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "range":
                for a in node.args:
                    for sub in ast.walk(a):
                        if isinstance(sub, ast.Name):
                            numeric.add(sub.id)
            elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Sub, ast.Div, ast.FloorDiv, ast.Mod, ast.Pow)):
                for sub in ast.walk(node):
                    if isinstance(sub, ast.Name):
                        numeric.add(sub.id)
            elif isinstance(node, ast.Compare) and any(isinstance(o, (ast.Lt, ast.Gt, ast.LtE, ast.GtE)) for o in node.ops):
                for sub in ast.walk(node):
                    if isinstance(sub, ast.Name):
                        numeric.add(sub.id)
        # course convention: capitalised parameters (L, A, B, M...) are lists, unless used as numbers
        names.update(p for p in params if p in LIST_CAPITALS and p not in numeric)
        texty = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("ord", "chr"):
                for sub in ast.walk(node):
                    if isinstance(sub, ast.Name):
                        texty.add(sub.id)
        for node in ast.walk(tree):
            if isinstance(node, ast.Subscript) and isinstance(node.value, ast.Name):
                if node.value.id in params and node.value.id not in texty:
                    names.add(node.value.id)
            elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "len":
                if node.args and isinstance(node.args[0], ast.Name) and node.args[0].id in params and node.args[0].id not in texty:
                    names.add(node.args[0].id)
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Name) and node.value.id in names:
            for t in node.targets:
                if isinstance(t, ast.Name):
                    names.add(t.id)
    return names


def _scope_lists(tree):
    """id(node) -> the list-like names of the function that contains the node."""
    scope = {}

    def visit(node, names):
        for child in ast.iter_child_nodes(node):
            inner = _list_names(child) if isinstance(child, ast.FunctionDef) else names
            scope[id(child)] = inner
            visit(child, inner)

    top = _list_names(tree) if not any(isinstance(n, ast.FunctionDef) for n in tree.body) else set()
    visit(tree, top)
    return scope


def check_source(source, extra_allowed=()):
    """Returns a list of (line, message)."""
    try:
        tree = ast.parse(source)
        # the 2-line bootstrap (import os, sys / sys.path.insert(...)) lets the file run directly: ignore it
        tree.body = [n for n in tree.body if not (
            (isinstance(n, ast.Import) and [a.name for a in n.names] == ["os", "sys"]) or
            (isinstance(n, ast.Expr) and (ast.get_source_segment(source, n) or "").startswith("sys.path.insert(")))]
    except SyntaxError:
        return []
    allowed = ALLOWED_CALLS | set(extra_allowed)
    bound = _bound_names(tree)
    scope = _scope_lists(tree)
    problems = []
    current = {"lists": set()}
    # functions of this file that return a list (so that f(x) == L can be recognised)
    list_funcs = set(LIST_MAKERS) | {"histogram", "char_histogram"}
    for fn_node in ast.walk(tree):
        if isinstance(fn_node, ast.FunctionDef):
            inner = _list_names(fn_node)
            for r in ast.walk(fn_node):
                if isinstance(r, ast.Return) and r.value is not None and (
                        isinstance(r.value, (ast.List, ast.ListComp)) or (
                            isinstance(r.value, ast.Name) and r.value.id in inner)):
                    list_funcs.add(fn_node.name)

    def is_text(o):
        return (isinstance(o, ast.Constant) and isinstance(o.value, str)) or isinstance(o, ast.JoinedStr) or (
            isinstance(o, ast.Call) and isinstance(o.func, ast.Name) and o.func.id in ("str", "chr"))

    def is_list(o):
        if isinstance(o, ast.Call) and isinstance(o.func, ast.Name) and o.func.id in list_funcs:
            return True
        return isinstance(o, LIST_LIKE) or (isinstance(o, ast.Name) and o.id in current["lists"])

    def add(node, msg):
        problems.append((getattr(node, "lineno", 0), msg))

    for node in ast.walk(tree):
        current["lists"] = scope.get(id(node), set())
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
                    fine = isinstance(right, ast.Tuple) or (
                        isinstance(right, ast.Call) and isinstance(right.func, ast.Name) and right.func.id == "range")
                    if not fine:
                        add(node, "`in` on a list/string is not allowed: write the search loop yourself")
            if len(node.ops) > 1:
                add(node, "chained comparison (a < b < c) is not in the toolbox: use `and`")
            operands = [node.left] + list(node.comparators)
            if sum(1 for o in operands if is_list(o) and not isinstance(o, ast.Tuple)) >= 1 and any(
                isinstance(op, (ast.Eq, ast.NotEq)) for op in node.ops
            ) and sum(1 for o in operands if is_list(o) and not isinstance(o, ast.Tuple)) >= (
                    1 if any(isinstance(o, ast.List) for o in operands) else 2):
                add(node, "comparing lists with ==/!= is not allowed")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            add(node, "`/` gives a float: use `//` for an integer division")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Mult)):
            if (is_list(node.left) or is_list(node.right)) and not (is_text(node.left) or is_text(node.right)):
                add(node, "operators (+, *) on lists are not allowed")
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, (ast.Add, ast.Mult)):
            if is_text(node.value):
                pass
            elif is_list(node.value) or (isinstance(node.target, ast.Name) and node.target.id in current["lists"]):
                add(node, "operators (+=, *=) on lists are not allowed")
        elif isinstance(node, ast.IfExp):
            add(node, "the one-line `a if c else b` is not in the toolbox: write a normal if / else")
        elif isinstance(node, ast.Starred):
            add(node, "unpacking with * is not part of the course toolbox")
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
