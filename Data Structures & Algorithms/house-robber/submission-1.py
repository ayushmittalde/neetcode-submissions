class Solution:
    def rob(self, nums: List[int]) -> int:
        
        numsL=len(nums)
        wt,wth=0,0

        for i in range(numsL-1,-1,-1):
            wth,wt=max(wt,wth),nums[i]+wth
        
        return max(wth,wt)
            


            
