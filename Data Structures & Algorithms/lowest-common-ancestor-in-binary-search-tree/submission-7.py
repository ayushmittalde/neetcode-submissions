# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        sol=None
    
        val1,val2= [p.val,q.val] if p.val<q.val else [q.val,p.val] 

        def dfs(root):
            nonlocal val1,val2,sol

            if root is None or sol is not None:
                return
            
            if val1<=root.val<=val2 :
                sol=root
                return

            elif root.val<val1<val2 :
                dfs(root.right)
            elif val1<val2<root.val:
                dfs(root.left)
        
        dfs(root)

        return sol

