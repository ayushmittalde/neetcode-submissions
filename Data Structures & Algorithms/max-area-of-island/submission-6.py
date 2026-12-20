class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rowLen=len(grid)
        colLen=len(grid[0])
        maxArea=0

        for r in range(rowLen):
            for c in range(colLen):

                if grid[r][c]==1:

                    stack=[(r,c)]

                    count=0
                    while stack:
                        row,col=stack.pop()
                        grid[row][col]=0
                        for rr,cc in [(row+1,col),(row-1,col),(row,col+1),(row,col-1)]:
                            if (0<=rr<rowLen) and (0<=cc<colLen) and grid[rr][cc]==1:
                                stack.append((rr,cc))
                                count+=1
                                grid[rr][cc]=0
                        
                        maxArea=max(maxArea,count+1)
        
        return maxArea

