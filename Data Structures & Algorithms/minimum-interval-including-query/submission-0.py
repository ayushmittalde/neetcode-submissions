import heapq as h
class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        res={}
        intervals.sort()
        minHeap=[]
        i=0
        ni=len(intervals)
        for q in sorted(queries):

            while i<ni and intervals[i][0]<=q:
                h.heappush(minHeap,(intervals[i][1]-intervals[i][0]+1,intervals[i][1]))
                i+=1
            
            while minHeap and minHeap[0][1]<q:
                h.heappop(minHeap)
            
            res[q]=minHeap[0][0] if minHeap else -1
        
        return [res[q] for q in queries]


