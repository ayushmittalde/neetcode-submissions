class Node:
    def __init__(self):
        self.mp = {}
        self.eow = False


class Solution:
    def minExtraChar(self, s: str, dictionary: List[str]) -> int:

        root = Node()
        n = len(s)

        # Build Trie
        for word in dictionary:
            curr = root
            for c in word:
                if c not in curr.mp:
                    curr.mp[c] = Node()
                curr = curr.mp[c]
            curr.eow = True

        memo = {}

        def dfs(i):

            if i >= n:
                return 0

            if i in memo:
                return memo[i]

            # Choice 1: Consider current character as extra
            ans = 1 + dfs(i + 1)

            # Choice 2: Try to find dictionary words starting at i
            curr = root

            for j in range(i, n):

                if s[j] not in curr.mp:
                    break

                curr = curr.mp[s[j]]

                # Found a dictionary word
                if curr.eow:
                    ans = min(ans, dfs(j + 1))

            memo[i] = ans
            return ans

        return dfs(0)