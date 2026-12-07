class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        nums.sort()
        
        for n in range(len(nums)):
            if n > 0 and nums[n] == nums[n - 1]:
                continue
                
            l, r = n + 1, len(nums) - 1

            while l < r:
                curSum = nums[n] + nums[l] + nums[r]
                
                if curSum > 0:
                    r -= 1
                elif curSum < 0:
                    l += 1
                else:
                    result.append([nums[n], nums[l],nums[r]])
                    l += 1
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1
        return result

