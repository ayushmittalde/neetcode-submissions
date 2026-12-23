class Solution:
    def solve(self, board: List[List[str]]) -> None:
        
        stack=[]
        rowLen=len(board)
        colLen=len(board[0])
        
        for c in range(colLen):
            if board[0][c]=="O":
                stack.append((0,c))
            if board[rowLen-1][c]=="O":
                stack.append((rowLen-1,c))

        for r in range(rowLen):
            if board[r][0]=="O":
                stack.append((r,0))
            if board[r][colLen-1]=="O":
                stack.append((r,colLen-1))
        
        while stack:
            r,c=stack.pop()
            board[r][c]="V"
            for rx,cx in [(r-1,c),(r+1,c),(r,c+1),(r,c-1)]:

                if rx<0 or cx<0 or rx>=rowLen or cx>=colLen or board[rx][cx]!="O":
                    continue
                
                if board[rx][cx]=="O":
                    stack.append((rx,cx))
                    board[rx][cx]="V"
        
        for r in range(rowLen):
            for c in range(colLen):
                if board[r][c]=="V":
                   board[r][c]="O"
                else:
                    board[r][c]="X" 
                    

