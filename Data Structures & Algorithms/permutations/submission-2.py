class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        re=[]
        re1=[]
        used=[False]*len(nums)
        if len(nums)==0:
            return []
        def backtrack(n,nums):
            for i in range(len(nums)):
                if used[i]:
                    continue
                re.append(nums[i])
                used[i]=True
                if n==len(nums):
                    re1.append(re.copy())
                    re.pop()
                    used[i]=False
                    return
                else:
                    backtrack(n+1,nums)
                    re.pop()
                    used[i]=False
        backtrack(1,nums)
        return re1


        