class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        track=0
        while(track<len(nums) and nums[track]==0):
            track+=1

        for i in range(track,len(nums)):

            if nums[i]==0:
                nums[track],nums[i]=nums[i],nums[track]
                track+=1
        
        for i in range(track,len(nums)):

            if nums[i]==1:
                nums[track],nums[i]=nums[i],nums[track]
                track+=1 