class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        dp=[]
        re=[]
        stable=[False]*n
        a=k
        def combinations(n,k,start):
            for i in range(start,n+1):
                if stable[i-1]==True:
                    continue
                re.append(i)
                stable[i-1]=True
                if k==a:
                    dp.append(re.copy())
                    re.pop()
                    stable[i-1]=False
                else:
                    combinations(n,k+1,i)
                    re.pop()
                    stable[i-1]=False
                    
            return
        combinations(n,1,1)
        return dp