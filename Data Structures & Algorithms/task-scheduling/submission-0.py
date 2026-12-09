import heapq as h
from collections import deque
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        
        count=defaultdict(int)
        for i in tasks:
            count[i]+=1
        
        minHeap=list(count.values())
        h.heapify_max(minHeap)
        wait=deque()
        count =0
        task=0

        while minHeap or wait:

            if not minHeap:
                task,count=wait[0]
                task-=1
                wait.popleft()
            else:
                task=h.heappop_max(minHeap)-1
            
            count+=1

            if task:
                wait.append((task,count+n))
            
            if wait and wait[0][1]<=count:
                h.heappush_max(minHeap,wait[0][0])
                wait.popleft()
        
        return count

