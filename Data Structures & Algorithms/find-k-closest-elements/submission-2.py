class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        larr=len(arr)
        absx=[0]*larr

        for i in range(larr):
            absx[i]=abs(x-arr[i])
        
        l,r,sumx=0,0,0
        sol=[]

        sol=arr[:k]
        sumx=sum(absx[:k])
        r=k
        prev=0
        while r<larr:
            prev=sumx
            sumx+=absx[r]
            sumx-=absx[l]
            l+=1
            r+=1
            if sumx<prev:
                sol=arr[l:r]
            elif sumx>prev:
                return sol
        
        return sol
            
