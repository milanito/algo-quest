# Teacher guide

Level: 1 (warm-up) → 10 (research-grade for first-years). Minutes = expected time for a *group of 4*.

| # | Exercise | Level | ~min | Inspired by | What it really trains |
|---|----------|:-----:|:----:|-------------|-----------------------|
| 00 | Hello, Archivist | 1 | 5 | (warm-up, no exam equivalent) | tool chain + workflow |
| 01 | How many copies? | 1 | 8 | TD1 1.1 (count); exams: count-style loops everywhere | accumulator, 0-based indexes, empty list |
| 02 | Is it on the shelf? | 2 | 10 | TD1 1.1 (is-present); exam 2017/2020 `test(x, L)` (search from the end) | while + short-circuit, early exit, cost thinking |
| 03 | Where exactly? | 2 | 10 | exam 2017/2020 `test(x, L)` (search from the end); TD1 1.1 | sentinel -1, backward loop, early exit |
| 04 | Oldest and newest | 2 | 10 | exam 2018 `posMiniMaxi` (positions of min and max, exception on empty) | champion pattern, position vs value, exceptions |
| 05 | Is the shelf in order? | 2 | 10 | exam 2016 ex3, 2018 ex3, 2019-06 ex3, TD1 3.3 | universal check, early exit, n-1 pairs |
| 06 | Swap and replace | 2 | 10 | exam 2016 `change` (in place replace), 2018-06 `mystère` (in place); swap = TD tool | in place, temp variable, aliasing of lists |
| 07 | The mirror shelf | 3 | 12 | exam 2018-06 ex3 `mystère` (reverse in place) — also Info-sup 2018 TD | two-ends loop, in place, reuse swap |
| 08 | Up, down, or flat? | 3 | 12 | exam 2024-01 ex2 `monotonous` | boolean flags, early exit, composing vs optimising |
| 09 | Rules of the sequence | 3 | 12 | exam 2019-01 ex4 `arithmetic`; exam 2023-01 ex3 `check_lucas` | local rule everywhere, reference value, negative-index trap |
| 10 | The hill | 4 | 15 | exam 2022-01 ex1 `hill` (colline) | phases, strict vs non strict, stop position as answer |
| 11 | The reading marathon | 5 | 20 | exam 2021-01 ex4 `consecutive_sum` | two pointers / sliding window, using data properties, n² vs n |
| 12 | Pigeonholes | 3 | 12 | exam 2017/2020 `hist`; TD1 2.1 `new_list`, 2.2 histogram | value as index, table of counters, fresh lists |
| 13 | The letter census | 3 | 12 | TD1 2.2 (histogram of characters, distinct characters, most frequent) | chaining functions, ord/chr, champion with tie rule |
| 14 | Sorting without comparing | 4 | 15 | exam 2017/2020 ex5 `hist` + `sort`; 2019-01 ex6 `what` and 2023-01 ex6 `mystery` (counting sort read as exercise) | counting sort, nested loops, complexity O(n+k) |
| 15 | Taking numbers apart | 3 | 12 | exam 2017 `digits`-style questions, TD1 numeric exercises | digit extraction, Horner, zero special case, changing representation |
| 16 | Hailstones | 3 | 12 | classic; used in TD lists & loops | while loops of unknown length, memory vs counter, champion pattern |
| 17 | Caught in a loop | 4 | 15 | classic (happy numbers); thematic link with cycle questions | cycle detection, seen-table, termination argument |
| 18 | Sorting a hand of cards | 4 | 18 | classic; Info-sup sorting questions | invariant, in-place, best/worst case |
| 19 | The lazy mover | 4 | 15 | classic; Info-sup sorting questions | invariant, comparison of sorts, searching a minimum in a range |
| 20 | Guess the shelf | 5 | 20 | classic; Info-sup dichotomy questions (several exams) | dichotomy, half-open invariant, monotone predicate |
| 21 | Zipping two shelves | 4 | 18 | classic; Info-sup merge exercises | two pointers on two lists, three-loop skeleton, stability |
| 22 | Divide and conquer | 5 | 20 | classic; Info-sup sorting exercises (merge / mergesort) | divide and conquer, recursion, cost analysis from a call tree |
| 23 | Left of the line, right of the line | 6 | 25 | classic Dutch flag; Info-sup sort questions | multi-zone invariants, three-way partition, quicksort, quickselect |
| 24 | Grids of books | 3 | 15 | TD2 matrices (creation, transposition, symmetry) | matrix creation, aliasing bug, nested loops, double indexing |
| 25 | The magic floor | 4 | 18 | TD2 matrices (rows / columns / diagonals, magic squares) | matrix traversal patterns, decomposition, histogram reuse |
| 26 | Round and round | 5 | 22 | classic matrix traversals; TD2 diagonal/ring walks | shrinking boundaries, directions, degenerate cases |
| 27 | Dangerous neighbours | 4 | 15 | TD2 matrices / exam grid-neighbour questions | border handling, neighbour enumeration, negative-index trap |
| 28 | The staircase search | 6 | 22 | classic; Info-sup sorted-matrix exercise | elimination argument, corner choice, comparing two algorithms |
| 29 | The living library | 5 | 20 | classic Game of Life; builds on TD2 grid neighbourhood | double buffering, composition, test by known patterns |
| 30 | Islands in the archive | 6 | 25 | classic flood fill / connected components; extends TD2 neighbourhoods | explicit stack, visited table, connected components, BFS vs DFS |
| 31 | The mysterious container | 5 | 18 | exam (Info-sup, 'stack or queue' log question) — adapted | stack and queue as lists, head index, tuple unpacking, classification |
| 32 | The shopping trip | 5 | 18 | exam 'shopping' question (Info-sup) — in-order purchase with early stop | precise reading, greedy + exchange argument, reuse of sorting |
| 33 | The magic constant 6174 | 6 | 25 | exam 2019/2021 `kaprekar` question — rebuilt from earlier exercises | chaining of own functions, padding, fixed point, exhaustive check |
| 34 | Gold in the data | 7 | 25 | classic (maximum subarray, majority vote); extends consecutive_sum | DP on a sequence, invariants, cancellation argument, verification pass |
| 35 | The rain and the skyline | 8 | 35 | classic (trapping rain water, largest rectangle in a histogram) | prefix/suffix maxima, monotonic stack, amortised analysis, sentinel |
| 36 | The Grand Median | 9 | 45 | classic (median of two sorted arrays) — final boss | dichotomy on an index, border cases, reduction to a cut |

