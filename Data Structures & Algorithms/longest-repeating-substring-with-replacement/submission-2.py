class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        maxfmap=defaultdict(int)
        maxf=0
        res=0

        l=0

        for r in range(len(s)):
            maxfmap[s[r]]+=1
            maxf=max(maxf,maxfmap[s[r]])

            temp=r-l+1
            if temp-maxf<=k:
                res=max(res,temp)
            else:
                maxfmap[s[l]]-=1
                l+=1
                
        
        return res