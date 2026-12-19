class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        
        sol=[0]

        for i in nums:
            temp=[]
            for subset in sol:
                subset=subset^i
                temp.append(subset)
            
            sol.extend(temp.copy())
        
        
        return sum(sol)