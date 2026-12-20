class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        maps={}

        for i in range(len(order)):
            maps[order[i]]=i
        

        for i in range(1,len(words)):
            word1=words[i-1]
            word2=words[i]

            x=0

            while x<len(word1) :
                if x==len(word2):
                    return False

                if maps[word1[x]]> maps[word2[x]]:
                    return False
                elif maps[word1[x]]< maps[word2[x]]:
                    break
                x+=1
        
        return True