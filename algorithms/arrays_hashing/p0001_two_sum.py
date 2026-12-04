"""
1. Two Sum
https://leetcode.com/problems/two-sum/
Pattern: arrays_hashing

Constraints: 2 <= len(nums) <= 10^4, -10^9 <= nums[i] <= 10^9, -10^9 <= target <= 10^9,
exactly one valid answer exists.

Approach:
- Current solution: O(n^2) brute force, checking every pair of indices.
- To do: O(n) one pass with a dict (value -> index), checking for target - num
  before inserting the current number.

Complexity: O(n^2) time, O(1) extra space (brute force).
"""

import pytest

def two_sum(nums, target):
    for x in range(0, len(nums) - 1):
        for y in range(x + 1, len(nums)):
            if nums[x] + nums[y] == target:
                return [x, y]
    return []


@pytest.mark.parametrize(
    "nums, target, expected",
    [
        ([2, 7, 11, 15], 9, [0, 1]),
        ([3, 2, 4], 6, [1, 2]),                 # must not reuse the same 3
        ([3, 3], 6, [0, 1]),                    # duplicates
        ([-1, -2, -3, -4, -5], -8, [2, 4]),     # negatives
    ],
)
def test_two_sum(nums, target, expected):
    assert two_sum(nums, target) == expected
