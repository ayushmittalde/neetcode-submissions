class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:

        currSum=0
        minSum=float("inf")
        currMin=0
        maxSum=float("-inf")
        for i in nums:
            currSum+=i
            maxSum=max(maxSum,currSum)

            if currSum<0:
                currSum=0
            
            currMin+=i
            minSum=min(minSum,currMin)

            if currMin>0:
                currMin=0
        
        arraySum=sum(nums)
        
        if minSum==arraySum:
            return maxSum
            
        return max(arraySum-minSum,maxSum)
