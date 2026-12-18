class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        sol=[]
        temp=[]
        lNums=len(nums)
        pic=[False]*lNums

        def compute():
            nonlocal lNums

            if len(temp)==lNums:
                sol.append(temp.copy())
                return 


            for i in range(lNums):
                if not pic[i]:
                    temp.append(nums[i])
                    pic[i]=True
                    compute()
                    temp.pop()
                    pic[i]=False
            return

        compute()
        return sol  