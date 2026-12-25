class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []
        for i, interval in enumerate(intervals):
            #full overlap
            if newInterval[0] <= interval[1] and newInterval[1] >= interval[0]:
                newInterval = [
                    min(newInterval[0], interval[0]),
                    max(newInterval[1], interval[1]),
                ]
            #newInterval greater than interval
            elif newInterval[0] > interval[1]:
                res.append(interval)
            #newInterval less than interval
            else:
                res.append(newInterval)
                return res + intervals[i:]

        res.append(newInterval)
        return res