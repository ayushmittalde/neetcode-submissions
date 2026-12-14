class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        i=0
        nl=len(nums)

        store=[None]*nl

        def compute(i):

            if i>=nl:
                return -10001

            if store[i]!=None:
                return store[i]
            
            cand=compute(i+1)

            store[i]=max(nums[i],nums[i]+cand)
            return store[i]
        
        compute(0)
        return max(store)


