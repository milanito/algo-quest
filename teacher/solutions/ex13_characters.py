import os, sys  # (these 2 lines let you run this file directly, e.g. with the play button of your editor)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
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
