class Solution:
    def jump(self, nums: List[int]) -> int:
        numsLen=len(nums)
        l,r=0,0
        jump=0
        farthest=-1
        closest=float("inf")
        while r<numsLen-1:

            for i in range(l,r+1,1):
                farthest=max(farthest,nums[i]+i)

            l=r+1
            r=farthest
            jump+=1
        
        return jump