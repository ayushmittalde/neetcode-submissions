from collections import Counter,deque
import heapq as h
class Solution:
    def reorganizeString(self, s: str) -> str:
        maps=Counter(s)
        mH=[]
        
        for key,freq in maps.items():
            mH.append((freq,key))
        
        del maps

        h.heapify_max(mH)
        wait=deque()
        res=[]
        count=0
        while mH or wait:
            count+=1

            if not mH and wait:
                return ""
            
            freq,char=h.heappop_max(mH)
            res.append(char)
            freq-=1

            if freq:
                wait.append((freq,char,count+1))

            if wait and wait[0][2]<=count:
                h.heappush_max(mH,(wait[0][0],wait[0][1]))
                wait.popleft()
        
        return "".join(res)
