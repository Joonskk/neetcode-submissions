class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        count = defaultdict(int)

        for num in nums:
            count[num] = count.get(num, 0) + 1

        res = sorted(count, key=count.get, reverse=True)

        return res[:k]