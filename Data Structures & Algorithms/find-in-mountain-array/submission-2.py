class Solution:

    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        l=0
        r=mountainArr.length()-1
        sol1=sol2=float("inf")
        cache = {}

        def cachex (key:int)->int:
            if key not in cache:
               cand=mountainArr.get(key)
               cache[key]=cand
            else :
                cand=cache[key]

            return cand
        
        def abinsearch(l:int,r:int):
            
            sol =float("inf")
            while(l<=r):
                mid=(l+r)>>1
                
                if cachex(mid)==target:
                    return mid
                elif cachex(mid)>target:
                    r=mid-1
                else :
                    l=mid+1
                
            return sol

        def dbinsearch(l:int,r:int):
            sol=float("inf")
            while(l<=r):
                
                mid=(l+r)>>1
                if cachex(mid)==target:
                    return mid
                elif cachex(mid)>target:
                    l=mid+1
                else :
                    r=mid-1
                
            return sol

        while (l<r):
            mid=(l+r)>>1

            cand=cachex(mid)
            candr=cachex(mid+1)

            if candr >= cand:
                l=mid+1
            else:
                r=mid

        sol=min(abinsearch(0,l),dbinsearch(l,mountainArr.length()-1))

        return -1 if sol==float("inf") else sol

        
        
