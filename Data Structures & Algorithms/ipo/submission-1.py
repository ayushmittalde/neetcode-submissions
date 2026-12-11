import heapq as h
class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        
        projects=[]
        nc=len(capital)
        for i in range (nc):
            capital[i]=(capital[i],profits[i])
        
        capital.sort()

        i=0

        while k>0:

            while i<nc and w>=capital[i][0]:
                h.heappush_max(projects,capital[i][1])
                i+=1
            
            if projects:
                w+=h.heappop_max(projects)
                k-=1
            else:
                return w
        
        return w

