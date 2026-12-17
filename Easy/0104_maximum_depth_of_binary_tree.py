"""
Problem: 0104. Maximum Depth of Binary Tree
Difficulty: Easy
Link: https://leetcode.com/problems/maximum-depth-of-binary-tree/

Approach:
- Use post-order depth-first search (DFS) with recursion.
- Return 0 when the current node is None.
- Recursively compute the maximum depth of left and right subtrees, then return 1 + max(left_depth, right_depth).

Complexity:
- Time Complexity: O(n)
"""


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if root is None:
            return 0

        # compute left and right subtree depths first so the parent can combine them
        left_side = self.maxDepth(root.left)
        right_side = self.maxDepth(root.right)

        # Include the current node (+1) on top of the deeper child branch.
        return 1 + max(left_side, right_side)
