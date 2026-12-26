class Solution:
    def climbStairs(self, n: int) -> int:
        
        stairs=[0]*(n+1)
        stairs[1]=1
        if n>1:
            stairs[2]=2 

        if stairs[n]!=0:
            return stairs[n]
        
        for i in range(3,n+1):
            stairs[i]=stairs[i-1]+stairs[i-2]
        
        return stairs[n]