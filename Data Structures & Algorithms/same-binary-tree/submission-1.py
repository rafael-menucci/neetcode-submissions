# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
    
        def dfs(p: Optional[TreeNode], q: Optional[TreeNode]):

            if p is None and q is None:
                return True
            if p is None or q is None:
                return False

            left, right = dfs(p.left, q.left), dfs(p.right, q.right)

            return p.val == q.val and left and right
        
        return dfs(p, q)