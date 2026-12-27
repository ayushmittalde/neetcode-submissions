class Solution:
    def longestPalindrome(self, s: str) -> str:
        res=""
        resLen=0
        sLen=len(s)

        for i in range(sLen):
            l,r=i,i

            while l>=0 and r < sLen and s[r]==s[l]:
                if r-l+1 >resLen:
                    res=s[l:r+1]
                    resLen=r-l+1
                r+=1
                l-=1
            
            l,r=i,i+1

            while l>=0 and r < sLen and s[r]==s[l]:
                if r-l+1 >resLen:
                    res=s[l:r+1]
                    resLen=r-l+1
                
                r+=1
                l-=1
        
        return res
            
            