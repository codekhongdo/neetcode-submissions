class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        window=set()
        prev=0
        if len(nums)==0 or len(nums)==1:
            return False
        window.add(nums[prev])
        point=1
        while point < len(nums):
            while point-prev<=k:
                if point >=len(nums):
                    break
                if nums[point] in window:
                    return True
                window.add(nums[point])
                point+=1
            window.remove(nums[prev])
            prev+=1
        return False
            
                