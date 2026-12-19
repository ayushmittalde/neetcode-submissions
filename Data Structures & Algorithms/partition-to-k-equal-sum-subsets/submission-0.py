class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        target=sum(nums)

        if target % k !=0:
            return False
        
        nums.sort()
        target=target//k
        numsLen=len(nums)
        if nums[-1]>target:
            return False

        inUse=[False]*numsLen

        def compute(rSum,count,start):
            nonlocal numsLen,target

            if rSum==target:
                if count==(k-1):
                    return True

                return compute(0,count+1,0)

            if start>=numsLen or rSum>target:
                return False
            
            last=None
            for i in range(start,numsLen):

                if nums[i]==last or inUse[i]==True:
                    continue
                
                if (nums[i]+rSum)>target:
                    break
                
                inUse[i]=True
                if compute(rSum+nums[i],count,i+1):
                    return True

                last=nums[i]
                inUse[i]=False

            return False

        return compute(0,0,0)