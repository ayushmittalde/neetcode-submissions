"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:

        if not intervals:
            return True 

        intervals.sort(key=lambda x: x.start)

        end=intervals[0].start

        for i in range (len(intervals)):
            if end > intervals[i].start:
                return False
            else:
                end=intervals[i].end
        
        return True