import functools
class Solution:
    def rob(self, nums: List[int]) -> int:
    
        numsL=len(nums)-1
        
        if numsL==0:
            return nums[0]

        @functools.cache
        def money_1(idx:int)->(int,int):

            if idx>=numsL:
                return 0,0
            
            wt,wth=money_1(idx+1)

            return (nums[idx]+wth,max(wt,wth))

        @functools.cache
        def money_2(idx:int)->(int,int):

            if idx>=(numsL+1):
                return 0,0
            
            wt,wth=money_2(idx+1)

            return (nums[idx]+wth,max(wt,wth))
        
        wt_nl,_=money_1(0)
        _,wth_l=money_2(0)


        ans=max(wt_nl,wth_l)
        return ans