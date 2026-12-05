# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        
        def dfs(root):

            if root is None:
                return (0,0)
            
            lw,lwt=dfs(root.left)
            rw,rwt=dfs(root.right)

            w=root.val+lwt+rwt
            wt=max(lw,lwt)+max(rw,rwt)

            return (w,wt)
        
        x,y=dfs(root)

        return max(x,y)
