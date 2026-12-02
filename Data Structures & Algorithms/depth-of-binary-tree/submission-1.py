# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def __init__(self):
        self.count=0
        self.sol=0

    def maxDepth(self, root: Optional[TreeNode]) -> int:
    
        def traverse(root):

            if root is None:
                return
            
            self.count+=1
            self.sol=max(self.sol,self.count)

            traverse(root.left)
            traverse(root.right)
            self.count-=1
        
        traverse(root)

        return self.sol