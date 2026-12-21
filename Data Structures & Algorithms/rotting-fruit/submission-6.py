from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        q=deque()
        countFresh=0
        minute=0
        rowLen=len(grid)
        colLen=len(grid[0])
        

        for r in range(rowLen):
            for c in range (colLen):
                if grid[r][c]==2:
                    q.append((r,c))
                
                if grid[r][c]==1:
                    countFresh+=1

        q.append((None,None))
        
        while q:

            r,c =q.popleft()

            if r==None:
                
                if q:
                    q.append((None,None))

                minute+=1
                continue

            for rx,cx in [(r+1,c),(r-1,c),(r,c+1),(r,c-1)]:
                print(rx,cx,rowLen,colLen)
                if rx<0 or cx<0 or (rx>=rowLen) or (cx>=colLen) or (grid[rx][cx]==0) or (grid[rx][cx]==2) :
                    continue
                
                if grid[rx][cx]==1:
                    grid[rx][cx]=2
                    q.append((rx,cx))
                    countFresh-=1
            
        
        if countFresh !=0:
            return -1
        else:
            return minute-1

