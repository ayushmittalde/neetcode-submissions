class Solution:
    def numDecodings(self, s: str) -> int:
        
        lenS=len(s)
        last=1
        ways=1
        valid=set()

        for i in range(1,27,1):
            valid.add(str(i))
        
        validId=[0]*(lenS+2)
        validId[-2]=1

        for i in range(lenS-1,-1,-1):
            print(validId,s[i])
            if s[i] in valid:
                validId[i]+=validId[i+1]

                if s[i:i+2] in valid:
                    validId[i]+=validId[i+2]


        
        return validId[0]
                