"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
import heapq as h
class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        
        intervals.sort(key=lambda x :x.start)

        goingOn=[]
        count = 0
        for i in intervals:
            if goingOn and i.start>=goingOn[0][0]:
                    h.heapreplace(goingOn,(i.end,i.start))
            else:
                count+=1
                h.heappush(goingOn,(i.end,i.start))

        return count