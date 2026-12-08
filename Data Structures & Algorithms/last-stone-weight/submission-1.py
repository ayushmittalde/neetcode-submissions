import heapq as h
class Solution:
    def lastStoneWeight(self, sol: List[int]) -> int:
        h.heapify_max(sol)

        while (len(sol)>1):
            x=h.heappop_max(sol)
            y=h.heappop_max(sol)

            if x ==y:
                continue
            
            h.heappush_max(sol,abs(x-y))
        
        return sol[0] if len(sol) else 0
