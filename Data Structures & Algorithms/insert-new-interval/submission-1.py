class Solution:
    def insert(self, intervals: List[List[int]], newI: List[int]) -> List[List[int]]:
           
        li=len(intervals)
        def bsearch()->int:
            l=0
            r=li-1
            mid=0
            while (l<=r):
                mid=(l+r)>>1

                if intervals[mid][1]>newI[0]:
                    r=mid-1
                elif intervals[mid][1]<newI[0]:
                    l=mid+1
                elif intervals[mid][1]==newI[0]:
                    return mid

            return l
        
        #merge starts
        left=bsearch()
        index=left
        while left<li and intervals[left][0] <= newI[1]:

            newI[0]=min(newI[0],intervals[left][0])
            newI[1]=max(newI[1],intervals[left][1])
            left+=1

        return intervals[:index]+[newI]+intervals[left:]
            