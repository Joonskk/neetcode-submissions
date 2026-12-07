class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        nums.sort()
        # [-4, -1, -1, 0, 1, 2]
        for n in range(len(nums)):
            l, r = n + 1, len(nums) - 1

            while l < r:
                curSum = nums[n] + nums[l] + nums[r]
                
                if curSum > 0:
                    r -= 1
                elif curSum < 0:
                    l += 1
                else:
                    if [nums[n], nums[l],nums[r]] not in result:
                        result.append([nums[n], nums[l],nums[r]])
                    l += 1
        return result

