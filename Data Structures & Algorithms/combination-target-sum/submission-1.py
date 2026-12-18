class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        sol=[]
        temp=[]
        rSum=0
        numsLen=len(nums)
        def choose(i):
            nonlocal rSum
            if rSum==target:
                sol.append(temp.copy())
                return
            elif i>=numsLen or rSum>target:
                return

            temp.append(nums[i])
            rSum+=nums[i]
                       
            if rSum>target:
                temp.pop()
                rSum-=nums[i]
                return

            choose(i)
            temp.pop()
            rSum-=nums[i]
            choose(i+1)
            return
        
        choose(0)
        
        return sol
