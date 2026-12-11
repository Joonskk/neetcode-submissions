class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        res = 0
        intervals.sort()
        for i in range(len(intervals) - 1):
            currE = intervals[i]
            nextE = intervals[i + 1]
            if currE[1] > nextE[0]:
                res += 1
                intervals[i + 1] = currE if currE[1] < nextE[1] else nextE

        return res