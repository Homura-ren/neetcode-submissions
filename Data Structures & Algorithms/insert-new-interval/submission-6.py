class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []
        for i, [start, end] in enumerate(intervals):
            # insert at beginning
            if newInterval[1] < start:
                res.append(newInterval)
                return res + intervals[i:]
            # append at end
            elif newInterval[0] > end:
                res.append(intervals[i])
            # overlaps
            else:
                newInterval = [
                    min(newInterval[0], start),
                    max(newInterval[1], end)
                ]
        res.append(newInterval)
        return res

