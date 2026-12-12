class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        end=intervals[0][0]
        count=0
        for i in range(len(intervals)):
            if end>intervals[i][0]:
                end=min(end,intervals[i][1])
                count+=1
            else:
                end=intervals[i][1]

        return count
