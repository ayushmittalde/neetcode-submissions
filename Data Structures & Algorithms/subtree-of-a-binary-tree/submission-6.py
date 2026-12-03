class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        sol=False

        def preOrder(root,subroot):
            if (root is not None and subroot is not None): 
                if root.val==subroot.val and preOrder(root.left,subroot.left) and preOrder(root.right,subroot.right):
                    return True
                else:
                    return False
            elif root is None and subroot is None:
                return True
            else:
                return False

        
        def search(root):
            nonlocal sol

            if root is None or sol is True:
                return
            
            if root.val == subRoot.val:
                if preOrder(root,subRoot) and sol==False:
                    sol=True
                    return
            
            search(root.left) 
            search(root.right)
            return

        
        search(root)

        return sol