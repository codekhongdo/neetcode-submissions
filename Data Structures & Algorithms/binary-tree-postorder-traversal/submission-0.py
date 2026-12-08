# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        arr=[]
        def postorderTraversals(root):
            if root==None:
                return
            postorderTraversals(root.left)
            postorderTraversals(root.right)
            arr.append(root.val)
            return
        postorderTraversals(root)
        return arr

