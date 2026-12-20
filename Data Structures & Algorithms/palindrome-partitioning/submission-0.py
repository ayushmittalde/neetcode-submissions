class Solution:
    def partition(self, s: str) -> List[List[str]]:

        def pali(i,j):

            while(i<=j):
                if s[i]==s[j]:
                    i+=1
                    j-=1
                else:
                    return False

            return True
        
        sol=[]
        temp=[]
        sLen=len(s)

        def compute(i:int):
            nonlocal sLen
            if i>=sLen:
                sol.append(temp.copy())
                return 
            
            for ix in range(i,sLen):
                if pali(i,ix):
                    temp.append(s[i:ix+1])
                    compute(ix+1)
                    temp.pop()
        
        compute(0)
        return sol

        