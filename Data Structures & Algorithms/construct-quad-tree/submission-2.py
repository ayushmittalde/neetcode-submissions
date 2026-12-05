"""
# Definition for a QuadTree node.
class Node:
    def __init__(self, val=False, isLeaf=False, topLeft=None, topRight=None, bottomLeft=None, bottomRight=None):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight
"""

class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':

        l=u=0
        r=b=len(grid)-1
 
        def konstruct(l,r,u,b):
            
            sumx=0
            for i in range(u,b+1,1):
                    sumx+=sum(grid[i][l:r+1])

            area=(r-l+1)*(r-l+1)
            if sumx==0:
                return Node(val=False, isLeaf=True)
            elif sumx==area:
                return Node(val=True, isLeaf=True)

            nodec=((l+r)>>1)
            noder=((u+b)>>1)
            x=Node()

            x.topLeft=konstruct(l,nodec,u,noder)
            x.topRight=konstruct(nodec+1,r,u,noder)
            x.bottomLeft=konstruct(l,nodec,noder+1,b)
            x.bottomRight=konstruct(nodec+1,r,noder+1,b)

            return x
        
        return konstruct(l,r,u,b)

