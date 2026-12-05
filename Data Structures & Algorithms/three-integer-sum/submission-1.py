class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []

        for i, a in enumerate(nums):

            l, r = i + 1, len(nums) - 1

            # [-4, -1, -1, 0, 1, 2, 5]
            while l < r:
                threeSum = a + nums[l] + nums[r]
                if threeSum > 0:
                    r -= 1
                elif threeSum < 0:
                    l += 1
                else:
                    if [a, nums[l], nums[r]] not in result:
                        result.append([a, nums[l], nums[r]])
                    l += 1
            
        return result