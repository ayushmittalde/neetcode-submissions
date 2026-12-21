from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        q=deque()
        rowLen=len(grid)
        colLen=len(grid[0])

        for r in range(rowLen):
            for c in range(colLen):
                if grid[r][c]==0:
                    q.append((r,c,0))

        # multisource BFS


        while q:

            r,c,dis=q.popleft()

            for rx,cx in [(r+1,c),(r-1,c),(r,c+1),(r,c-1)]:
                if rx < 0 or cx<0 or rx>=rowLen or cx>=colLen or grid[rx][cx]==-1:
                    continue
                
                if grid[rx][cx]==2147483647:
                    grid[rx][cx]=dis+1
                    q.append((rx,cx,dis+1))
        

