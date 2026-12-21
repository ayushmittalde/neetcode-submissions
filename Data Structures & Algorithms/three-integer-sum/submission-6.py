class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        idx=0
        numsLen=len(nums)
        sol=[]
        while idx<(numsLen-2):

            l=idx+1
            r=numsLen-1

            while (l<r):
                if nums[l]+nums[r]==-nums[idx]:
                    sol.append([nums[idx],nums[l],nums[r]])
                    l+=1
                    r-=1
                    while l<r and nums[l]==nums[l-1] :
                        l+=1
                    
                    while l<r and nums[r]==nums[r+1]:
                        r-=1

                elif nums[l]+nums[r]>(-nums[idx]):
                    r-=1
                else:
                    l+=1

            idx+=1
            while idx<numsLen-2 and nums[idx]==nums[idx-1]:
                idx+=1
    
        return sol

