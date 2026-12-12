class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        count = defaultdict(int)

        for num in nums:
            count[num] = count.get(num, 0) + 1

        count = dict(sorted(count.items(), key = lambda x : x[1], reverse=True))

        return list(count.keys())[:k]