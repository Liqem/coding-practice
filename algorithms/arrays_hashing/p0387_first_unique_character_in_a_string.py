"""
387. First Unique Character in a String
https://leetcode.com/problems/first-unique-character-in-a-string/
Pattern: arrays_hashing

Constraints: 1 <= len(s) <= 10^5, s consists of lowercase English letters.

Approach:
- Count characters with Counter, then scan the string in order and return the
  index of the first character whose count is 1. Counter answers how many; the
  string order answers which comes first.
- Earlier attempts used most_common()[-1], which fails on ties and when nothing
  is unique.

Complexity: O(n) time, O(1) space (at most 26 keys).
"""

from collections import Counter

import pytest

def first_uniq_char(s):
    c = Counter(s)
    for i, ch in enumerate(s):
        if c[ch] == 1:
            return i
    return -1


@pytest.mark.parametrize(
    "s, expected",
    [
        ("leetcode", 0),
        ("loveleetcode", 2),    # several unique letters; must return the first
        ("aabb", -1),
        ("z", 0),
        ("aab", 2),             # unique letter is last
    ],
)
def test_first_uniq_char(s, expected):
    assert first_uniq_char(s) == expected
