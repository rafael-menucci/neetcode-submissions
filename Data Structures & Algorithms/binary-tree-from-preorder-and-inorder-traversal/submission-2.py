# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inorder_pos = {val: i for i, val in enumerate(inorder)}

        next_root = 0

        def build(left: int, right: int) -> Optional[TreeNode]:

            nonlocal next_root

            if left > right:
                return None

            root = TreeNode(preorder[next_root])
            next_root += 1

            mid = inorder_pos[root.val]

            root.left = build(left, mid - 1)
            root.right = build(mid + 1, right)

            return root

        return build(0, len(inorder) - 1)