import heapq as h
class MedianFinder:

    def __init__(self):
        self.maxHeap=[]
        self.minHeap=[]
        self.median=None

    def addNum(self, num: int) -> None:
        
        if len(self.maxHeap)==len(self.minHeap):
            # i want my min heap to be equal or size of maxheap +1 greater
            # i want every ement of my lower half to be smaller or equal to the elements on the upper half

            cand=h.heappushpop(self.minHeap,num) # fetch me the lowest number  
            h.heappush_max(self.maxHeap,cand) # insert the lowest number
            self.median=self.maxHeap[0]
        else:
            # my lower half is greater , i need to balance 
            cand=h.heappushpop_max(self.maxHeap,num)
            h.heappush(self.minHeap,cand)
            self.median=(self.maxHeap[0]+self.minHeap[0])/2


    def findMedian(self) -> float:
        return self.median
            

        