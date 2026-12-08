import heapq as h
import math
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        sol=[]
        
        i=0
        while i<k:
            dis=math.sqrt(points[i][0]**2 + points[i][1]**2)
            h.heappush(sol,(dis,points[i]))
            i+=1
        h.heapify_max(sol)

        while i<len(points):
            dis=math.sqrt(points[i][0]**2 + points[i][1]**2)
            h.heappushpop_max(sol,(dis,points[i]))
            i+=1
        
        for i in range(len(sol)):
            sol[i]=sol[i][1]
        
        return sol