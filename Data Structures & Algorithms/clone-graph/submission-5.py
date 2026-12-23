"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        
        if not node:
            return

        maps={}
        stack=[]
        stack.append(node)

        while stack:
            ele=stack.pop()
            maps[ele]=Node(val=ele.val)

            for nodex in ele.neighbors:
                if nodex not in maps:
                    stack.append(nodex)
        
        stack=[]
        stack.append(node)
        visited=set()
        visited.add(node)
        

        while stack:
            ele=stack.pop()
            cand=maps[ele]

            for nodex in ele.neighbors:
                cand.neighbors.append(maps[nodex])
                if nodex not in visited:
                    stack.append(nodex)
                    visited.add(nodex)
        
        return maps[node]

