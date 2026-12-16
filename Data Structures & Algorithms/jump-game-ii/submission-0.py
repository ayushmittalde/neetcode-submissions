class Solution:
    def jump(self, nums: List[int]) -> int:

        numLen=len(nums)
        minJump=[float("inf")]*numLen
        minJump[-1]=0

        def traverse(i:int):

            if i>=numLen-1:
                return 0

            if minJump[i]!=float("inf"):
                return minJump[i]
            
            for jump in range(nums[i],0,-1):
                minJump[i]=min(traverse(i+jump)+1,minJump[i])
            
            return minJump[i]
        
        traverse(0)

        return minJump[0]