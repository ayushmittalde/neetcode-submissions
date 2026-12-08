import heapq as h
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.sol=nums[:k]
        h.heapify(self.sol)
        self.k=k
        
        for i in range(k,len(nums)):
            h.heappushpop(self.sol,nums[i])

    def add(self, val: int) -> int:

        if len(self.sol)<self.k:
            h.heappush(self.sol,val)
        else:
            h.heappushpop(self.sol,val)

        return self.sol[0]
        
