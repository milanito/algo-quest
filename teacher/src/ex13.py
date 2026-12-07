ID = 13
SLUG = "characters"
TITLE = "The letter census"
CHAPTER = 3

STORY = r'''
Ada's next job: a census of LETTERS. A scribe copied a famous manuscript and
you must tell which characters appear, how often, and which one is the star of
the page. No more numbers: now it's text.
'''

MISSION = r'''
Text contains only characters whose code is between 0 and 255. You can use
  ord(c)   the code (an integer) of a one-character string:   ord('A') == 65
  chr(i)   the character of code i:                           chr(65) == 'A'

Write (using histogram from exercise 12 — already imported):

  char_histogram(text)       a list of 256 integers: cell k contains how many
                             times the character of code k appears in text.
  distinct_chars(text)       how many DIFFERENT characters appear in text.
  most_frequent_char(text)   a pair (character, number_of_occurrences) for the
                             most frequent character. On a tie, take the
                             character with the smallest code.
                             Raise Exception("empty text") if text is empty.
'''

EXAMPLES = r'''
>>> h = char_histogram("character")
>>> h[ord('c')], h[ord('a')], h[ord('t')], h[ord('z')]
(2, 2, 1, 0)
>>> distinct_chars("character")
6
>>> most_frequent_char("character")      # a, c and r all appear twice: 'a' < 'c' < 'r'
('a', 2)
>>> most_frequent_char("hello")
('l', 2)
'''

LINK = r'''
Your histogram from exercise 12 (histogram(L, size) returns a list of `size` counters) does the heavy lifting (size 256 this time). To
use it you must first turn the characters into integers: a small translation step
with ord. And min_max_positions from exercise 04 would find the champion...
(min_max_positions returns the FIRST maximum, which is exactly the smallest code on a tie).
'''

TEAM = r'''
Discuss: the star character is the one with the highest counter. In which order
do you scan the 256 counters if you want the SMALLEST code on a tie? Does it
change if you use > or >= when comparing?
'''

SOLO = r'''
BONUS  is_anagram(a, b): True if the two texts contain exactly the same
characters the same number of times ("listen" / "silent"). Two histograms...
or one histogram and a smart trick: think about it.
'''

ALLOW = ["ord", "chr"]

STARTER = r'''
from algo_quest import previous

# 🔗 your `histogram` from exercise 12
histogram = previous(12, "histogram")
min_max_positions = previous(4, "min_max_positions")


def char_histogram(text):
    """256 counters: how many times each character code appears in text."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def distinct_chars(text):
    """Number of different characters in text."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def most_frequent_char(text):
    """(character, count) of the most frequent character; smallest code on a tie."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")


def is_anagram(a, b):
    """BONUS: same characters, same numbers of occurrences."""
    # ✏️ YOUR CODE
    raise NotImplementedError("TODO")
'''

SOLUTION = r'''
from algo_quest import previous

histogram = previous(12, "histogram")
min_max_positions = previous(4, "min_max_positions")


def char_histogram(text):
    codes = []
    for i in range(len(text)):
        codes.append(ord(text[i]))
    return histogram(codes, 256)


def distinct_chars(text):
    H = char_histogram(text)
    cpt = 0
    for k in range(256):
        if H[k] > 0:
            cpt = cpt + 1
    return cpt


def most_frequent_char(text):
    if len(text) == 0:
        raise Exception("empty text")
    H = char_histogram(text)
    best = 0
    for k in range(1, 256):
        if H[k] > H[best]:
            best = k
    return (chr(best), H[best])


def is_anagram(a, b):
    if len(a) != len(b):
        return False
    Ha = char_histogram(a)
    Hb = char_histogram(b)
    for k in range(256):
        if Ha[k] != Hb[k]:
            return False
    return True
'''

