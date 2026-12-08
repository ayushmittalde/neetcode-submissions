import heapq as h
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        sol=stones
        h.heapify_max(sol)

        while (len(stones)>1):
            x=h.heappop_max(sol)
            y=h.heappop_max(sol)

            if x ==y:
                continue
            
            h.heappush_max(sol,abs(x-y))
        
        return sol[0] if len(sol) else 0
