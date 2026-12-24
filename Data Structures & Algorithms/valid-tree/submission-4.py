class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges)!=n-1:
            return False

        adj=defaultdict(list)

        for a,b in edges:
            adj[a].append(b)
            adj[b].append(a)
              
        visited=set()

        def dfs(node:int,parent:int):

            if node in visited:
                return False

            visited.add(node)

            for neigh in adj[node]:
                if neigh == parent:
                    continue

                if not dfs(neigh,node):
                    return False

            return True

        return (dfs(0,-1) and len(visited)==n)


