class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        costL=len(cost)
        minCostR=[0]*costL
        minCostR[0]=0
        minCostR[1]=0
        
        for i in range(2,costL):
            minCostR[i]=min(minCostR[i-1]+cost[i-1],minCostR[i-2]+cost[i-2])
        
        cand1=minCostR[costL-1]+cost[costL-1]
        cand2=minCostR[costL-2]+cost[costL-2]
        return min(cand1,cand2)