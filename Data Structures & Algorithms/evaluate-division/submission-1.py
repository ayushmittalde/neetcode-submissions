class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        

        adj=defaultdict(list)
        val=defaultdict(float)

        for (a,b),valu in zip(equations,values):
            adj[a].append(b)
            adj[b].append(a)
            val[(a,b)]=valu
            val[(b,a)]=1/valu

        sol=[]
        path=set()

        def dfs(n:str,target:str,temp:float):

            if n in path :
                return False

            path.add(n)
            
            for nei in adj[n]:

                cand=val[(n,nei)]

                if nei==target:
                    temp*=cand
                    sol.append(temp)
                    return True
                elif nei not in path:
                    temp*=cand
                    if dfs(nei,target,temp):
                        return True
                    temp=temp/cand
            
            path.remove(n)
            return False


        for a,b in queries:
            path.clear()
            if not dfs(a,b,1):
                sol.append(-1.0)
        
        return sol
