# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        def dfs(node: Optional[TreeNode]) -> bool:
            if node is None:
                return -1, True

            left_height, l_is_balanced = dfs(node.left)
            right_height, r_is_balanced = dfs(node.right)
            if abs(left_height - right_height) > 1 or (not l_is_balanced or not r_is_balanced):
                return 0, False
            return 1 + max(left_height, right_height), True

        return dfs(root)[1]
