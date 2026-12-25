from collections import deque
class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        
        if n==1 :
            return [0]
            
        adj=defaultdict(set)

        for a,b in edges:
            adj[a].add(b)
            adj[b].add(a)
        
        edge_cnt={}
        leaves=deque()
        visit=set()
        for v in adj:
            edge_cnt[v]=len(adj[v])

            if edge_cnt[v]==1:
                leaves.append(v)

        remaining =n

        while remaining >2 :

            remaining-=len(leaves)
            
            for _ in range(len(leaves)):
                cand=leaves.popleft()

                for nei in adj[cand]:
                    edge_cnt[nei]-=1
                
                    if edge_cnt[nei]==1 :
                        leaves.append(nei)
                
        
        return list(leaves)