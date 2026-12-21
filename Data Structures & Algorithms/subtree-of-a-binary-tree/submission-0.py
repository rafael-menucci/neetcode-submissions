# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        def dfs(root: Optional[TreeNode], /) -> bool:

            if root is None:
                return False

            return dfs(root.left) or dfs(root.right) or self.is_sub_root(root, subRoot)

        return dfs(root)

    def is_sub_root(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        def dfs_subroot(root: Optional[TreeNode], subRoot: Optional[TreeNode], /) -> bool:

            if root is None and subRoot is None:
                return True
            if root is None or subRoot is None:
                return False

            b_left, b_right = (
                dfs_subroot(root.left, subRoot.left),
                dfs_subroot(root.right, subRoot.right),
            )

            return root.val == subRoot.val and b_left is True and b_right is True

        return dfs_subroot(root, subRoot)