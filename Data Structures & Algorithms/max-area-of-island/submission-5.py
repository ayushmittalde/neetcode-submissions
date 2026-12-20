
class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        rowLen = len(grid)
        colLen = len(grid[0])
        maxArea = 0

        for r in range(rowLen):
            for c in range(colLen):

                if grid[r][c] == 1:

                    stack = [(r, c)]
                    grid[r][c] = 0
                    area = 0

                    while stack:
                        cr, cc = stack.pop()
                        area += 1

                        for nr, nc in [
                            (cr+1, cc),
                            (cr-1, cc),
                            (cr, cc+1),
                            (cr, cc-1)
                        ]:
                            if (0 <= nr < rowLen and
                                0 <= nc < colLen and
                                grid[nr][nc] == 1):

                                grid[nr][nc] = 0
                                stack.append((nr, nc))

                    maxArea = max(maxArea, area)

        return maxArea
