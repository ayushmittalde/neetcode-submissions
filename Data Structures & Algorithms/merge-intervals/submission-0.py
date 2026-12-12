class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        ni=len(intervals)

        if ni==1:
            return intervals

        intervals.sort(key = lambda x : x[0])

        sol=[]
        i=0
        cand_l,cand_h=intervals[0][1],intervals[0][1]
       
        while i< ni:
            
            while i< ni and cand_h>=intervals[i][0]:
                cand_l,cand_h=[min(intervals[i][0],cand_l),max(intervals[i][1],cand_h)]
                i+=1

            sol.append([cand_l,cand_h])
            if i <ni:
                cand_l,cand_h=intervals[i]


        return sol

        