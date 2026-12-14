"""
Problem: 0035. Search Insert Position
Difficulty: Easy
Link: https://leetcode.com/problems/search-insert-position/

Approach:
- Use binary search with two pointers (low and high) on the sorted array.
- In each iteration, compute mid and compare nums[mid] with target to narrow the search range in half.
- Return mid immediately if target is found; otherwise, return low after the loop ends, which equals the insertion index.

Complexity:
- Time Complexity: O(log n)
"""


class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        low = 0
        high = len(nums) - 1

        while low <= high:
            mid = (low + high) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                low = mid + 1
            else:
                high = mid - 1
        
        return low
