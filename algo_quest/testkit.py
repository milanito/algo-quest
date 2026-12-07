"""Helpers used by the tests in tests/.  (You do not need to read this file.)"""
import sys

import pytest

from . import loader
from .spy import Spy, counted, plain  # noqa: F401  (re-exported for the tests)

_LAST = {"call": "", "expect": False}


def short(x, limit=70):
    s = repr(x)
    if len(s) > limit:
        s = s[: limit - 1] + "…"
    return s


def _student_frame(exc):
    tb = exc.__traceback__
    frames = []
    while tb is not None:
        fname = tb.tb_frame.f_code.co_filename
        if "exercises" in fname.replace("\\", "/").split("/"):
            frames.append((fname.replace("\\", "/").split("/")[-1], tb.tb_lineno))
        tb = tb.tb_next
    if not frames:
        return ""
    where = "%s, line %d" % frames[-1]
    if frames[0][0] != frames[-1][0]:  # the crash is inside a function borrowed from another exercise
        where += " (borrowed function; it was called from YOUR %s, line %d: check the arguments you give it)" % frames[0]
    return where


def fn(ex, name):
    """fn(7, "reverse") -> a callable that runs YOUR `reverse` from exercise 7."""

    def call(*args, **kwargs):
        shown = "%s(%s)" % (
            name,
            ", ".join([short(a) for a in args] + ["%s=%s" % (k, short(v)) for k, v in kwargs.items()]),
        )
        _LAST["call"] = shown
        try:
            mod = loader.load_for_tests(ex)
        except SyntaxError as e:
            raise AssertionError("Your file has a syntax error: %s (line %s)" % (e.msg, e.lineno))
        except FileNotFoundError as e:
            raise AssertionError(str(e))
        if not hasattr(mod, name):
            raise AssertionError("I can't find a function called `%s` in your file." % name)
        try:
            return getattr(mod, name)(*args, **kwargs)
        except NotImplementedError:
            pytest.fail("TODO: `%s` is not written yet." % name, pytrace=False)
        except (AssertionError, pytest.fail.Exception, TimeoutError):
            raise
        except RecursionError:
            if _RECURSION_SHOWN:
                raise AssertionError("%s -> RecursionError again (same cause as the first one above)." % shown)
            _RECURSION_SHOWN.append(1)
            raise AssertionError(
                "%s -> RecursionError: the recursion is too deep for this input.\n"
                "   Either a base case is missing, or the method is too weak for this input\n"
                "   (many equal values? a very long chain?): use the method suggested in the statement." % shown)
        except Exception as e:  # the student's code crashed
            if _LAST["expect"] and type(e) is Exception:
                raise  # a deliberate `raise Exception(...)`, asked by the exercise
            where = _student_frame(e)
            raise AssertionError(
                "%s crashed: %s: %s%s" % (shown, type(e).__name__, e, ("   <- " + where) if where else "")
            )

    call.__name__ = name
    return call


def module_of(ex):
    """The module object of exercise `ex` (student's, or the reference one)."""
    return loader.load_for_tests(ex)


def eq(got, expected, note="", what="returned"):
    same = got == expected
    if isinstance(got, bool) != isinstance(expected, bool):
        same = False  # True must be True, not 1
    if same:
        return
    lines = [
        "%s" % _LAST["call"] if _LAST["call"] else "your function",
        "   %-8s : %s" % (what, short(got, 90)),
        "   expected : %s" % short(expected, 90),
    ]
    if got is None and expected is not None and what == "returned":
        lines.append("   (your function returned None: did you forget `return`? `print` is not `return`)")
    elif isinstance(got, bool) != isinstance(expected, bool) and got == expected:
        lines.append("   (a %s was expected, but you returned a %s)" % (type(expected).__name__, type(got).__name__))
    if note:
        lines.append("   (%s)" % note)
    raise AssertionError("\n".join(lines))


def is_none(got, why="a function that works IN PLACE must not return anything (like list.sort())"):
    if got is not None:
        raise AssertionError("%s\n   returned : %s\n   but %s" % (_LAST["call"], short(got), why))


def check(cond, message):
    if not cond:
        raise AssertionError(message)


