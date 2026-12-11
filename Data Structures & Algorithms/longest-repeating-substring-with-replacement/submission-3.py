class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        chars = defaultdict(int)
        l = 0
        maxf = 0
        res = 0
        for r in range(len(s)):
            chars[s[r]] = 1 + chars.get(s[r], 0)
            maxf = max(maxf, chars[s[r]])
            while (r - l + 1) - maxf > k:
                chars[s[l]] -= 1
                l += 1
            res = max((r - l + 1), maxf)
                
        return res

'''
AABBAAACACCCCCCA    k = 2
       l
               r

A:2
B:0
C:7
most = A
if (r - l + 1) - dict[most] > k, l += 1 and dict[l] -= 1
else: r += 1
'''