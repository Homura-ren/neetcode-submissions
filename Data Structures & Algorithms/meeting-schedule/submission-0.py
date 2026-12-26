"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key = lambda x: x.start)
        meeting = []
        for interval in intervals:
            if not meeting:
                meeting.append([interval.start, interval.end])
                continue
            lastEnd = meeting[-1][1]
            start, end = interval.start, interval.end
            if start < lastEnd:
                return False
            else:
                meeting.append([start, end])
        return True


