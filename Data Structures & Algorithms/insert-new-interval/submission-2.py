class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        if len(intervals) == 0:
            return [newInterval]
        sort = []
        for start, end in intervals:
            if start>= newInterval[0]:
                sort.append(newInterval)
            sort.append([start, end])
        
        res = [sort[0]]
        for start, end in sort[1:]:
            lastEnd = res[-1][1]
            if start <= lastEnd:
                res[-1][1] = max(lastEnd, end)
            else:
                res.append([start, end])
        return res
