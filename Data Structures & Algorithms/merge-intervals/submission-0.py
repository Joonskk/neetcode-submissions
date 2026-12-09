class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda i : i[0])
        res = [intervals[0]]
        
        for start, end in intervals[1:]:
            lastEnd = res[-1][1]

            if start <= lastEnd:
                res[-1][1] = max(lastEnd, end)
            else:
                res.append([start, end])
    
        return res

'''
If first[1] > second[0] and first[0] < second[1],
                     
[[1,2],[3,4],[4,5],[6,9],[8,9]]
[[1,2],[3,5],[6,9]]
'''