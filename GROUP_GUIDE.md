# 👥 Group guide — 4 people, 1 quest

You work in teams of 4 during the session, then alone at home. The quest is designed so
that **ideas** are shared and **code** is personal.

## The four roles (they rotate every exercise)

| Role | Mission |
|---|---|
| 🧭 **Navigator** | reads the story, the mission and the examples aloud; makes sure everyone understands before anyone types |
| ⌨️ **Scribe** | types the code on the shared screen, only what the team decides |
| 🔍 **Tester** | invents 2–3 extra examples (empty list, one element, ties...) and runs `python algo.py test N` |
| 🕰️ **Keeper** | watches the clock (8–10 min of discussion max before the first line), asks for the next hint, and writes the one-sentence "what did we learn?" |

Rotation: Navigator → Scribe → Tester → Keeper → Navigator ...

## Team protocol for one exercise (10–20 min)

1. **Read** (2 min): the Navigator reads Story + Mission + Examples. Everyone repeats the
   problem in their own words.
2. **Team Talk** (3–5 min): discuss the questions of the 🗣️ box **without a keyboard**.
   Use paper. Draw the list, the indexes, the variables.
3. **Plan** (2 min): say the algorithm in plain sentences. Each of the 4 should be able
   to explain it.
4. **Code** (5–10 min): the Scribe types. Everybody else watches for bugs.
5. **Test**: the Tester runs the tests, reads the first ❌, the team fixes.
6. **Stuck for 5 minutes?** Ask for one hint (`python algo.py hint N`). The Keeper
   decides. Hints are free, but take them **one at a time**, and write down which one
   unblocked you.
7. **Debrief** (2 min): after the green ✅ run `python algo.py debrief N` together.
   Keeper writes: *"Today we learned: ..."*.

## Solo protocol (at home)

* **Re-do from the blank page**: `python algo.py reset N`, then solve it again without
  the team. If you can, you really learned it.
* Do the **🎒 Solo Corner** bonus (the `test_bonus_*` tests).
* After several exercises: **explain** one to an imaginary friend, aloud, in two minutes.
* Before an exam: pick 3 exercises from different chapters, set a timer to 30 minutes,
  and write the code **on paper** (no tests!). Then type it in and check.
* Keep a page of "tricks I keep forgetting" (negative index, empty list, `<` vs `<=`...).

## Rules of the game

* Everyone must be able to explain every line the team wrote: the Navigator may ask any
  member to explain at any time.
* No copying code between teams; sharing **ideas** is great.
* Do not look at `solution N` before passing: it is locked on purpose. The *debrief* is
  the real reward.
* Disagreements are solved by **examples**, not by volume: find an input where the two
  ideas give different answers, then decide which one is right.
