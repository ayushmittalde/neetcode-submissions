class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        
        target=sum(matchsticks)
        lmatch=len(matchsticks)
        if target%4!=0:
            return False

        target=target//4

        matchsticks.sort()
        if matchsticks[-1]>target:
            return False

        inUse=[False]*lmatch


        def dfs(start,rSum,count):
            nonlocal target, lmatch

            if rSum==target:
                if count==3:
                    return True
                
                return dfs(0,0,count+1)

            if rSum>target or start>=lmatch:
                return False

            last=None
            for i in range(start,lmatch):

                if inUse[i]==True or matchsticks[i]==last:
                    continue
                
                if (rSum+matchsticks[i])>target:
                    break
                
                inUse[i]=True

                if dfs(i+1,rSum+matchsticks[i],count):
                    return True

                last=matchsticks[i]
                inUse[i]=False
                
            return False

        return dfs(0,0,0)