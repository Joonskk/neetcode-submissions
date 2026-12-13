class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1

        while l <= r:
            if nums[l] <= nums[r]:
                return nums[l]

            m = (l + r) // 2
            if nums[m] > nums[r]:
                if l == m:
                    return min(nums[l], nums[r])
                l = m
            else:
                r = m
    

'''
[3,4,5,6,1,2]
 l   m     r
     l m   r
       l m r
      lm r

'''