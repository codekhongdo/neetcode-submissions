class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        dollar={5:0,10:0}
        for i in bills:
            if i ==5 or i==10:
                dollar[i]+=1
            change_amount=i-5
            if change_amount==0:
                continue
            while change_amount>0:
                if change_amount >= 10 and dollar[10] > 0:
                    dollar[10] -= 1
                    change_amount -= 10
                elif dollar[5] > 0:
                    dollar[5] -= 1
                    change_amount -= 5
                else:
                    return False
        return True
                
            
        




        