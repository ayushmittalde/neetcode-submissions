from collections import deque
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        

        adj=defaultdict(list)
        wordList.append(beginWord)

        for i in range(len(wordList)):
            for m in range(i+1,len(wordList)):
                if 1 == sum(a != b for a, b in zip(wordList[i], wordList[m])):
                    adj[wordList[i]].append(wordList[m])
                    adj[wordList[m]].append(wordList[i])

        
        q=deque([(endWord,1)])
        visit=([endWord])
        while q:
            cand,count=q.popleft()

            for nei in adj[cand]:
                if nei == beginWord:
                    return count+1

                if nei not in visit:
                    q.append((nei,count+1))
        
        return 0



        

