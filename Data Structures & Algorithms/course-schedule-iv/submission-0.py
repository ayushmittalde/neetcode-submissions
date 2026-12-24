from collections import deque
class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        adj=defaultdict(list)

        for a,b in prerequisites:
            adj[a].append(b)
        
        for i in range(numCourses):
            if i not in adj:
                adj[i]=[]

        sol=[]
        for node,target in queries:
            q=deque([node])
            visit=set([node])
            sol.append(False)

            while q:
                cand=q.popleft()

                for nei in adj[cand]:
                    if nei==target:
                        sol[-1]=True
                        q.clear()
                        break
                    elif nei not in visit:
                        q.append(nei)
                        visit.add(nei)
            
        return sol