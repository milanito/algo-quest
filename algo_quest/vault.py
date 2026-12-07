"""Reads the sealed vault (hints, debriefs, reference solutions, starters).

The vault is compressed + base64 encoded so that nobody reads a solution by
accident while browsing the repository.  Everything in it is revealed through
`python algo.py ...` commands, at the right moment.
"""
import base64
import json
import zlib
from pathlib import Path

_PATH = Path(__file__).with_name("vault.dat")
_cache = None


def _load():
    global _cache
    if _cache is None:
        raw = base64.b64decode(_PATH.read_bytes())
        _cache = json.loads(zlib.decompress(raw).decode("utf-8"))
    return _cache


def seal(data):
    """Used by the teacher's build script only."""
    raw = json.dumps(data, ensure_ascii=False).encode("utf-8")
    return base64.b64encode(zlib.compress(raw, 9))


def chapters():
    return _load()["chapters"]


def ids():
    return sorted(int(k) for k in _load()["ex"])


def entry(ex):
    return _load()["ex"]["%02d" % int(ex)]
