"""
Problem: 94. Binary Tree Inorder Traversal
Difficulty: Easy
Link: https://leetcode.com/problems/binary-tree-inorder-traversal/description/?envType=problem-list-v2&envId=tree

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
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        if root is None:
            return []
        left_side = self.inorderTraversal(root.left)
        right_side = self.inorderTraversal(root.right)

        return left_side + [root.val] + right_side