## Notes per exercise

### 00 · Hello, Archivist

Pure onboarding. Make sure every group runs `python algo.py doctor` and `python algo.py test 0`
successfully in the first 5 minutes. Show them the hint/debrief commands live.

### 01 · How many copies?

Check they init cpt outside the loop. The TEAM TALK (propose a tricky input) installs the habit
of thinking about edge cases before coding: reuse it all along.

### 02 · Is it on the shelf?

Spy-based test enforces early exit. Look for students who write `for ... : if ...: return True` — also valid and fine!

### 03 · Where exactly?

The exam function `test(x,L)` scans from the end and returns i >= 0. This exercise is its generalisation.

### 04 · Oldest and newest

Frequent error: initialising min with 0 or a large constant. The tie test catches '<=' variants.

### 05 · Is the shelf in order?

Appears in 4 exams. Debrief the "what does old_check do" question (is_sorted but slow).

### 06 · Swap and replace

The None-return check teaches the Python convention (list.sort returns None). Students who `return L` get a clear message.

### 07 · The mirror shelf

Common bug: looping over the whole list (undoes the work). The tests catch it.

### 08 · Up, down, or flat?

Equal neighbours are the classic trap. v1 is an excellent warm-up for "reuse your own functions".

### 09 · Rules of the sequence

