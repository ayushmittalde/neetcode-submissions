class Node :

    def __init__(self):
        self.mp={}
        self.eow=False

class WordDictionary:

    def __init__(self):
        self.node=Node()

    def addWord(self, word: str) -> None:
        curr=self.node
        for c in word :
            if c not in curr.mp:
                curr.mp[c]=Node()
            curr=curr.mp[c]
        
        curr.eow=True

    def findeow (self,node,word):
        curr=node
        for i in range(len(word)) :
            c=word[i]
            if c in curr.mp:
                curr=curr.mp[c]
            elif c == '.':
                temp=word[i+1:]
                for x in curr.mp.values():
                    if self.findeow(x,temp):
                        return True

                return False
            else:
                return False  
        
        return curr.eow

    def search(self, word: str) -> bool:

        return self.findeow(self.node,word)