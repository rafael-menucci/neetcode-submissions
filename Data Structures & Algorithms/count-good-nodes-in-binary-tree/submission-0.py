# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        count = 0

        def dfs(root: Optional[TreeNode], max_so_far: int) -> None:
            if root is None:
                return
            nonlocal count

            if root.val >= max_so_far:
                count += 1
            max_so_far = max(root.val, max_so_far)

            dfs(root.left, max_so_far)
            dfs(root.right, max_so_far)
            return

        dfs(root, root.val)

        return count