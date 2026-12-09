class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = []

        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][0]:
                stackT, stackInd = stack.pop()
                res[stackInd] = i - stackInd
            stack.append([t, i])
        
        return res


'''
input   [30,38,30,36,35,40,28]
stack   [[40, 5],[28,6]]
output  [ 1, 4, 1, 2, 1, 0, 0]
1.add 40
2.check
If yes, pop() and record
If not, continue
'''