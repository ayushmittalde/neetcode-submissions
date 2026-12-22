class Solution:
    def pacificAtlantic(self, grid: List[List[int]]) -> List[List[int]]:
        
        rowLen=len(grid)
        colLen=len(grid[0])

        pacific=[[False]*colLen for _ in range(rowLen)]
        atlantic=[[False]*colLen for _ in range(rowLen)]

        stackP=[]
        stackA=[]

        for r in range(rowLen):
            stackP.append([r,0])
            pacific[r][0]=True
            stackA.append([r,colLen-1])
            atlantic[r][colLen-1]=True

        for c in range(colLen):
            stackP.append([0,c])
            pacific[0][c]=True
            stackA.append([rowLen-1,c])
            atlantic[rowLen-1][c]=True
        
        def dfs(stack,ocean):
            
            while stack:
                r,c = stack.pop()

                for rx,cx in [(r-1,c),(r+1,c),(r,c-1),(r,c+1)]:
                    if rx<0 or cx<0 or rx>=rowLen or cx>=colLen or ocean[rx][cx]==True:
                        continue

                    if grid[rx][cx]>=grid[r][c]:
                        ocean[rx][cx]=True
                        stack.append([rx,cx])
            return

        dfs(stackP,pacific)
        dfs(stackA,atlantic)
        sol=[]
        for r in range(rowLen):
            for c in range(colLen):
                if pacific[r][c]==True and atlantic[r][c]==True:
                    sol.append([r,c])

        return sol
