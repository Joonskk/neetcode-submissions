class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        res = 1001

        while l <= r:
            if nums[l] < nums[r]:
                res = min(res, nums[l])
                break

            m = (l + r) // 2
            res = min(res, nums[m])
            if nums[m] >= nums[r]:
                # look for right
                l = m + 1
            else:
                # look for left
                r = m - 1

        return res
'''
[6,7,1,2,3,4,5]
 l     m     r

If nums[l] < nums[r]: return nums[l]
1. If m is greater than nums[r], that means it belongs to the left sorted list.
2. If m is less than nums[r], that means it belongs to the right sorted list.


1. search for right
2. search for left

'''