Trap: L[i-2] with i < 2 reads from the end in Python (no crash, silent bug). The tests include [x, y, z] short examples.

### 10 · The hill

The exam statement is loose about flat tops. The exercise fixes the reading: one repeated top value is allowed because the decomposition increasing + decreasing may share a value ([12]+[12,5,2]).

### 11 · The reading marathon

Timeouts on 40000 elements catch the O(n²) solutions: that is the lesson. Let them first write brute force, then ask them to optimise (they know it will be tested).

### 12 · Pigeonholes

Essential: this is the idea behind counting sort (ex 14) and the majority exercise (ex 34). The toolbox note about [0]*n will be relevant for matrices.

### 13 · The letter census

The tie rule (smallest code) is documented here so the tests are deterministic.

### 14 · Sorting without comparing

Link the "what is it" exam questions: their solution is this algorithm. The negative-numbers bonus trains shifting the range.

### 15 · Taking numbers apart

Students forget 0. The bonus covers base conversion, which appears in many exams.

### 16 · Hailstones

Timeout default (6s) is fine for 837799 (525 terms). A great moment to mention the open conjecture.

### 17 · Caught in a loop

Opens the way to ex 30 (flood-fill style marking). Floyd is an excellent enrichment for fast groups.

### 18 · Sorting a hand of cards

Tests count comparisons through the Cmp wrapper: both while-conditions orderings are fine as long as they use only <, >, <=, >=.

### 19 · The lazy mover

Pair with ex 18 in the debrief of the group: the comparison table (comparisons vs swaps, best/worst case) is the take-away.

### 20 · Guess the shelf

Students typically write the closed-interval version with off-by-one errors; the tests include duplicates and values outside the range to expose them.

### 21 · Zipping two shelves

Needed for merge sort (ex 22). Students often forget one of the draining loops; tests have empty lists on both sides.

### 22 · Divide and conquer

Recursion depth is only log n, so no recursion-limit problem even at 50000 elements.

### 23 · Left of the line, right of the line

Hardest chapter 6 exercise before the midpoint. Recursion depth with middle pivot stays small on sorted input (n=400 tested).

### 24 · Grids of books

Aliasing test (rows independent) is the one that fails for [[0]*c]*r-style solutions; the message mentions it explicitly.

### 25 · The magic floor

Classic exam question family. Tests include a square with right diagonals but wrong columns, to catch partial checks.

### 26 · Round and round

Check the single-row/column tests: that's where duplicates in the output appear.

### 27 · Dangerous neighbours

Test named test_negative_index_trap catches students who only check upper bounds.

### 28 · The staircase search

Reads are instrumented through a list of Spy rows (matrix of Spy lists), tests accept any correct walk of at most rows+cols+4 reads.

### 29 · The living library

Fun moment of the series. Students who modify the grid in place get the "glider" test wrong first.

### 30 · Islands in the archive

Tuples as stack items are fine (tuples are in the toolbox). The 3000-long corridor test would break a recursive implementation.

### 31 · The mysterious container

Queue-by-head-index matters: pop(0) is not allowed in the toolbox and would also be O(n); the 40000-element tests catch slow versions.

### 32 · The shopping trip

Common wrong reading of the exam statement: continuing after a failure. The tests pin down the 'stop immediately' version.

### 33 · The magic constant 6174

Orientation pitfalls on digits_to_int / sorted list. The sequence includes the repeated final value per the exam convention.

### 34 · Gold in the data

Two classic gems in one exercise. The all-negative test catches best = 0 initialisation. The tricky-candidate test catches Boyer-Moore without verification.

### 35 · The rain and the skyline

Very hard for first-years: expect only the strongest groups to reach largest_banner. The bonus (two pointers) is a separate beautiful argument.

### 36 · The Grand Median

Almost impossible in a first-year setting by design: the point is the journey. The tests accept any correct logarithmic method (reads budget ~4 log n + 20).

