
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        currentIndex = 0
        arrayLength = len(nums)
        maxSubarraySum = -10001

        def computeMaxEndingHere(currentIndex):
            nonlocal maxSubarraySum

            if currentIndex >= arrayLength:
                return -10001

            maxSumFromNextIndex = computeMaxEndingHere(currentIndex + 1)

            currentSubarraySum = max(
                nums[currentIndex],
                nums[currentIndex] + maxSumFromNextIndex
            )

            maxSubarraySum = max(maxSubarraySum, currentSubarraySum)

            return currentSubarraySum

        computeMaxEndingHere(currentIndex)
        return maxSubarraySum
