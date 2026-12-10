class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        k = len(nums) - k

        def quickSelect(l, r):
            pivot, p = nums[r], l
            
            for i in range(r - l):
                if nums[l + i] <= pivot:
                    nums[l + i], nums[p] = nums[p], nums[l + i]
                    p += 1
            nums[r], nums[p] = nums[p], nums[r]

            if p > k:
                return quickSelect(l, p - 1)
            elif p < k:
                return quickSelect(p + 1, r)
            else:
                return nums[p]

        return quickSelect(0, len(nums) - 1)

'''
         p         l
[2,1,2,0,3,6,5,4,7,5]
       p l
[2,3,1,4,5]
'''