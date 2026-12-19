from collections import deque
class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        mapchar={}
        mapchar['2']=["a","b","c"]
        mapchar['3']=["d","e","f"]
        mapchar['4']=["g","h","i"]
        mapchar['5']=["j","k","l"]
        mapchar['6']=["m","n","o"]
        mapchar['7']=["p","q","r","s"]
        mapchar['8']=["t","u","v"]
        mapchar['9']=["w","x","y","z"]
        x=deque()
        temp=[x]
        sol=[]

        for i in range(len(digits)-1,-1,-1):
            newtemp=[]
            for subset in temp:
                for char in mapchar[digits[i]]:
                    y=subset.copy()
                    y.appendleft(char)
                    newtemp.append(y)
            
            temp.clear()
            temp=newtemp.copy()
        
        for i in range(len(temp)):
            temp[i]="".join(temp[i])

        return temp
