import heapq as h
class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        store=[]
        result=[]
        if a:
            store.append([a,'a'])
        if b:
            store.append([b,'b'])
        if c:
            store.append([c,'c'])

        if not store :
            return ""
        h.heapify_max(store)

        maxchar=store[0][1]
        wait=deque()
        count=0
        while store:
            freq,char=h.heappop_max(store)

            if freq>1 and char==maxchar:
                result.extend([char,char])
                count+=2
                freq-=2
                if store and freq < store[0][0]:
                    maxchar=store[0][1]
            elif freq>0 :
                result.append(char)
                count+=1
                freq-=1
            
            if freq:
                wait.append([freq,char,count+1])

            if wait and wait[0][2]<=count:
                h.heappush_max(store,[wait[0][0],wait[0][1]])
                wait.popleft()
        
        return "".join(result)


