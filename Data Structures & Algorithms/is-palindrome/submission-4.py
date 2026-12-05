class Solution:
    def isPalindrome(self, s: str) -> bool:
        newStr = ""
        for char in s:
            if (char >= 'A' and char <= 'Z') or (char >= 'a' and char <= 'z') or (char >= '0' and char <= '9'):
                newStr += char.lower()

        length = len(newStr)
        if length % 2 == 1:
            for i in range(1, length // 2 + 1):
                if newStr[length // 2 - i] != newStr[length // 2 + i]:
                    return False
        else:
            if length == 2:
                if newStr[0] != newStr[1]:
                    return False;
            for i in range(0, length // 2):
                if newStr[length // 2 - i - 1] != newStr[length // 2 + i]:
                    return False;
        return True
