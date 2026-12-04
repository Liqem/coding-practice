"""
217. Contains Duplicate
https://leetcode.com/problems/contains-duplicate/
Pattern: arrays_hashing

Constraints: 1 <= len(nums) <= 10^5, -10^9 <= nums[i] <= 10^9

Approach:
- First attempt used list.count() inside a loop: O(n^2), Time Limit Exceeded
  on large inputs (65/80 tests passed).
- Fix: track seen values in a set, so each membership check is O(1).
- Alternative one-liner: a set drops duplicates, so compare its size with the list.

Complexity: O(n) time, O(n) extra space for both versions.
The loop can stop early at the first duplicate; the one-liner always builds the full set.
"""

import pytest


def contains_duplicate(nums: list[int]) -> bool:
    seen = set()
    for number in nums:
        if number in seen:
            return True
        seen.add(number)
    return False


def contains_duplicate_one_liner(nums: list[int]) -> bool:
    return len(set(nums)) != len(nums)


SOLUTIONS = [contains_duplicate, contains_duplicate_one_liner]


@pytest.mark.parametrize("solve", SOLUTIONS)
@pytest.mark.parametrize(
    "nums, expected",
    [
        ([1, 2, 3, 1], True),                       # given example
        ([1, 2, 3, 4], False),                      # given example
        ([1, 1, 1, 3, 3, 4, 3, 2, 4, 2], True),     # many duplicates
        ([], False),                                # empty list
    ],
)
def test_examples_and_edge_cases(solve, nums, expected):
    assert solve(nums) is expected


@pytest.mark.parametrize("solve", SOLUTIONS)
def test_large_input_no_duplicates(solve):
    # Added after the TLE: max-size input with no duplicates must run fast.
    assert solve(list(range(100_000))) is False
