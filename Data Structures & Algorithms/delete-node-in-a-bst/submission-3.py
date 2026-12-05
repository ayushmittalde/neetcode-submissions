# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        def dfs(root,key):
            if root is None:
                return None
            
            if root.val==key:
                if not root.left:
                    return root.right
                elif not root.right:
                    return root.left
                else: 
                    minroot=findmin(root.right)
                    minroot.left=root.left
                    res=root.right
                    del root
                    return res
            
            elif root.val>key:
                root.left=dfs(root.left,key)
            else:
                root.right=dfs(root.right,key)
            
            return root
        
        def findmin(root):

            while root.left:
                root=root.left

            return root
            
        return dfs(root,key)

