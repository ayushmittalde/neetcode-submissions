class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        visited=set()
        rowLen=len(grid)
        colLen=len(grid[0])
        count=0
        def dfs(r,c):
            nonlocal rowLen ,colLen
            if (r,c) in visited or r<0 or c<0 or r>=rowLen or c>=colLen or grid[r][c]=='0':
                return False
            
            visited.add((r,c))

            dfs(r,c+1)
            dfs(r+1,c)
            dfs(r-1,c)
            dfs(r,c-1)

            return True

        for r in range(rowLen):
            for c in range(colLen):
                if (grid[r][c]=='1') and dfs(r,c):
                    count+=1
        
        return count
            

            