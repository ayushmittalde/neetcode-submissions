class Solution:
    def rob(self, nums: List[int]) -> int:
        
        wt,wth=0,0
        numsL=len(nums)

        if numsL==1:
            return nums[0]

        # inlcuding last house
        for i in range(numsL-1,-1,-1):
            wt,wth=nums[i]+wth,max(wt,wth)
        
        without_first_house=wth

        # excluding last house
        wt,wth=0,0
        for i in range(numsL-2,-1,-1):
            wt,wth=nums[i]+wth,max(wt,wth)

        with_first_house=wt

        return max( with_first_house,without_first_house)
