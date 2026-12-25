class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        sort = []
        addedNewinterval = False
        for start, end in intervals:
            if start>= newInterval[0] and not addedNewinterval:
                sort.append(newInterval)
                addedNewinterval = True
            sort.append([start, end])
        if not addedNewinterval:
            sort.append(newInterval)
        
        res = [sort[0]]
        for start, end in sort[1:]:
            lastEnd = res[-1][1]
            if start <= lastEnd:
                res[-1][1] = max(lastEnd, end)
            else:
                res.append([start, end])
        return res
