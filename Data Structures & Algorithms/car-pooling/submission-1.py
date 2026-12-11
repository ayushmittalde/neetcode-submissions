import heapq as h
class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        
        drop=[]
        trips.sort(key=lambda x :x[1])

        for people,f,t in trips:

            while drop and drop[0][0]<=f:
                capacity+=drop[0][1]
                h.heappop(drop)
            
            if capacity>=people:
                capacity-=people
                h.heappush(drop,(t,people))
            else:
                return False
        
        return True
        