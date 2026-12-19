class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        sol=[]
        temp=[]
        numsLen=len(nums)

        def subset(idx:int)->None:
            if idx>=numsLen:
                sol.append(temp.copy())
                return
            
            temp.append(nums[idx])
            subset(idx+1)
            temp.pop()
            next_idx=idx+1
            while (next_idx<numsLen and nums[next_idx]==nums[idx]):
                next_idx+=1
            subset(next_idx)
        
        subset(0)

        return sol