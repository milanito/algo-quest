# 🏛️ ALGO QUEST — The Great Library of Algoria

37 algorithmic exercises (00 → 36) for first-year students, in Python.
You are the new apprentice of **Ada**, Head Librarian of the Great Library. Each
exercise is a small mission; each one builds on the previous ones. They start
gently and end with problems that almost nobody solves.

> The goal is **algorithmics**, not Python tricks. You only use the tools of the course
> (see the toolbox below), exactly like in the exams.

---

## 🚀 Quick start

```bash
git clone <URL-OF-THIS-REPO>
cd algo-quest
python3 -m venv .venv                 # a private Python environment (once)
source .venv/bin/activate             # Windows: .venv\Scripts\activate   (every new terminal)
pip install -r requirements.txt       # only pytest
python algo.py doctor                 # checks that everything works
python algo.py status                 # your map and your rank
python algo.py test 0                 # try exercise 0 (it will say TODO)
```

> **"error: externally-managed-environment"** (Arch, recent Debian/Ubuntu/Fedora, macOS with
> Homebrew...): your system refuses `pip install` outside a virtual environment. That is normal:
> use the `venv` lines above (never `--break-system-packages`). On Debian/Ubuntu you may first need
> `sudo apt install python3-venv`. Alternative without venv: install pytest with your system package
> manager (Arch: `sudo pacman -S python-pytest`, Debian/Ubuntu: `sudo apt install python3-pytest`).
> Later, in a new terminal, just run `source .venv/bin/activate` again before `python algo.py ...`.

Each exercise has its own folder, for example `exercises/ex05_is_sorted/`:

```
exercises/ex05_is_sorted/
├── README.md          ← the statement: story, mission, examples, rules, team talk, solo corner
└── ex05_is_sorted.py  ← YOUR code goes here (look for ✏️ YOUR CODE)
```

Open the `README.md` of the exercise (on GitHub, in your editor, or with `python algo.py show 5`),
write your code in the `.py` file next to it, run the tests, repeat until everything is green ✅.
Only edit the `.py` file of the exercise you are working on.

Python 3.8+ is enough. Windows, macOS and Linux all work (if `python` does not work,
try `python3` or `py`).

---

## 🧭 The commands

| Command | What it does |
|---|---|
| `python algo.py status` | the map of chapters, what you passed, your rank |
| `python algo.py test N` | run the tests of exercise N (`test 3-7` for a range, `test all`) |
| `python algo.py show N` | print the README (statement) of exercise N in the terminal |
| `python algo.py hint N` | **one** tip at a time (3 per exercise: nudge → method → almost the code) |
| `python algo.py debrief N` | after passing: what you practised, tricks, complexity |
| `python algo.py solution N` | after passing: a reference solution to compare with yours |
| `python algo.py reset N` | restart exercise N from the original file (asks first) |
| `python algo.py doctor` | check the installation |

You can also use plain pytest: `python -m pytest tests/test_ex05.py`.
Extra pytest flags work after the number, for example `python algo.py test 5 -k sorted` or `python algo.py test 5 --durations=3`;
`python algo.py test 5 --all` shows every toolbox warning instead of the first 15.
A test stuck in an infinite loop is stopped after about 4 seconds, and the remaining tests
of that exercise are not run until you fix the loop.

---

## 🧰 The toolbox (same spirit as the exams)

Allowed: `len`, `range`, `append`, `pop()` (no argument), tuples, `raise Exception("...")`,
`print`, `ord`, `chr`, `abs`, and of course loops, tests, functions, recursion.

Not allowed (the exams forbid them too): `sorted`, `min`, `max`, `sum`, slicing `L[a:b]`,
list operators (`+`, `*`, `==` between lists), `x in L`, comprehensions, dictionaries,
sets, imports, `del`, methods such as `.index()`, `.count()`, `.split()`, the one-line
`a if c else b`, chained comparisons (`a < b < c`: write `a < b and b < c`).

