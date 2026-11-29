class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        nl=len(nums)
        res=nl+1
        l=0
        som=0


        for r in range(nl):
            som+=nums[r]

            while som>=target:
                res=min(res,r-l+1)
                som-=nums[l]
                l+=1
        
        if res==nl+1:
            return 0
        return res