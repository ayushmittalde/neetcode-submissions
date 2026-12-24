class Solution:
    def findOrder(self, numCourses: int, pre: List[List[int]]) -> List[int]:
        adj=defaultdict(list)

        for a,b in pre:
            adj[b].append(a)
        
        visited =set()
        path=set()
        sol=[]

        def dfs (node:int):

            if node in path:
                return False
            
            elif node in visited:
                return True

            elif node not in adj:
                sol.append(node)
                visited.add(node)
                return True
            
            path.add(node)

            for neigh in adj[node]:
                if neigh not in visited:
                    if not dfs(neigh):
                        return False

            visited.add(node)
            path.remove(node)
            sol.append(node)
            return True

        for i in range(numCourses):
            if not dfs(i):
                return []
        
        return sol[::-1]