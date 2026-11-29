class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        maxfmap=defaultdict(int)
        maxf=0
        res=0

        l=0

        for r in range(len(s)):
            maxfmap[s[r]]+=1
            maxf=max(maxf,maxfmap[s[r]])

            if (r-l+1)-maxf<=k:
                res=max(res,r-l+1)
            else:
                maxfmap[s[l]]-=1
                l+=1
                
        
        return res