class Node:
    def __init__(self):
        self.maps={}
        self.eow=False

class Solution:
    def minExtraChar(self, s: str, dictionary: List[str]) -> int:
        
        x=Node()
        n=len(s)
        memo={}

        for word in dictionary:
            curr=x
            for c in word:
                if c not in curr.maps:
                    curr.maps[c]=Node()
                
                curr=curr.maps[c]
            curr.eow=True
        
        # minimum characters
        def dfs(i):
            nonlocal n
            if i>=n:
                return 0
            
            if i in memo:
                return memo[i]
            
            # skip the current character
            ans=1+dfs(i+1)

            # find a word which is already there:

            root=x

            for j in range(i,n):
                if s[j] not in root.maps:
                    break
                else:
                    root=root.maps[s[j]]

                if root.eow==True:
                    ans=min(ans,dfs(j+1))
            
            memo[i]=ans
            
            return ans

        return dfs(0)


