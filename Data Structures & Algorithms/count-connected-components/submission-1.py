class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        visited=set()
        adj=defaultdict(list)

        for a,b in edges:
            adj[a].append(b)
            adj[b].append(a)
        
        for i in range(n):
            if i not in adj:
                adj[i]=[]
            
        
        def dfs(node):
            visited.add(node)

            for nei in adj[node]:
                if nei not in visited:
                    dfs(nei)
            
            return
        
        count =0

        for i in range(n):

            if i not in visited:
                count+=1
                dfs(i)
        
        return count
