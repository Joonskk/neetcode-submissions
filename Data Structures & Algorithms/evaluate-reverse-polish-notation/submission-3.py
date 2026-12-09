class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = {'+', '-', '*', '/'}
        for t in tokens:
            if t not in operators:
                stack.append(int(t))
            else:
                right = stack.pop()
                left = stack.pop()
                
                match t:
                    case '+':
                        stack.append(left + right)
                    case '-':
                        stack.append(left - right)
                    case '*':
                        stack.append(left * right)
                    case '/':
                        if left / right > 0:
                            stack.append(math.floor(left / right))
                        else:
                            stack.append(math.ceil(left / right))
        return stack[0]
'''
stack = [10,6,-132]
right = -132
left  = 6
'''