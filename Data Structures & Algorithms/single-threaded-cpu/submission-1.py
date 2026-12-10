import heapq
from collections import deque

class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        sol=[]
        # heap holds the members which are qualified for the scheduling
        mH=[]
        lent=len(tasks)

        for i in range(lent):
            tasks[i]=[tasks[i][0],tasks[i][1],i]
        
        tasks.sort()
        time=tasks[0][0]

        i=0
        while i<lent or mH :
            while (i<lent) and tasks[i][0]<=time: 
                heapq.heappush(mH,(tasks[i][1],tasks[i][2]))
                i+=1

            if not mH:
                time=tasks[i][0]

            if mH :
                time=time+mH[0][0]
                sol.append(mH[0][1])
                heapq.heappop(mH)

        return sol
            

            
