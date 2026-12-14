class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        money={5:0,10:0,20:0}
        for i in bills:
            change=i-5

            if change >= 10:
                cand=change//10
                if cand<=money[10]:
                    change=change-cand*10
                    money[10]=money[10]-cand

            if change >= 5 :
                cand=change//5
                if cand<=money[5]:
                    change=change-cand*5
                    money[5]=money[5]-cand
            
            money[i]+=1
            if change !=0:
                return False
        return True