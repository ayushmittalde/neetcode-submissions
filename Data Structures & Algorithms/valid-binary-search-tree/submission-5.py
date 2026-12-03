# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        MAX=1000000001
        MIN=-1000000001
        sol =True

        if root is None:
            return True

        def dfs (root,minx,maxx):
            nonlocal sol
            if root is None or sol==False:
                return 
            
            if minx<root.val<maxx:
                dfs(root.left,minx,root.val)
                dfs(root.right,root.val,maxx)

            else:
                sol=False
        
        dfs(root.left,MIN,root.val)
        dfs(root.right,root.val,MAX)

        return sol