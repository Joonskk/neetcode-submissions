class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if sorted(s) == sorted(t):
            return True
        
        return False

'''
sort the s and t.
check if equals.

O(1) time and O(1) space
'''