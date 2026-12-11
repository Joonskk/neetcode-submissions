class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1

        while l <= r:
            m = (l + r) // 2
            if nums[l] <= nums[r]:
                return nums[l]
            
            if nums[m] <= nums[r]:
                r = m
            else:
                if l == m:
                    return min(nums[l], nums[r])
                l = m

'''
3456012
l  m  r
   l  r
5601234
l  m  r
l  r
0123456
l  m  r
return 0
10
lr
0

'''