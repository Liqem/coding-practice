"""
347. Top K Frequent Elements
https://leetcode.com/problems/top-k-frequent-elements/
Pattern: arrays_hashing

Constraints: 1 <= len(nums) <= 10^5, -10^4 <= nums[i] <= 10^4,
1 <= k <= number of distinct elements, the answer is unique.

Approach:
- Count with Counter, then take Counter.most_common(k), which returns
  (item, count) tuples.
- A second version does the same with a list comprehension.
- Follow-up to do: O(n) bucket sort (bucket index = frequency).

Complexity: O(n log k) time (most_common uses a heap), O(n) space.
"""

from collections import Counter

import pytest

def top_k_frequent(nums, k):
    ans = []
    common = Counter(nums).most_common(k)
    for x in range(k):
        ans.append(common[x][0])
    return ans


def top_k_frequent_comprehension(nums, k):
    return [num for num, count in Counter(nums).most_common(k)]


SOLUTIONS = [top_k_frequent, top_k_frequent_comprehension]


@pytest.mark.parametrize("solve", SOLUTIONS)
@pytest.mark.parametrize(
    "nums, k, expected",
    [
        ([1, 1, 1, 2, 2, 3], 2, {1, 2}),
        ([1], 1, {1}),
        ([4, 1, -1, 2, -1, 2, 3], 2, {-1, 2}),  # negatives; first-k-distinct would be wrong
        ([5, 5, 5], 1, {5}),
    ],
)
def test_top_k_frequent(solve, nums, k, expected):
    assert set(solve(nums, k)) == expected
