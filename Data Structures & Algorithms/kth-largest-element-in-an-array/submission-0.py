import heapq as h
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        sol=nums[:k]
        h.heapify(sol)

        for i in range(k,len(nums)):
            h.heappushpop(sol,nums[i])
        
        return sol[0]