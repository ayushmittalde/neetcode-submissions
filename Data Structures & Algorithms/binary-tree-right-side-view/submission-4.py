# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:

        if root is None:
            return []
        
        sol=[]
        temp=[]
        last=0
        q=deque([root,None])

        while True:

            x=q.popleft()

            if x==None:
                sol.append(last)

                if len(q)==0:
                    break
                
                q.append(None)
                continue
            
            last=x.val

            if x.left:
                q.append(x.left)
            
            if x.right:
                q.append(x.right)
        
        return sol