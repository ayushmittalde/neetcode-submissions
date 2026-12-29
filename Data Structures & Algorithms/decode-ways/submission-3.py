class Solution:
    def numDecodings(self, s: str) -> int:
        
        lenS=len(s)
        valid=set()

        for i in range(1,27,1):
            valid.add(str(i))
        
        last_1=1
        last_2=0
        curr=0

        for i in range(lenS-1,-1,-1):
            
            if s[i] in valid:
                curr+=last_1

                if s[i:i+2] in valid:
                    curr+=last_2

            last_1,last_2=curr,last_1
            curr=0


        
        return last_1
                