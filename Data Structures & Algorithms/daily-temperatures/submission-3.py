class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        res = [0] * len(temperatures)

        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][0]:
                res[stack[-1][1]] = i - stack[-1][1]
                stack.pop()
                
            stack.append([t, i])

        return res

'''
[30,38,30,36,35,40,28]
[[40,5],[28,6]]
[ 1, 4, 1, 2, 1, 0, 0]

1.Check
2.Update
3.Add
'''