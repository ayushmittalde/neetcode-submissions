from copy import deepcopy
class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
           
        col=set()
        diag1=set()
        diag2=set()

        result=[]
        board=[-1]*n

        def compute(r:int):
            nonlocal n

            if r>=n:
                solution=[]
                for rx in range(n):
                    temp=['.']*n
                    temp[board[rx]]='Q'
                    solution.append("".join(temp))

                result.append(solution)
                return

            for c in range(n):
                if (c not in col) and (r+c not in diag1) and (r-c not in diag2):
                    board[r]=c
                    col.add(c)
                    diag1.add(r+c)
                    diag2.add(r-c)
                    compute(r+1)
                    col.remove(c)
                    diag1.remove(r+c)
                    diag2.remove(r-c)
                    board[r]=-1
            
            return
        
        

        compute(0)
    
        return result
        