The tests do not police this; a friendly **toolbox check** runs after you pass and tells
you what an exam would not accept. Fix it: it is good training.

---

## 🔗 Exercises are linked

Many exercises start with lines like

```python
from algo_quest import previous
count = previous(1, "count")
```

This gives you **your own** `count` from exercise 1 — if you passed it. If you did not,
you borrow the reference version (the CLI says "📚 Library loan") so you are never
blocked. Come back to the earlier exercise later: nothing is lost.

---

## 👥 Working as a team of 4, then alone

Each exercise has two special boxes:

* **🗣️ Team Talk** — questions to discuss together *before* anyone types.
* **🎒 Solo Corner** — a bonus function (`test_bonus_*` tests, optional) for you alone.

See [GROUP_GUIDE.md](GROUP_GUIDE.md) for the 4 roles that rotate and a protocol for the
team session and for studying alone afterwards.

---

## 🎮 Difficulty

The quest rises slowly; you may not notice how high you are until you look back.
Exercises 00–07 are the warm-up (lists), 08–11 patterns, 12–14 counting, 15–17 numbers,
18–19 sorting by hand, 20–23 the fast corridor (binary search, merge, quicksort),
24–29 matrices, 30–36 the Forbidden Wing. In 2 hours expect to reach
about exercise 10–14 in a team; in 3 hours maybe 18–20. The rest is for home.

**Don't read the solutions first.** Use `hint` (it gives one tip at a time), then
`debrief` after you pass: the debrief is where the "aha" moment becomes a tool for the exam.

---

## 🗺️ Chapter map

<!-- EXERCISES:START -->

**Chapter 1 — The Reading Room** · _scan, count, swap: your first steps_

| # | Exercise | Folder |
|---|----------|--------|
| 00 | Hello, Archivist | [`exercises/ex00_hello/`](exercises/ex00_hello/README.md) |
| 01 | How many copies? | [`exercises/ex01_count/`](exercises/ex01_count/README.md) |
| 02 | Is it on the shelf? | [`exercises/ex02_is_present/`](exercises/ex02_is_present/README.md) |
| 03 | Where exactly? | [`exercises/ex03_positions/`](exercises/ex03_positions/README.md) |
| 04 | Oldest and newest | [`exercises/ex04_min_max/`](exercises/ex04_min_max/README.md) |
| 05 | Is the shelf in order? | [`exercises/ex05_is_sorted/`](exercises/ex05_is_sorted/README.md) |
| 06 | Swap and replace | [`exercises/ex06_swap/`](exercises/ex06_swap/README.md) |
| 07 | The mirror shelf | [`exercises/ex07_reverse/`](exercises/ex07_reverse/README.md) |

**Chapter 2 — The Pattern Hall** · _shapes hidden in a sequence_

| # | Exercise | Folder |
|---|----------|--------|
| 08 | Up, down, or flat? | [`exercises/ex08_monotonous/`](exercises/ex08_monotonous/README.md) |
| 09 | Rules of the sequence | [`exercises/ex09_progressions/`](exercises/ex09_progressions/README.md) |
| 10 | The hill | [`exercises/ex10_hill/`](exercises/ex10_hill/README.md) |
| 11 | The reading marathon | [`exercises/ex11_consecutive_sum/`](exercises/ex11_consecutive_sum/README.md) |

**Chapter 3 — The Counting Desk** · _histograms and the art of counting_

| # | Exercise | Folder |
|---|----------|--------|
| 12 | Pigeonholes | [`exercises/ex12_histogram/`](exercises/ex12_histogram/README.md) |
| 13 | The letter census | [`exercises/ex13_characters/`](exercises/ex13_characters/README.md) |
| 14 | Sorting without comparing | [`exercises/ex14_counting_sort/`](exercises/ex14_counting_sort/README.md) |

**Chapter 4 — The Numbers Wing** · _digits, sequences and cycles_

