"""pytest plugin: friendly messages, timeouts, progress tracking, JSON report."""
import json
import os
import re
import signal
import threading

import pytest

from . import chain, loader, progress

TIMEOUT = float(os.environ.get("ALGO_TIMEOUT", "4"))
RESULTS = {}
TIMED_OUT = set()  # exercises where a test already timed out in this run


def _ex_of(item):
    m = re.search(r"test_ex(\d+)", item.path.name)
    return int(m.group(1)) if m else None


def _message(excinfo):
    exc = excinfo.value
    if isinstance(exc, NotImplementedError):
        return "TODO: not written yet."
    if isinstance(exc, pytest.fail.Exception):
        return exc.msg or "failed"
    if isinstance(exc, AssertionError):
        text = str(exc)
        return text if text else "assertion failed"
    if isinstance(exc, TimeoutError):
        return str(exc)
    return "%s: %s" % (type(exc).__name__, exc)


def pytest_runtest_setup(item):
    ex = _ex_of(item)
    if ex in TIMED_OUT:
        pytest.fail("Not run: an earlier test of this exercise timed out.", pytrace=False)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_call(item):
    armed = hasattr(signal, "setitimer") and threading.current_thread() is threading.main_thread()
    if armed:

        def on_alarm(signum, frame):
            raise TimeoutError(
                "Timeout (> %gs): either an infinite loop (do the variables of your while loops really change at every turn?) "
                "or an algorithm far too slow for this input size (think about the cost: nested loops, repeated passes...)." % TIMEOUT
            )

        previous = signal.signal(signal.SIGALRM, on_alarm)
        signal.setitimer(signal.ITIMER_REAL, TIMEOUT)
    try:
        yield
    finally:
        if armed:
            signal.setitimer(signal.ITIMER_REAL, 0)
            signal.signal(signal.SIGALRM, previous)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    ex = _ex_of(item)
    if ex is None:
        return
    if call.excinfo is not None and isinstance(call.excinfo.value, TimeoutError):
        TIMED_OUT.add(ex)
    if rep.when == "call" or (rep.when == "setup" and rep.failed):
        entry = {
            "name": item.name,
            "bonus": item.name.startswith("test_bonus"),
            "outcome": "passed" if rep.passed else ("skipped" if rep.skipped else "failed"),
            "message": _message(call.excinfo) if call.excinfo else "",
        }
        RESULTS.setdefault(ex, []).append(entry)


def pytest_collectreport(report):
    if report.failed:
        m = re.search(r"test_ex(\d+)", str(report.nodeid))
        if m:
            RESULTS.setdefault(int(m.group(1)), []).append(
                {"name": "collection", "bonus": False, "outcome": "failed", "message": str(report.longrepr)[-400:]}
            )


def pytest_sessionfinish(session, exitstatus):
    config = session.config
    complete = not config.option.keyword and not any("::" in str(a) for a in config.args)
    for ex, tests in RESULTS.items():
        required = [t for t in tests if not t["bonus"]]
        ok = bool(required) and all(t["outcome"] == "passed" for t in required)
        if complete and not loader.solutions_mode() and os.environ.get("ALGO_RESULTS_FILE"):
            if ok:
                progress.mark_passed(ex, loan=len(RESULTS) == 1 and bool(chain.USED_REFERENCE))
            else:
                progress.mark_failed(ex)
    path = os.environ.get("ALGO_RESULTS_FILE")
    if path:
        payload = {
            "results": {str(k): v for k, v in RESULTS.items()},
            "borrowed": sorted([list(x) for x in chain.USED_REFERENCE]),
        }
        try:
            with open(path, "w", encoding="utf-8") as f:
                json.dump(payload, f)
        except OSError:
            pass
