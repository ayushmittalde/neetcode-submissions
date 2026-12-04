# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        minele=float("-inf")
        count=k

        def dfs(root)->bool:
            nonlocal count,minele
            if root is None :
                return False
            
            if not dfs(root.left):
                minele=root.val
                count-=1

                if count==0:
                    return True
                
                return dfs(root.right)
                
            else:
                return True


        dfs(root)

        return minele

