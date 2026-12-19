class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        sol=[]
        temp=[]
        openc=0
        closec=0
        def compute():
            nonlocal openc, closec
            if len(temp)==(n*2) and openc==n and closec==n :
                sol.append("".join(temp))
                return

            if openc<n:
                temp.append("(")
                openc+=1
                compute()
                temp.pop()
                openc-=1

            if closec<openc:
                temp.append(")")
                closec+=1
                compute()
                temp.pop()
                closec-=1

            return

        compute()
        return sol
