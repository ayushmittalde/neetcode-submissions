class Solution:
    def totalNQueens(self, n: int) -> int:
        
        count=0
        col=set()
        diag1=set()
        diag2=set()

        def compute(r:int):
            nonlocal n,count

            if r==n:
                count+=1
                return
            
            for c in range (n):

                if (c not in col) and (r+c not in diag1) and (r-c not in diag2):
                    col.add(c)
                    diag1.add(r+c)
                    diag2.add(r-c)
                    compute(r+1)
                    col.remove(c)
                    diag1.remove(r+c)
                    diag2.remove(r-c)
            
            return

        compute(0)

        return count