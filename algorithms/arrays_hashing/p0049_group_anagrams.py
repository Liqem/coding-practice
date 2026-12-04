"""
49. Group Anagrams
https://leetcode.com/problems/group-anagrams/
Pattern: arrays_hashing

Constraints: 1 <= len(strs) <= 10^4, 0 <= len(strs[i]) <= 100, lowercase English letters.

Approach:
- Group words in a dict of key -> list, where the key is the word's letters
  sorted into a string. The key must be hashable, so a sorted string works but
  a Counter does not.
- Looked up the solution, so this attempt did not count as solved.
- To do: redo from scratch at the Week 1 checkpoint.

Complexity: O(n * k log k) time for n words of length k, O(n * k) space.
"""

import pytest

def group_anagrams(strs):
    groups = {}
    for word in strs:
        key = "".join(sorted(word))
        if key not in groups:
            groups[key] = []
        groups[key].append(word)
    return list(groups.values())


def normalise(groups):
    """Ignore the order of groups and of words within groups."""
    return sorted(sorted(group) for group in groups)


@pytest.mark.parametrize(
    "strs, expected",
    [
        (
            ["eat", "tea", "tan", "ate", "nat", "bat"],
            [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]],
        ),
        ([""], [[""]]),
        (["a"], [["a"]]),
        (["ab", "aab"], [["ab"], ["aab"]]),     # two separate groups
        (["a", "a"], [["a", "a"]]),
    ],
)
def test_group_anagrams(strs, expected):
    assert normalise(group_anagrams(strs)) == normalise(expected)
