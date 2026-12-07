"""Loads a student's exercise module, or the sealed reference version."""
import importlib.util
import os
import sys
import types
from pathlib import Path

from . import progress, vault

ROOT = Path(__file__).resolve().parent.parent
_ref_cache = {}


def solutions_mode():
    """True when we are checking the reference solutions (teacher only)."""
    return os.environ.get("ALGO_SOLUTIONS") == "1"


def load_student(ex):
    path = progress.exercise_file(ex)
    if path is None:
        raise FileNotFoundError("exercise file for ex%02d not found" % int(ex))
    name = "exercises.%s" % path.stem
    if name in sys.modules:
        return sys.modules[name]
    # compile from the source text: never trust a stale .pyc (same size, same second)
    mod = types.ModuleType(name)
    mod.__file__ = str(path)
    sys.modules[name] = mod
    try:
        source = path.read_text(encoding="utf-8")
        exec(compile(source, str(path), "exec"), mod.__dict__)
    except BaseException:
        sys.modules.pop(name, None)
        raise
    return mod


def load_reference(ex):
    ex = int(ex)
    if ex in _ref_cache:
        return _ref_cache[ex]
    source = vault.entry(ex)["solution"]
    # reference code must only ever call other *reference* code
    source = source.replace(
        "from algo_quest import previous",
        "from algo_quest import previous_ref as previous",
    )
    mod = types.ModuleType("algo_quest_reference.ex%02d" % ex)
    mod.__file__ = "<reference solution of exercise %02d>" % ex
    _ref_cache[ex] = mod
    exec(compile(source, mod.__file__, "exec"), mod.__dict__)
    return mod


def load_for_tests(ex):
    return load_reference(ex) if solutions_mode() else load_student(ex)
