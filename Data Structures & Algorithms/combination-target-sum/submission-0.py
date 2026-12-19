class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        re=[]
        save=[]
        def backtrack(target,n):
            if target ==0:
                re.append(save.copy())
                return
            elif target<0:
                return
            elif n==len(nums):
                return
            save.append(nums[n])
            backtrack(target-nums[n],n)
            save.pop()
            backtrack(target,n+1)
        backtrack(target,0)
        return re