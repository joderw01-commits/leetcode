class Solution(object):
    def insert(self, intervals, newInterval):
        """
        :type intervals: List[List[int]]
        :type newInterval: List[int]
        :rtype: List[List[int]]
        """
        intervals.append(newInterval)
        intervals.sort()
        res = []
        s1 = intervals[0][0]
        e1= intervals[0][1]
        for i in range(1,len(intervals)):
            s2 = intervals[i][0]
            e2 = intervals[i][1]
            if e1>=s2:
                e1 = max(e1,e2)
                continue
            res.append([s1,e1])
            s1=s2
            e1=e2
        res.append([s1,e1])
        return res
        