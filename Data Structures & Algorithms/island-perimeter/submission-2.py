class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        visited=set()
        colLen=len(grid[0])
        rowLen=len(grid)

        def dfs(r:int,c:int)->None:

            if r<0 or c <0 or c>=colLen or r>=rowLen or grid[r][c]==0:
                return 1
            
            if (r,c) in visited:
                return 0

            visited.add((r,c))
            temp=dfs(r+1,c)+dfs(r-1,c)+dfs(r,c+1)+dfs(r,c-1)
            return temp
        
        for r in range(rowLen):
            for c in range(colLen):
                if grid[r][c]==1:
                    return dfs(r,c)
                    break

        return 0