| # | Exercise | Folder |
|---|----------|--------|
| 15 | Taking numbers apart | [`exercises/ex15_digits/`](exercises/ex15_digits/README.md) |
| 16 | Hailstones | [`exercises/ex16_hailstone/`](exercises/ex16_hailstone/README.md) |
| 17 | Caught in a loop | [`exercises/ex17_happy_numbers/`](exercises/ex17_happy_numbers/README.md) |

**Chapter 5 — The Sorting Guild** · _put order on the shelves, one card at a time_

| # | Exercise | Folder |
|---|----------|--------|
| 18 | Sorting a hand of cards | [`exercises/ex18_insertion_sort/`](exercises/ex18_insertion_sort/README.md) |
| 19 | The lazy mover | [`exercises/ex19_selection_sort/`](exercises/ex19_selection_sort/README.md) |

**Chapter 6 — The Fast Corridor** · _dichotomy, merging and divide and conquer_

| # | Exercise | Folder |
|---|----------|--------|
| 20 | Guess the shelf | [`exercises/ex20_binary_search/`](exercises/ex20_binary_search/README.md) |
| 21 | Zipping two shelves | [`exercises/ex21_merge/`](exercises/ex21_merge/README.md) |
| 22 | Divide and conquer | [`exercises/ex22_merge_sort/`](exercises/ex22_merge_sort/README.md) |
| 23 | Left of the line, right of the line | [`exercises/ex23_partition/`](exercises/ex23_partition/README.md) |

**Chapter 7 — The Map Room** · _matrices_

| # | Exercise | Folder |
|---|----------|--------|
| 24 | Grids of books | [`exercises/ex24_matrices/`](exercises/ex24_matrices/README.md) |
| 25 | The magic floor | [`exercises/ex25_magic_square/`](exercises/ex25_magic_square/README.md) |
| 26 | Round and round | [`exercises/ex26_spiral/`](exercises/ex26_spiral/README.md) |
| 27 | Dangerous neighbours | [`exercises/ex27_minesweeper/`](exercises/ex27_minesweeper/README.md) |
| 28 | The staircase search | [`exercises/ex28_staircase/`](exercises/ex28_staircase/README.md) |
| 29 | The living library | [`exercises/ex29_life/`](exercises/ex29_life/README.md) |

**Chapter 8 — The Forbidden Wing** · _where the big ideas hide_

| # | Exercise | Folder |
|---|----------|--------|
| 30 | Islands in the archive | [`exercises/ex30_islands/`](exercises/ex30_islands/README.md) |
| 31 | The mysterious container | [`exercises/ex31_stack_or_queue/`](exercises/ex31_stack_or_queue/README.md) |
| 32 | The shopping trip | [`exercises/ex32_shopping/`](exercises/ex32_shopping/README.md) |
| 33 | The magic constant 6174 | [`exercises/ex33_kaprekar/`](exercises/ex33_kaprekar/README.md) |
| 34 | Gold in the data | [`exercises/ex34_best_run/`](exercises/ex34_best_run/README.md) |
| 35 | The rain and the skyline | [`exercises/ex35_skyline/`](exercises/ex35_skyline/README.md) |
| 36 | The Grand Median | [`exercises/ex36_grand_median/`](exercises/ex36_grand_median/README.md) |
<!-- EXERCISES:END -->

---

## ❓ FAQ

**My test says `TODO`** — you did not replace `raise NotImplementedError("TODO")` yet.

**My test crashed with a long message** — read the *first* red line: it shows the call
that failed and what was expected. The file and line of YOUR code are shown too.

**Timeout** — your algorithm is too slow on a big list: the exercise is asking for a
better idea (read the statement: it says which cost is expected).

**I broke an exercise file** — `python algo.py reset N`.

**Can I use `sorted` / `max` / a dictionary?** — Not in this quest: they hide the
algorithm you are supposed to learn, and the exams do not allow them.

**Where are the solutions?** — sealed in the library vault: `python algo.py solution N`
unlocks one *after* you passed the exercise (the teacher branch has all of them in clear).
