# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def maxDepth(self, root: Optional[TreeNode]) -> int:
        
        count ,sol=0,0

        def traverse(root):
            nonlocal count,sol

            if root is None:
                return
            
            count+=1
            sol=max(sol,count)

            traverse(root.left)
            traverse(root.right)
            count-=1
        
        traverse(root)

        return sol