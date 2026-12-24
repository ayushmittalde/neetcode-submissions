class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        adj=defaultdict(list)

        for a,b in prerequisites:
            adj[b].append(a)

        visited=set()
        path=set()

        def dfs(node:int):

            if node in path:
                return False
            
            if node not in adj:
                return True

            path.add(node)

            for neigb in adj[node]:
                if neigb not in visited:
                    if dfs(neigb):
                        visited.add(neigb)
                    else:
                        return False

            path.remove(node)
            return True                    
            
        
        for nodex in adj:
            if nodex not in visited:
                if not dfs(nodex):
                    return False
        
        return True
            

