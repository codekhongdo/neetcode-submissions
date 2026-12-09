class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for i in (matrix):
            left=0
            right=len(i)-1
            if target>i[right]:
                continue
            while left<=right:
                mid =(left+right)//2
                if i[mid]==target:
                    return True
                elif i[mid]>target:
                    right=mid-1
                else:
                    left=mid+1
        return False