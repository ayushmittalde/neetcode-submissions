from collections import deque
class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        adj=defaultdict(list)

        for a,b in prerequisites:
            adj[a].append(b)
        
        for i in range(numCourses):
            if i not in adj:
                adj[i]=[]

        reachable=defaultdict(set)
        sol=[]
        for node,target in queries:
            if node in reachable :
                if target in reachable[node]:
                    sol.append(True)
                else:
                    sol.append(False)
                continue

            q=deque([node])
            visit=set([node])
            sol.append(False)

            while q:
                cand=q.popleft()
                reachable[node].add(cand)

                for nei in adj[cand]:
                    
                    if nei==target:
                        sol[-1]=True
                    
                    if nei not in visit:
                        q.append(nei)
                        visit.add(nei)

        return sol