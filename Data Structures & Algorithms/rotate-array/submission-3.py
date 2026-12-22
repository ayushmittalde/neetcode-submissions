class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        def rot(l:int,r:int)->None:

            while (l<=r):
                nums[l],nums[r]=nums[r],nums[l]
                l+=1
                r-=1
        
        
        numsLen=len(nums)
        k=k%numsLen
        rot(0,numsLen-k-1)
        rot(numsLen-k,numsLen-1)
        rot(0,numsLen-1)