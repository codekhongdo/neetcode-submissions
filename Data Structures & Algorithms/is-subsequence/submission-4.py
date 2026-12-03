class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        start = 0  
        for p in s:
            cuoi = t.find(p, start)  
            if cuoi == -1:           
                return False
            start = cuoi + 1         
        return True