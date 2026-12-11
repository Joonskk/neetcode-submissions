class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        nums.sort()
        for index, num in enumerate(nums):
            if num != index:
                return index
        return len(nums)