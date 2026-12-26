"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key = lambda x: x.start)
        rooms = 1
        maxRooms = 1
        for i in range(1, len(intervals)):
            in1 = intervals[i-1]
            in2 = intervals[i]
            if in1.end >= in2.start:
                rooms += 1
            else:
                rooms -= 1
            maxRooms = max(rooms, maxRooms)
        return maxRooms
            
