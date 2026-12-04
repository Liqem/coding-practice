"""
383. Ransom Note
https://leetcode.com/problems/ransom-note/
Pattern: arrays_hashing

Constraints: 1 <= len(ransomNote), len(magazine) <= 10^5, lowercase English letters.

Approach:
- Count both strings; for every letter in the note, the magazine must have at
  least as many copies. Check counts, not just presence.
- Alternative: Counter subtraction keeps only positive counts, so an empty
  result means the magazine covers the note.

Complexity: O(n + m) time, O(1) space (at most 26 keys).
"""

from collections import Counter

import pytest

def can_construct(ransomNote, magazine):
    note = Counter(ransomNote)
    mag = Counter(magazine)
    for c in note:
        if note[c] > mag[c]:
            return False
    return True


def can_construct_subtraction(ransomNote, magazine):
    return not (Counter(ransomNote) - Counter(magazine))


SOLUTIONS = [can_construct, can_construct_subtraction]


@pytest.mark.parametrize("solve", SOLUTIONS)
@pytest.mark.parametrize(
    "ransom_note, magazine, expected",
    [
        ("a", "b", False),
        ("a", "a", True),
        ("aa", "ab", False),    # needs more copies than available
        ("aa", "aab", True),
        ("abc", "abc", True),
    ],
)
def test_can_construct(solve, ransom_note, magazine, expected):
    assert solve(ransom_note, magazine) is expected
