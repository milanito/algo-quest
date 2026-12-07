ID = 0
SLUG = "hello"
TITLE = "Hello, Archivist"
CHAPTER = 1

STORY = r'''
The Great Library of Algoria was hit by a storm last night: books on the floor,
shelves upside down, catalogues scrambled. Ada, the Head Librarian, hands you a
lantern. "You're my new apprentice. Before anything else, let's check that
your tools work."
'''

MISSION = r'''
This first exercise teaches the ROUTINE you will repeat for every quest:

   1. Read the mission (you're doing it right now).
   2. Write your code in this file, where it says  ✏️ YOUR CODE.
   3. Run   python algo.py test 0   and read what it tells you.
   4. Stuck?   python algo.py hint 0      Passed?   python algo.py debrief 0

Now write two functions (plus a bonus one for your Solo Corner):

   shelf_size(shelf)   returns the number of books on the shelf
                       (a shelf is a Python list, e.g. [12, 7, 7, 30]).
   welcome(name)       returns the text  "Welcome to the Library, <name>!"
                       (name is a string, e.g. "Ada").
'''

EXAMPLES = r'''
>>> shelf_size([12, 7, 7, 30])
4
>>> shelf_size([])
0
>>> welcome("Ada")
'Welcome to the Library, Ada!'
'''

LINK = r'''
This is the first brick, so there is nothing to reuse yet. But keep an eye open:
from exercise 02 on, you will see lines like   count = previous(1, "count")
They mean "use MY function `count` from exercise 01". If yours already passes
its tests, YOUR code is used. If not, the Library lends you a reference copy
so that you are never blocked. Your work builds up, exercise after exercise.
'''

TEAM = r'''
Each of you says out loud, in one sentence: "a function is ...". Compare. Then
decide who is the DRIVER (types) for this exercise: the driver changes at each
exercise (see GROUP_GUIDE.md for the 4 roles).
'''

SOLO = r'''
Bonus function below: welcome_all(names) -> a NEW list with one welcome message
per name (use your own welcome!). It is your first list-building loop.
'''

ALLOW = []

STARTER = r'''
def shelf_size(shelf):
    """Return the number of books on the shelf."""
    # ✏️ YOUR CODE: replace the next line
    raise NotImplementedError("TODO")


def welcome(name):
    """Return 'Welcome to the Library, <name>!'"""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def welcome_all(names):
    """BONUS: return a new list containing welcome(n) for every name n."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
def shelf_size(shelf):
    return len(shelf)


def welcome(name):
    return "Welcome to the Library, " + name + "!"


def welcome_all(names):
    result = []
    for i in range(len(names)):
        result.append(welcome(names[i]))
    return result
'''

TESTS = r'''
shelf_size = fn(EX, "shelf_size")
welcome = fn(EX, "welcome")
welcome_all = fn(EX, "welcome_all")


def test_shelf_size():
    eq(shelf_size([12, 7, 7, 30]), 4)
    eq(shelf_size([]), 0)
    eq(shelf_size(["a"]), 1)


def test_welcome():
    eq(welcome("Ada"), "Welcome to the Library, Ada!")
    eq(welcome("Grace"), "Welcome to the Library, Grace!")


def test_bonus_welcome_all():
    names = ["Ada", "Linus", "Grace"]
    eq(welcome_all(names), [welcome("Ada"), welcome("Linus"), welcome("Grace")])
    eq(welcome_all([]), [])
'''

HINTS = [
    r'''
    A Python list knows its own size. There is a built-in function for that:
    it is written with three letters and takes the list as argument.
    ''',
    r'''
    shelf_size is one line:   return len(shelf)
    For welcome you can glue strings with +  : "abc" + name + "def"
    (careful: the toolbox forbids + on LISTS, but strings are fine!)
    ''',
    r'''
    def shelf_size(shelf):
        return len(shelf)

    def welcome(name):
        return "Welcome to the Library, " + name + "!"

    For welcome_all: start with  result = []  then loop with
    for i in range(len(names)):  and result.append(...)  ; finally return result.
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • The routine: read → code → test → (hint) → debrief. You'll do it ~40 times.
  • len() gives the size of a list. range(n) gives 0, 1, ..., n-1.
  • The accumulator pattern behind welcome_all: start with an empty list, loop,
    append, return. You will use it in almost every exercise.

TRICK TO KEEP
  • Read the first ❌ message only. It usually names the exact input that broke
    your code. Reproduce that input by hand on paper before changing anything.

NEXT: exercise 01, where you count things on a shelf, and where your first
real algorithmic habit starts: the accumulator.
'''

TEACHER = dict(
    source="(warm-up, no exam equivalent)",
    level=1, minutes=5,
    trains="tool chain + workflow",
    notes=r'''
Pure onboarding. Make sure every group runs `python algo.py doctor` and `python algo.py test 0`
successfully in the first 5 minutes. Show them the hint/debrief commands live.
''',
)
