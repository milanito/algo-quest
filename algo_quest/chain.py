"""The chain: every exercise can reuse what you built in the previous ones.

    histogram = previous(12, "histogram")

means "use the function `histogram` from exercise 12".  If YOUR exercise 12
passes its tests, YOUR code is used.  If it does not (yet), the Library lends
you the reference version so that you are never blocked.  The test runner tells
you when a reference version was borrowed.
"""
from . import loader, progress

USED_REFERENCE = set()


def _resolve(ex, name, reference_only):
    if not reference_only and not loader.solutions_mode() and progress.is_passed(ex):
        return getattr(loader.load_student(ex), name)
    if not reference_only:
        USED_REFERENCE.add((int(ex), name))
    return getattr(loader.load_reference(ex), name)


def _make(reference_only):
    def previous(ex, name):
        cache = []  # resolved once per process: resolving hashes files and reads the disk

        def wrapper(*args, **kwargs):
            if not cache:
                cache.append(_resolve(ex, name, reference_only))
            return cache[0](*args, **kwargs)

        wrapper.__name__ = name
        wrapper.__doc__ = "`%s` borrowed from exercise %02d" % (name, int(ex))
        return wrapper

    return previous


previous = _make(False)
previous_ref = _make(True)
