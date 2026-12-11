class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        p = 0
        longest = 0

        while p < len(nums):
            length = 1
            p += 1
            while p < len(nums) and nums[p] - nums[p - 1] <= 1:
                if nums[p] - nums[p - 1] == 0:
                    p += 1
                    continue
                length += 1
                p += 1
                
            longest = max(longest, length)
            if p == len(nums): break


        return longest

'''
[2,3,4,4,5,10,18,19,22]
                     p
'''