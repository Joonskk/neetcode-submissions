class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        result = []
        maximum = max(nums[:k])
        result.append(maximum)

        for i in range(1, len(nums) - k + 1):
            nextInt = nums[i + k - 1]
            previousInt = nums[i - 1]

            if previousInt == maximum:
                maximum = max(nums[i:i + k])
            if nextInt > maximum:
                maximum = nextInt

            result.append(maximum)
        
        return result