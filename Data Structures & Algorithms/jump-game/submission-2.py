class Solution:
    def canJump(self, nums: List[int]) -> bool:
        howFar=[-1]*len(nums)

        def traverse(i):
            if i >=(len(nums)-1):
                if i == len(nums)-1:
                    howFar[i]=len(nums)-1
                return (len(nums)-1)
            
            if howFar[i]!=-1:
                return howFar[i]

            max_i=i
            for step in range(1,nums[i]+1):
                cand=traverse(i+step)
                max_i=max(cand,max_i)
            
            howFar[i]=max_i

            return max_i
        
        
        traverse(0)
        return True if howFar[0]==(len(nums)-1) else False
        

        
