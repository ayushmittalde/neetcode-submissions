from copy import deepcopy
class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        
        sol=[]
        valid=[[] for r in range(n)]
        temp=[0 for c in range (n)]
        storeDiagonals={}
        for r in range (n):
            valid[r]=temp.copy()

        def diagonals(r,c) -> List[int]:
            if (r,c) in storeDiagonals:
                return  storeDiagonals[(r,c)]

            sol=[]

            rx=r+1
            cx=c+1
            #bottom right diagonal
            while rx <n and cx < n:
                sol.append((rx,cx))
                rx+=1
                cx+=1

            # upper right
            rx=r-1
            cx=c+1 
            while rx >=0 and cx < n:
                sol.append((rx,cx))
                rx-=1
                cx+=1

            #bottom left
            rx=r+1
            cx=c-1 
            while rx <n and cx >=0 :
                sol.append((rx,cx))
                rx+=1
                cx-=1

            # upper left 
            rx=r-1
            cx=c-1 
            while rx >=0 and cx >=0 :
                sol.append((rx,cx))
                rx-=1
                cx-=1

            storeDiagonals[(r,c)]=sol.copy()
            return sol 
    
        def place (r,c):

            for cx in range(n):
                valid[r][cx]+=1

            for rx in range(n):
                valid[rx][c]+=1
            
            valid[r][c]-=1

            for rx,cx in diagonals(r,c):
                valid[rx][cx]+=1
        
        def unPlace(r,c):

            for cx in range(n):
                valid[r][cx]-=1

            for rx in range(n):
                valid[rx][c]-=1
            
            valid[r][c]+=1

            for rx,cx in diagonals(r,c):
                valid[rx][cx]-=1
        
        def compute(r:int):

            if r>=n:
                sol.append(deepcopy(valid))
                return

            for c in range(n):
                if valid[r][c]==0:
                    place(r,c)
                    compute(r+1)
                    unPlace(r,c)
            
            return
        
        

        compute(0)
        
        for temp in sol:
            for r in range (n):
                for c in range(n):
                    if temp[r][c]!=1:
                        temp[r][c]='.'
                    else:
                        temp[r][c]='Q'
                temp[r]="".join(temp[r])
        return sol
        
