"""
167. Two Sum II - Input Array Is Sorted
https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/
Pattern: two_pointers

Constraints: 2 <= len(numbers) <= 3 * 10^4, -1000 <= numbers[i] <= 1000,
numbers is sorted in non-decreasing order, -1000 <= target <= 1000,
exactly one solution exists. The answer is 1-indexed.

Approach:
- Sorted order means only the sum matters: if it is too big, move the right
  pointer in; if it is too small, move the left pointer in.
- The first attempt had special cases for 0 and for numbers bigger than the
  target, which failed on negatives.
- A tidier version computes the sum once and uses if/elif/else.

Complexity: O(n) time, O(1) space.
"""

import pytest


def two_sum_sorted(numbers, target):
    left, right = 0, len(numbers) - 1
    while left < right:
        if numbers[right] + numbers[left] > target:
            right -= 1
            continue
        if numbers[right] + numbers[left] < target:
            left += 1
            continue
        if numbers[right] + numbers[left] == target:
            return [left + 1, right + 1]


def two_sum_sorted_tidy(numbers, target):
    left, right = 0, len(numbers) - 1
    while left < right:
        total = numbers[left] + numbers[right]
        if total > target:
            right -= 1
        elif total < target:
            left += 1
        else:
            return [left + 1, right + 1]


SOLUTIONS = [two_sum_sorted, two_sum_sorted_tidy]


@pytest.mark.parametrize("solve", SOLUTIONS)
@pytest.mark.parametrize(
    "numbers, target, expected",
    [
        ([2, 7, 11, 15], 9, [1, 2]),
        ([2, 3, 4], 6, [1, 3]),
        ([-1, 0], -1, [1, 2]),
        # Added after failure: a "skip if bigger than target" shortcut breaks with negatives.
        ([-3, 3, 4, 90], 0, [1, 2]),
        ([1, 1, 3], 2, [1, 2]),     # duplicates
        ([1, 2], 3, [1, 2]),        # smallest input
    ],
)
def test_two_sum_sorted(solve, numbers, target, expected):
    assert solve(numbers, target) == expected
