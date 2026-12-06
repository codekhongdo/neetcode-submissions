class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result=[0]*len(temperatures)
        waiting=[]
        for day,temp in enumerate(temperatures):
            while waiting and temp>temperatures[waiting[-1]]:
                prev=waiting.pop()
                result[prev]=day-prev
            waiting.append(day)
        return result