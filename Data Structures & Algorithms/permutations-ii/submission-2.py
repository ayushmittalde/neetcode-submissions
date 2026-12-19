class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        
        numsLen=len(nums)
        inUse=[False]*numsLen
        nums.sort()
        sol=[]
        temp=[]
        def permute(i):
            nonlocal numsLen
            if len(temp)==numsLen:
                sol.append(temp.copy())
                return
            elif i>=numsLen:
                return

            last=None
            for idx in range(numsLen):
                if not inUse[idx] and nums[idx]!=last:
                    temp.append(nums[idx])
                    inUse[idx]=True
                    last=nums[idx]
                    permute(i+1)
                    temp.pop()
                    inUse[idx]=False
            return 

        permute(0)
        return sol