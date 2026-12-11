class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        parentheses = {')' : '(', '}' : '{', ']' : '['}
        for c in s:
            if c in parentheses:
                if stack and stack.pop() == parentheses[c]:
                    continue
                else:
                    return False
            else:
                stack.append(c)
        return True if not stack else False