class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        idx=0
        numsLen=len(nums)
        sol=[]
        while idx<(numsLen-3):

            m=idx+1
            while m<(numsLen-2):
            
                l=m+1
                r=numsLen-1

                while (l<r):
                    if nums[idx]+nums[m]+nums[l]+nums[r]==target:
                        sol.append([nums[idx],nums[m],nums[l],nums[r]])
                        l+=1

                        while (nums[l]==nums[l-1]) and l<r:
                            l+=1

                    elif nums[idx]+nums[m]+nums[l]+nums[r]>target:
                        r-=1
                    else:
                        l+=1
                
                m+=1
                while nums[m]==nums[m-1] and m<(numsLen-2):
                    m+=1

            idx+=1

            while (nums[idx]==nums[idx-1]) and idx<(numsLen-3):
                idx+=1
        
        return sol