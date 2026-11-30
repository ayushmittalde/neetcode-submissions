class TimeMap:

    def __init__(self):
        self.maps=defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.maps[key].append([timestamp,value])

    def get(self, key: str, timestamp: int) -> str:
        cand=self.maps[key]
        l=0
        r=len(cand)-1
        res=""

        while(l<=r):
            mid=(l+r)>>1

            if cand[mid][0]==timestamp:
                return cand[mid][1]
            elif cand[mid][0]>timestamp:
                r=mid-1
            else:
                res=cand[mid][1]
                l=mid+1
                
        return res

