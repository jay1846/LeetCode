"""
Problem: 100. Same Tree
Difficulty: Easy
Link: https://leetcode.com/problems/same-tree/submissions/2216210810/?envType=problem-list-v2&envId=tree

Approach:
- Recursive DFS(Depth-first-search): Compare current nodes and recursively check left and right subtrees simultaneously.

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
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        if p is None and q is None:
            return True
        if (p is None or q is None) or (p.val != q.val):
            return False

        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)