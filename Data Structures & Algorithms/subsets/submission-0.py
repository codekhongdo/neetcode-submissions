class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        re = []
        n = len(nums)
        save = []

        def backtrack(i):
            if i == n:
                re.append(save.copy()) 
                return
            save.append(nums[i])
            backtrack(i + 1)
            save.pop()
            backtrack(i + 1)
        backtrack(0)
        return re