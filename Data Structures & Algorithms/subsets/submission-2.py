class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        sol=[]
        numsLen=len(nums)
        temp=[]

        def choose(i:int)->None:
            nonlocal numsLen
            if i>=numsLen:
                sol.append(temp.copy())
                return

            temp.append(nums[i])
            choose(i+1)
            temp.pop()
            choose(i+1)
        
        choose(0)

        return sol

