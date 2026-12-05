class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        arr = []
        cons = 1
        sortedNums = sorted(nums)
        # [2, 3, 4, 4, 5, 10, 11, 12, 13, 14, 15, 16, 16]

        if len(nums) == 0:
            return 0
        if len(nums) == 1:
            return 1

        for i in range(len(sortedNums) - 1):
            diff = sortedNums[i + 1] - sortedNums[i]
            if diff >= 2:
                arr.append(cons)
                cons = 1
            elif diff == 0:
                if i == len(sortedNums) - 2:
                    arr.append(cons)
                continue
            else:
                cons += 1
                if i == len(sortedNums) - 2:
                    arr.append(cons)

        return max(arr)