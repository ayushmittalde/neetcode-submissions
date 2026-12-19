class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rowLen,colLen=len(board),len(board[0])
        idx=0
        visited=set()

        def dfs(r,c,idx):
            if (r,c) in visited or r >=rowLen or r<0 or c>=colLen or c<0 or word[idx]!=board[r][c] :
                return False
            elif word[idx]==board[r][c] and idx==(len(word)-1):
                return True
            
            visited.add((r,c))
            idx+=1
            result= (
            dfs(r,c-1,idx) 
            or dfs(r,c+1,idx) 
            or dfs(r+1,c,idx) 
            or dfs(r-1,c,idx)
            )
            visited.remove((r,c))
            return result

        for r in range(rowLen):
            for c in range(colLen):
                if dfs(r,c,0):
                    return True 

        return False
