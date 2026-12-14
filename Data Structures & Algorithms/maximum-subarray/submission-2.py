class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        i=0
        nl=len(nums)
        maxSum=-10001

        def compute(i):
            nonlocal maxSum
            if i>=nl:
                return -10001

            cand=compute(i+1)
            cand=max(nums[i],nums[i]+cand)
            if cand>maxSum:
                maxSum=cand
            return cand

        compute(0)
        return maxSum


