class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2)<len(s1):
            return False
        
        fp=[0]*26
        cand=[0]*26

        # fingerprinting
        for i in s1:
            fp[ord(i)-ord('a')]+=1
        
        i=0
        
        ## forming the window
        while (i<len(s1)-1):
            cand[ord(s2[i])-ord('a')]+=1
            i+=1
        
        # shifting the window
        l=0
        while (i<len(s2)):
            cand[ord(s2[i])-ord('a')]+=1
            if cand ==fp:
                return True
            i+=1

            cand[ord(s2[l])-ord('a')]-=1
            l+=1
        
        return False
            