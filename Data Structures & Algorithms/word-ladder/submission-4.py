from collections import deque
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        

        adj=defaultdict(list)
        adj2=defaultdict(list)
        adj_final=defaultdict(set)
        wordList.append(beginWord)

        for word in wordList:
            for i in range(len(word)):
                adj[word[:i]+"*"+word[i+1:]].append(word)
                adj2[word].append(word[:i]+"*"+word[i+1:])

        for word in wordList:
            for parent in adj2[word]:
                adj_final[word]|=set(adj[parent])
        
        if endWord not in adj_final:
            return 0
        print(adj_final)
        
        q=deque([(endWord,1)])
        visit=set(endWord)
        while q:
            cand,count=q.popleft()

            for nei in adj_final[cand]:
                if nei == beginWord:
                    return count+1

                if nei not in visit:
                    q.append((nei,count+1))
                    visit.add(nei)
        
        return 0



        

