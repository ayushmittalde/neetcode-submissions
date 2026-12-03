# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        
        def dfs(root):
            nonlocal val
            if root is None :
                return TreeNode(val=val,left=None,right=None)
                
            if val>root.val:
                root.right=dfs(root.right)
            else:
                root.left=dfs(root.left)
            
            return root
            
        

        return dfs(root)
