"""
Problem number: 242
Name:           Valid Anagram
Link:           https://leetcode.com/problems/valid-anagram/
Pattern:        hash map (character counts)

Constraints:
- Input size: 1 <= len(s), len(t) <= 50,000
- Value ranges: s and t consist of lowercase English letters

Approach:
- Idea: two strings are anagrams exactly when every letter appears the same
  number of times in both, so compare the two letter counts.
- Time complexity: O(n) for the Counter solution, O(n log n) for the sorted one
- Space complexity: O(1) for the Counter solution (at most 26 keys), O(n) for
  the sorted one

Notes on failed attempts:
- First attempt used list(s).sort(), which sorts in place and returns None, so
  both sides were None and the function always returned True. Fixed with
  sorted(), which returns a new list.
- Then upgraded to Counter to get O(n) instead of O(n log n).
"""

import random
import string
from collections import Counter

import pytest


def is_anagram(s, t):
    return Counter(s) == Counter(t)


def is_anagram_sorted(s, t):
    return sorted(s) == sorted(t)


SOLUTIONS = [is_anagram, is_anagram_sorted]


@pytest.mark.parametrize("solution", SOLUTIONS)
@pytest.mark.parametrize(
    "s, t, expected",
    [
        ("cat", "cat", True),
        ("anagram", "nagaram", True),
        ("rat", "car", False),
        ("t", "t", True),
        ("t", "b", False),
        ("aaa", "aaaa", False),
        ("aaa", "aaa", True),
        ("cat" * 1000, "cat" * 1000, True),
        # Catches a solution that only compares letter sets and lengths.
        ("aab", "abb", False),
    ],
)
def test_cases(solution, s, t, expected):
    assert solution(s, t) is expected


@pytest.mark.parametrize("solution", SOLUTIONS)
def test_max_size_shuffled_copy(solution):
    rng = random.Random(242)
    s = "".join(rng.choices(string.ascii_lowercase, k=50_000))
    letters = list(s)
    rng.shuffle(letters)
    assert solution(s, "".join(letters)) is True


@pytest.mark.parametrize("solution", SOLUTIONS)
def test_max_size_one_letter_differs(solution):
    assert solution("a" * 50_000, "a" * 49_999 + "b") is False
