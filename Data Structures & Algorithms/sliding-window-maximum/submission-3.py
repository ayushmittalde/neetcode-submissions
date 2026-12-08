import heapq as h

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:

        window=defaultdict(int)
        heap=[]
        sol=[]
        for i in range (k):
            h.heappush_max(heap,nums[i])
            window[nums[i]]+=1
        
        sol.append(heap[0])

        i=k
        l=0
        nl=len(nums)
        while i<nl:

            h.heappush_max(heap,nums[i])
            window[nums[i]]+=1
            window[nums[l]]-=1

            if window[nums[l]] <1:
                del  window[nums[l]]
            l+=1

            while heap[0] not in window:
                h.heappop_max(heap)
            
            sol.append(heap[0])
            i+=1
        
        return sol