_RECURSION_SHOWN = []


def fits(value, limit, what, advice=None):
    """Assert value <= limit with a readable message (for 'cost' checks)."""
    if value > limit:
        raise AssertionError(
            "%s\n   %s: %d  — but at most %d are allowed.\n"
            "   %s"
            % (_LAST["call"], what, value, limit,
               advice or "Too much work for this input size: compare with the cost announced in the statement\n"
               "   (read each cell once, no extra pass, no needless swap, or a smarter algorithm).")
        )


def unchanged(original_copy, L, what="input list"):
    if list(L) != list(original_copy):
        hint = ""
        if len(L) < len(original_copy):
            hint = "\n   (the list got SHORTER: did you pop(0) / pop() elements out of it? Read it with indices instead of consuming it.)"
        raise AssertionError(
            "%s\n   your function modified the %s!\n   before : %s\n   after  : %s%s"
            % (_LAST["call"], what, short(original_copy, 90), short(list(L), 90), hint)
        )


def raises(f, *args):
    """Assert that f(*args) deliberately does `raise Exception("...")`."""
    _LAST["expect"] = True
    try:
        f(*args)
    except AssertionError as e:
        if "crashed" in str(e):
            raise AssertionError(str(e) + "\n   (the exercise wants you to `raise Exception(\"...\")` yourself in that case)")
        raise
    except Exception as e:
        return e
    finally:
        _LAST["expect"] = False
    raise AssertionError("%s\n   returned normally, but it should `raise Exception(...)` here" % _LAST["call"])


# ----------------------------------------------------------------------------- source checks
# A few statements make promises about HOW the code is written ("one loop",
# "no other list"). Counting reads cannot prove that, so these helpers read the
# source of the function (the student's, or the reference one in teacher mode).
def _function_node(ex, name):
    import ast
    from . import progress, vault

    if loader.solutions_mode():
        source = vault.entry(ex)["solution"]
    else:
        source = progress.exercise_file(ex).read_text(encoding="utf-8")
    for node in ast.parse(source).body:
        if isinstance(node, ast.FunctionDef) and node.name == name:
            if "NotImplementedError" in ast.dump(node):
                # nothing to inspect yet: stay red, exactly like the other tests of an untouched file
                pytest.fail("TODO: `%s` is not written yet." % name, pytrace=False)
            return node
    raise AssertionError("function `%s` not found in the exercise file" % name)


def _walk_no_defs(node):
    import ast

    for child in ast.iter_child_nodes(node):
        if isinstance(child, (ast.FunctionDef, ast.Lambda)):
            continue
        yield child
        for sub in _walk_no_defs(child):
            yield sub


def calls_in(ex, name):
    """Names of everything called inside the function (f(...) -> 'f', x.f(...) -> 'f')."""
    import ast

    found = set()
    for n in _walk_no_defs(_function_node(ex, name)):
        if isinstance(n, ast.Call):
            f = n.func
            if isinstance(f, ast.Name):
                found.add(f.id)
            elif isinstance(f, ast.Attribute):
                found.add(f.attr)
    return found


def creates_list(ex, name):
    """True if the function writes a list literal ([] or [a, b]) or calls append / new_list."""
    import ast

    for n in _walk_no_defs(_function_node(ex, name)):
        if isinstance(n, ast.List):
            return True
    return bool(calls_in(ex, name) & {"append", "new_list", "list", "extract"})


def pops_with_argument(ex, name):
    import ast

    for n in _walk_no_defs(_function_node(ex, name)):
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "pop" and n.args:
            return True
    return False


def loops_over(ex, name, param=0):
    """Number of OUTERMOST loops of the function that mention its `param`-th parameter."""
    import ast

    node = _function_node(ex, name)
    var = node.args.args[param].arg

    def mentions(loop):
        return any(isinstance(x, ast.Name) and x.id == var for x in ast.walk(loop))

    def count(parent):
        total = 0
        for child in ast.iter_child_nodes(parent):
            if isinstance(child, (ast.FunctionDef, ast.Lambda)):
                continue
            if isinstance(child, (ast.For, ast.While)) and mentions(child):
                total += 1
            else:
                total += count(child)
        return total

    return count(node)
