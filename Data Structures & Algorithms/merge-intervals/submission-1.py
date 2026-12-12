class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda x : x[0])
        sol=[intervals[0]]

        for start,end in intervals:

            if start<=sol[-1][1]:
                sol[-1][1]=max(sol[-1][1],end)
            else:
                sol.append([start,end])
        
        return sol