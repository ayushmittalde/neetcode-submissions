class Node:
    def __init__(self):
        self.maps={}
        self.eow=None
        self.word=None

class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        
        start=Node()

        for word in wordDict:
            curr=start

            for char in word:
                if char not in curr.maps.keys():
                    curr.maps[char]=Node()
                
                curr=curr.maps[char]
            
            curr.eow=True
            curr.word=word

        sol=[]
        sLen=len(s)
        temp=[]

        def compute(i:int,curr):
            nonlocal sLen,start
            if i>=sLen:
                return
            
            if s[i] not in curr.maps.keys():
                return
            
            curr=curr.maps[s[i]]
            
            if curr.eow==True:
                temp.append(curr.word)
                compute(i+1,start)

                if i==sLen-1:
                    sol.append(" ".join(temp))

                temp.pop()

            
            compute(i+1,curr)
            
            return 
            

        compute(0,start)

        return sol