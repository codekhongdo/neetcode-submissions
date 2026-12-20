class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        re=[]
        save=[]
        candidates.sort()
        def backtrack(target,i,candidates):
            if target==0:
                re.append(save.copy())
                return
            elif target<0:
                return
            elif i==len(candidates):
                return
            save.append(candidates[i])
            backtrack(target-candidates[i],i+1,candidates)
            save.pop()
            while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
                  i += 1
            backtrack(target,i+1,candidates)
        backtrack(target,0,candidates)
        return re