class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        
        count=0
        temp=[]
        sol=[]
        def choose(num:int)->None:
            nonlocal count

            if count ==k:
                sol.append(temp.copy())
                return
            elif num>n:
                return
            
            temp.append(num)
            count+=1
            choose(num+1)
            temp.pop()
            count-=1
            choose(num+1)

            return 

        choose(1)

        return sol