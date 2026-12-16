class Solution:
    def canJump(self, nums: List[int]) -> bool:
        howFar=[-1]*len(nums)
        howFar[-1]=True

        def traverse(i):
            if i >=(len(nums)-1):
                return True
            
            if howFar[i]!=-1:
                return howFar[i]

            howFar[i]=False

            for step in range(nums[i],0,-1):
                if traverse(i+step):
                    howFar[i]=True
                    break
            
            return howFar[i]
        
        
        traverse(0)

        return True if howFar[0]==True else False