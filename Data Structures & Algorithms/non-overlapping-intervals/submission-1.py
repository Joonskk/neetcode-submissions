class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        res = 0
        intervals.sort(key = lambda x : (x[0], x[1]))
        for i in range(len(intervals) - 1):
            currE = intervals[i]
            nextE = intervals[i + 1]
            if currE[1] > nextE[0]:
                res += 1
                intervals[i + 1] = currE if currE[1] < nextE[1] else nextE

        return res

'''
[[-52,31],[-73,-26],[82,97],[-65,-11],[-62,-49],[95,99],[58,95],[-31,49],[66,98],[-63,2],[30,47],[-40,-26]]

[[-73,-26],[-65,-11],[-63,2],[-62,-49],[-52,31],[-40,-26],[-31,49],[30,47],[58,95],[66,98],[82,97],[95,99]]


res = 1

1.Sort with first element.
2.Compare prev[1] and curr[0].
If prev[1] > curr[0], 
    add 1 to result.
    curr = [min([0][0]),max[1][1]]
'''