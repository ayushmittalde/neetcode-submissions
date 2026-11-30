class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        l=max(nums)
        r=sum(nums)
        sol=0

        def canPart(target:int)-> bool:
            count=0
            sumx=0

            for i in range(len(nums)):
                sumx+=nums[i]

                if sumx>target:
                    count+=1
                    sumx=nums[i]
            
            if count >=k:
                return False
            
            return True

        while (l<=r):
            mid=(l+r)>>1

            if canPart(mid):
                sol=mid
                r=mid-1
            else:
                l=mid+1
        
        return sol