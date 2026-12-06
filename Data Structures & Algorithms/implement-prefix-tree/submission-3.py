class Node:

    def __init__(self):
        self.mp=[None for _ in range(26)]
        self.eow=False

class PrefixTree:

    def __init__(self):
        self.node=Node()    

    def insert(self, word: str) -> None:
        curr=self.node
        for i in word:
            index=ord(i)-ord('a')
            if curr.mp[index] == None:
                curr.mp[index]=Node()

            curr=curr.mp[index]
        
        curr.eow=True


    def search(self, word: str) -> bool:
        curr=self.node
        for i in word:
            index=ord(i)-ord('a')
            if curr.mp[index]:
                curr=curr.mp[index]
            else:
                return False
         
        return curr.eow
        

    def startsWith(self, prefix: str) -> bool:
        curr=self.node
        for i in prefix:
            index=ord(i)-ord('a')
            if curr.mp[index]:
                curr=curr.mp[index]
            else:
                return False
        
        return True
