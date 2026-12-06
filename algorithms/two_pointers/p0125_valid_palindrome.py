"""
125. Valid Palindrome
https://leetcode.com/problems/valid-palindrome/
Pattern: two_pointers

Constraints: 1 <= len(s) <= 2 * 10^5, s consists of printable ASCII characters.

Approach:
- Main solution: two pointers moving inward, skipping characters that are not
  alphanumeric and comparing the rest case-insensitively.
- Alternative: clean the string into a list first, then run the same two
  pointers over it.
- Notes on failed attempts: the two-pointer version went through two bugs.
  str(left).isalnum() checked the index number instead of the character, and
  break left the loop instead of continue (which skips to the next round).

Complexity: main solution O(n) time, O(1) space.
List version O(n) time, O(n) space.
"""

import pytest


def is_palindrome(s):
    left, right = 0, len(s) - 1
    while left < right:
        if not s[left].isalnum():
            left += 1
            continue
        if not s[right].isalnum():
            right -= 1
            continue
        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1
    return True


def is_palindrome_list(s):
    word = []
    for x in s:
        if x.isalnum():
            word.append(x)
    left, right = 0, len(word) - 1
    while left < right:
        if word[left].lower() != word[right].lower():
            return False
        left += 1
        right -= 1
    return True


SOLUTIONS = [is_palindrome, is_palindrome_list]


@pytest.mark.parametrize("solve", SOLUTIONS)
@pytest.mark.parametrize(
    "s, expected",
    [
        ("A man, a plan, a canal: Panama", True),
        ("race a car", False),
        (" ", True),        # no letters or digits
        (".,", True),
        ("0P", False),      # digit vs letter
        ("Aa", True),       # mixed case
        ("a", True),
    ],
)
def test_is_palindrome(solve, s, expected):
    assert solve(s) is expected
