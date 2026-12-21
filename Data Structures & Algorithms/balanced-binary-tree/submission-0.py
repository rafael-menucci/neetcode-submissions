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
                return -1

            left, right = dfs(node.left), dfs(node.right)
            if abs(left - right) > 1 or (left == -2 or right == -2):
                return -2
            return 1 + max(left, right)

        
        return dfs(root) != -2