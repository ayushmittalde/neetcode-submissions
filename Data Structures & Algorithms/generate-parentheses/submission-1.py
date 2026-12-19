class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        sol=[]
        temp=[]
        openClose=0
        def compute():
            nonlocal openClose        
            if len(temp)==(n*2) and openClose==0:
                sol.append("".join(temp))
                return
            elif len(temp)==(n*2) and openClose>0:
                return
            elif openClose <0:
                return
            
            temp.append("(")
            openClose+=1
            compute()
            temp.pop()
            temp.append(")")
            openClose-=2
            compute()
            temp.pop()
            openClose+=1
            return

        compute()
        return sol
