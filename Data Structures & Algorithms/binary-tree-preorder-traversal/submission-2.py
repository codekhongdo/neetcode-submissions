# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        if root is None:
            return []
        elif root.left is None and root.right is None:
            return [root.val]
        elif root.left is None:
            A=[root.val]
            root=root.right
            return A+self.preorderTraversal(root)
        elif root.right is None:
            A=[root.val]
            root=root.left
            return A+self.preorderTraversal(root)       
        else:
            A=[root.val]+self.preorderTraversal(root.left)
            return A+self.preorderTraversal(root.right)