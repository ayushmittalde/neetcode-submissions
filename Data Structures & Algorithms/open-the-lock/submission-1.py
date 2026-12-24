from collections import deque
class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        stack=deque([('0000',0)])
        dead=set(deadends)

        if '0000' in dead:
            return -1
        dead.add('0000')
        

        def rotat(y:str,count:int):

            for i in range(4):
                cand=int(y[i])
                candinc=(cand+1)%10
                canddic=(cand-1+10)%10

                if (y[:i]+str(candinc)+y[i+1:]) not in dead:
                    stack.append((y[:i]+str(candinc)+y[i+1:],count))
                    dead.add(y[:i]+str(candinc)+y[i+1:])
                
                if (y[:i]+str(canddic)+y[i+1:]) not in dead:
                    stack.append((y[:i]+str(canddic)+y[i+1:],count))
                    dead.add(y[:i]+str(canddic)+y[i+1:])

        while stack:
            cand,count=stack.popleft()
            if cand == target:
                return count

            rotat(cand,count+1)

        return -1