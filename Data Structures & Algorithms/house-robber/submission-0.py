class Solution:
    def rob(self, nums: List[int]) -> int:
        
        numsL=len(nums)
        def money(idx:int)->(int,int):

            if idx>=numsL:
                return 0,0
            
            wt,wth=money(idx+1)

            return (nums[idx]+wth , max(wt,wth))
        
        return max(money(0))

            
