# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        sol=0

        def traverse(root):
            if root is None:
                return 0
            
            nonlocal sol
            left,right=0,0
            
            left=traverse(root.left)
            right=traverse(root.right)

            sol=max(sol,left+right)

            return (max(left,right)+1)
         
        traverse(root)

        return sol