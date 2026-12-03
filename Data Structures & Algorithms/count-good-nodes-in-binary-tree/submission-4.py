# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        count =0
    
        def dfs(root,maxnow):
            nonlocal count

            if root is None:
                return 

            if root.val>=maxnow:
                count+=1
                dfs(root.left,root.val)
                dfs(root.right,root.val)
                return

            dfs(root.left,maxnow)
            dfs(root.right,maxnow)
        
        dfs(root,-101)

        return count