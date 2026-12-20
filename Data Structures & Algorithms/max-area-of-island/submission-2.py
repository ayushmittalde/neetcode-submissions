class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        visited=set()
        maxArea=0
        rowLen=len(grid)
        colLen=len(grid[0])

        def dfs(r,c):
            nonlocal rowLen,colLen
            if (r,c) in visited or r<0 or c< 0 or r>=rowLen or c>=colLen or grid[r][c]==0:
                return 0
            
            visited.add((r,c))

            area=dfs(r+1,c)+dfs(r-1,c)+dfs(r,c+1)+dfs(r,c-1)

            return area+1

        for r in range(rowLen):
            for c in range(colLen):
                if (r,c) not in visited and grid[r][c]==1:
                    maxArea=max(maxArea,dfs(r,c))
        
        return maxArea