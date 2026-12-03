# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        sol=False

        def preOrder(root,cand:list):
            if root is None:
                cand.append(None)
                return

            preOrder(root.left,cand)
            cand.append(root.val)
            preOrder(root.right,cand)

            return
        
        def search(root):
            nonlocal sol

            if root is None or sol is True:
                return
            
            if root.val == subRoot.val:
                cand1=[]
                cand2=[]
                preOrder(root,cand1)
                preOrder(subRoot,cand2)
                if cand1==cand2 and sol==False:
                    sol=True
                    return
            
            search(root.left) 
            search(root.right)
            return

        
        search(root)

        return sol