class Solution:
    def countSubstrings(self, s: str) -> int:
        
        count=0
        sLen=len(s)

        for i in range(sLen):
            l,r=i,i

            while l>-1 and r<sLen and s[l]==s[r]:
                count+=1
                l-=1
                r+=1
            
            l,r=i,i+1

            while l>-1 and r<sLen and s[l]==s[r]:
                count+=1
                l-=1
                r+=1
        return count