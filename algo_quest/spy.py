"""Instrumented data used by the tests (and by a few exercises).

* Spy      : a list that counts how many times it is read / written.
* counted  : a list of numbers that counts every comparison made on them.
"""


class Spy(list):
    """A list that counts reads, writes, appends and pops."""

    def __init__(self, iterable=()):
        list.__init__(self, iterable)
        self.reads = 0
        self.writes = 0
        self.appends = 0
        self.pops = 0

    def __getitem__(self, i):
        if isinstance(i, slice):
            self.reads += len(range(*i.indices(len(self))))
        else:
            self.reads += 1
        return list.__getitem__(self, i)

    def __setitem__(self, i, v):
        self.writes += 1
        list.__setitem__(self, i, v)

    def __iter__(self):
        for x in list.__iter__(self):
            self.reads += 1
            yield x

    def __contains__(self, x):
        for y in self:  # goes through __iter__: every examined cell is counted
            if y == x:
                return True
        return False

    def count(self, x):
        n = 0
        for y in self:
            if y == x:
                n += 1
        return n

    def index(self, x, *args):
        self.reads += len(self)
        return list.index(self, x, *args)

    def append(self, x):
        self.appends += 1
        list.append(self, x)

    def pop(self, *args):
        self.pops += 1
        return list.pop(self, *args)

    def reset(self):
        self.reads = self.writes = self.appends = self.pops = 0

    def plain(self):
        return list(list.__iter__(self))


class Counter:
    def __init__(self):
        self.n = 0


class Cmp:
    """A number that counts every comparison it takes part in."""

    __slots__ = ("v", "c")

    def __init__(self, v, c):
        self.v = v
        self.c = c

    @staticmethod
    def _val(o):
        return o.v if isinstance(o, Cmp) else o

    def __lt__(self, o):
        self.c.n += 1
        return self.v < Cmp._val(o)

    def __le__(self, o):
        self.c.n += 1
        return self.v <= Cmp._val(o)

    def __gt__(self, o):
        self.c.n += 1
        return self.v > Cmp._val(o)

    def __ge__(self, o):
        self.c.n += 1
        return self.v >= Cmp._val(o)

    def __eq__(self, o):
        self.c.n += 1
        return self.v == Cmp._val(o)

    def __ne__(self, o):
        self.c.n += 1
        return self.v != Cmp._val(o)

    def __hash__(self):
        return hash(self.v)

    def __repr__(self):
        return repr(self.v)


def counted(values):
    """counted([3, 1, 2]) -> (list_of_numbers, counter).  counter.n = comparisons."""
    counter = Counter()
    return [Cmp(v, counter) for v in values], counter


def plain(values):
    """Strip the Cmp wrappers: plain(counted_list) -> list of ints."""
    return [v.v if isinstance(v, Cmp) else v for v in values]
