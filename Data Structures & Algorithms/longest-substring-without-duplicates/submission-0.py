class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r = 0, 0
        c = set()
        maxLength = 0

        while r < len(s):
            if s[r] not in c:
                c.add(s[r])
                length = r - l + 1
                r += 1
            else:
                while s[l] != s[r]:
                    c.remove(s[l])
                    l += 1
                l += 1
                length = r - l + 1
                r += 1
            
            maxLength = max(maxLength, length)
        
        return maxLength
'''
abcdeacceccepoiujkl
abcde
 bcdea
   deac
       c
       ce
        ec
          c
          cepoiujkl

We use l, r
r keeps += 1.
If a duplicate is found (a in this example),
l = index 1 after 'a'
Therefore, result = s[l:r + 1]


'''