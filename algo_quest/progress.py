"""Tiny progress tracker stored in .algo_progress.json (git-ignored)."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PATH = ROOT / ".algo_progress.json"


def _load():
    try:
        return json.loads(PATH.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"passed": {}, "hints": {}, "debriefs": []}


def _save(data):
    try:
        PATH.write_text(json.dumps(data, indent=1), encoding="utf-8")
    except OSError:
        pass


def exercise_file(ex):
    found = sorted((ROOT / "exercises").glob("ex%02d_*/ex%02d_*.py" % (int(ex), int(ex))))
    return found[0] if found else None


def exercise_dir(ex):
    path = exercise_file(ex)
    return path.parent if path else None


def file_hash(ex):
    path = exercise_file(ex)
    if path is None:
        return None
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def is_passed(ex):
    """Passed AND the file has not changed since (otherwise: re-test it)."""
    data = _load()
    return data["passed"].get(str(int(ex))) == file_hash(ex) and file_hash(ex) is not None


def was_ever_passed(ex):
    return str(int(ex)) in _load()["passed"]


def mark_passed(ex, loan=False):
    """Remember that exercise `ex` passes. loan=True: it only passed thanks to a borrowed reference."""
    data = _load()
    data["passed"][str(int(ex))] = file_hash(ex)
    data.setdefault("loans", {})
    if loan:
        data["loans"][str(int(ex))] = True
    else:
        data["loans"].pop(str(int(ex)), None)
    _save(data)


def passed_with_loan(ex):
    return is_passed(ex) and bool(_load().get("loans", {}).get(str(int(ex))))


def passed_clean(ex):
    """Passed using only your own code (no library loan): this is what counts for your rank."""
    return is_passed(ex) and not passed_with_loan(ex)


def mark_failed(ex):
    data = _load()
    data["passed"].pop(str(int(ex)), None)
    data.setdefault("loans", {}).pop(str(int(ex)), None)
    _save(data)


def hints_used(ex):
    return _load()["hints"].get(str(int(ex)), 0)


def use_hint(ex, level):
    data = _load()
    data["hints"][str(int(ex))] = max(level, data["hints"].get(str(int(ex)), 0))
    _save(data)


def reset_hints(ex):
    data = _load()
    data["hints"].pop(str(int(ex)), None)
    _save(data)


def passed_count():
    return sum(1 for k in _load()["passed"] if passed_clean(int(k)))
