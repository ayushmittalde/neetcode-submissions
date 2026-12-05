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
                return 
            
            if root.val==key:
                minroot=findmin(root.right)
                if not minroot:
                    root=root.left
                else:
                    dfs(root,minroot)
                    root.val=minroot
            
                return root
            
            elif root.val>key:
                root.left=dfs(root.left,key)
            else:
                root.right=dfs(root.right,key)
            
            return root
        
        def findmin(root):

            if root is None:
                return None

            l=findmin(root.left)

            if l:
                return l
            else:
                return root.val
            
        return dfs(root,key)

