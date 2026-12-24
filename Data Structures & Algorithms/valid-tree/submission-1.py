class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if n==1:
            return True
            
        adj=defaultdict(list)

        for a,b in edges:
            adj[a].append(b)
            adj[b].append(a)
        
        for i in range(n):
            if i not in adj:
                return False
        
        visited=set()
        path=set()

        def dfs(node:int,parent:int):

            if node in path:
                return False

            visited.add(node)
            path.add(node)

            for neigh in adj[node]:
                if neigh == parent:
                    continue

                if not dfs(neigh,node):
                    return False

            path.remove(node)

            return True

        if not dfs(0,-1):
            return False

        for i in range(n):
            if i not in visited:
                return False

        return True

