class Trie:
    def __init__(self):
        self.maps={}
        self.eow=False
        self.index=-1
    
    def addWord(self,s:str, k:int):
        curr=self
        for c in s:
            if c not in curr.maps:
                curr.maps[c]=Trie()
            
            curr=curr.maps[c]
        
        curr.eow=True
        curr.index=k


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        
        x=Trie()
        ROWS=len(board)
        COLS=len(board[0])
        sol,seen=set(),set()
        for j in range(len(words)):
            x.addWord(words[j],j)
        

        def dfs(r,c,node):
            nonlocal ROWS,COLS

            if (r,c) in seen or r<0 or c<0 or r==ROWS or c==COLS or board[r][c] not in node.maps :
                return
            
            node = node.maps[board[r][c]]
            if node.eow==True:
                sol.add(words[node.index])
            
            seen.add((r,c))
            
            dfs(r+1,c,node)
            dfs(r-1,c,node)
            dfs(r,c+1,node)
            dfs(r,c-1,node)

            seen.remove((r,c))
            return


        for r in range(ROWS):
            for c in range(COLS):
                dfs(r,c,x)

        return list(sol)


