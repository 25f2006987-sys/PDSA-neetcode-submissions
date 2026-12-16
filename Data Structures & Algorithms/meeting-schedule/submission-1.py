"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        L=[]
        for i in intervals:
            L.append((i.start,i.end))
        L.sort(key=lambda x:(x[0],x[1]) )
        for i in range(len(L)-1):
            if L[i][1] > L[i+1][0]:
                return False
        return True