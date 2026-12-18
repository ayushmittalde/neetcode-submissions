class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        rSum=0
        sol=[]
        temp=[]
        lenCandidates=len(candidates)

        def choose(i:int)->None:
            nonlocal rSum,target
            if rSum==target:
                sol.append(temp.copy())
                return
            elif rSum>target or i>=lenCandidates:
                return

            temp.append(candidates[i])
            rSum+=candidates[i]

            if rSum>target:
                temp.pop()
                rSum-=candidates[i]
                return

            choose(i+1)
            temp.pop()
            rSum-=candidates[i]

            tempx=i+1
            while tempx<lenCandidates and candidates[tempx]==candidates[i]:
                tempx+=1
            
            choose(tempx)
                
            return
    
        choose(0)
        return sol