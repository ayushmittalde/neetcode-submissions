class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        mapto=defaultdict(list)
        mapfrom=defaultdict(list)

        for a,b in trust:
            mapto[a].append(b)
            mapfrom[b].append(a)
        
        for i in range(1,n+1):
            if mapto[i] == [] and len(mapfrom[i])==n-1:
                return i 

        return -1