"""
Problem: 1. Two Sum
Difficulty: Easy
Link: https://leetcode.com

Approach:
- Brute Force: Check all possible pairs using nested loops.

Complexity:
- Time Complexity: O(n^2)
"""

class Solution(object):
    def twoSum(self, nums, target):
        for i in range(len(nums)):
            first_num = nums[i]
            for j in range(i + 1, len(nums)):
                second_num = nums[j]
                if first_num + second_num == target:
                    return [i, j]