TESTS = r'''
char_histogram = fn(EX, "char_histogram")
distinct_chars = fn(EX, "distinct_chars")
most_frequent_char = fn(EX, "most_frequent_char")
is_anagram = fn(EX, "is_anagram")


def test_histogram_has_256_cells():
    eq(len(char_histogram("abc")), 256)
    eq(len(char_histogram("")), 256)


def test_histogram_counts():
    h = char_histogram("character")
    eq(h[ord("c")], 2)
    eq(h[ord("a")], 2)
    eq(h[ord("r")], 2)
    eq(h[ord("t")], 1)
    eq(h[ord("z")], 0)
    eq(sum(h), 9)


def test_extended_ascii_codes():
    h = char_histogram("a" + chr(255) + chr(0) + chr(255))
    eq(h[255], 2)
    eq(h[0], 1)
    eq(h[ord("a")], 1)


def test_distinct():
    eq(distinct_chars("character"), 6)
    eq(distinct_chars(""), 0)
    eq(distinct_chars("aaaa"), 1)
    eq(distinct_chars("Aa"), 2)


def test_most_frequent():
    eq(most_frequent_char("hello"), ("l", 2))
    eq(most_frequent_char("zzzy"), ("z", 3))


def test_tie_goes_to_smallest_code():
    eq(most_frequent_char("character"), ("a", 2))
    eq(most_frequent_char("ba"), ("a", 1))
    eq(most_frequent_char("Za"), ("Z", 1))


def test_single_character():
    eq(most_frequent_char("x"), ("x", 1))


def test_most_frequent_of_empty_text_raises():
    e = raises(most_frequent_char, "")
    check(str(e) == "empty text", 'the message must be exactly "empty text", you wrote %r' % str(e))


def test_long_text():
    text = ("abc" * 3000) + "b" * 5
    eq(most_frequent_char(text), ("b", 3005))


def test_bonus_anagrams():
    eq(is_anagram("listen", "silent"), True)
    eq(is_anagram("abc", "abd"), False)
    eq(is_anagram("aab", "abb"), False)
    eq(is_anagram("", ""), True)
    eq(is_anagram("ab", "abc"), False)
def test_control_characters_are_counted_too():
    h = char_histogram(chr(1) + chr(1) + "a")
    eq(h[1], 2)
    eq(most_frequent_char(chr(1) + chr(1) + "a"), (chr(1), 2))
    eq(most_frequent_char(chr(0) + chr(1) + chr(1)), (chr(1), 2))

'''

HINTS = [
    r'''
    histogram expects a list of integers, you have a string. Build the list of
    CODES first: walk through the text and append ord(text[i]) to a new list.
    Then ask for a histogram of size 256.
    ''',
    r'''
    distinct_chars: count the NON-ZERO counters of the histogram.
    most_frequent_char: scan the 256 counters from code 0 upwards and remember the
    position of the best one; replace it ONLY if the new counter is STRICTLY
    bigger — then the first (smallest) code wins ties. Don't forget chr() to turn
    the winning code back into a character.
    ''',
    r'''
    def char_histogram(text):
        codes = []
        for i in range(len(text)):
            codes.append(ord(text[i]))
        return histogram(codes, 256)

    def most_frequent_char(text):
        if len(text) == 0:
            raise Exception("empty text")
        H = char_histogram(text)
        best = 0
        for k in range(1, 256):
            if H[k] > H[best]:
                best = k
        return (chr(best), H[best])
    ''',
]

DEBRIEF = r'''
WHAT YOU PRACTISED
  • Chaining: text → list of codes → histogram → answers. Each function is tiny
    because the previous one does its share. This is how real programs are built.
  • ord / chr: the bridge between characters and integers. A character IS an
    integer for the machine (ASCII / extended ASCII, 0..255).
  • Scanning a table to get a "champion" with a controlled tie rule.
    (TD1 2.2: histogram of characters, number of distinct characters, most
    frequent character.)

TRICKS TO KEEP
  • The anagram test shows that two texts are "the same bag of letters" exactly
    when their histograms are equal. Whenever order doesn't matter and only
    multiplicities do, think "histogram".
  • A fixed-size table (256) makes the cost independent of how many different
    characters occur: the scan is always 256 steps, not "number of letters".

COMPLEXITY
  • char_histogram: O(n + 256). distinct and most frequent: O(256) more.
'''

TEACHER = dict(
    source="TD1 2.2 (histogram of characters, distinct characters, most frequent)",
    level=3, minutes=12,
    trains="chaining functions, ord/chr, champion with tie rule",
    notes=r'''
The tie rule (smallest code) is documented here so the tests are deterministic.
''',
)
