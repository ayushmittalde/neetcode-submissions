class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        visited=set()
        perimeter=0
        colLen=len(grid[0])
        rowLen=len(grid)
        def dfs(r:int,c:int)->None:
            nonlocal perimeter
            if ((r,c) in visited) or r<0 or c <0 or c>=colLen or r>=rowLen or grid[r][c]==0:
                return

            if (r-1 <0) or grid[r-1][c]==0 :
                perimeter+=1
            
            if (r+1 >=rowLen) or grid[r+1][c]==0 :
                perimeter+=1
            
            if (c-1 <0) or grid[r][c-1]==0 :
                perimeter+=1
            
            if (c+1 >=colLen) or grid[r][c+1]==0 :
                perimeter+=1

            visited.add((r,c))
            dfs(r+1,c)
            dfs(r-1,c)
            dfs(r,c+1)
            dfs(r,c-1) 
        
        for r in range(rowLen):
            for c in range(colLen):
                if grid[r][c]==1:
                    dfs(r,c)
                    break

        return perimeter