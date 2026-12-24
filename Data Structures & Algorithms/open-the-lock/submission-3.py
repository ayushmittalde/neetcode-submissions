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
                next_inc=y[:i]+str(candinc)+y[i+1:]
                next_dec=y[:i]+str(canddic)+y[i+1:]

                if next_inc not in dead:
                    stack.append((next_inc,count))
                    dead.add(next_inc)
                
                if next_dec not in dead:
                    stack.append((next_dec,count))
                    dead.add(next_dec)

        while stack:
            cand,count=stack.popleft()
            if cand == target:
                return count

            rotat(cand,count+1)

        return -1