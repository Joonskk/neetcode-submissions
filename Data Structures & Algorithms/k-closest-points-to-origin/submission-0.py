class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances = []
        res = []

        def getDistance(point: List[int]) -> float:
            return math.sqrt(point[0] ** 2 + point[1] ** 2)

        for point in points:
            distance = getDistance(point)
            distances.append([point, distance]) # [[0, 2], 2]
        
        distances.sort(key = lambda x : x[1])

        for i in range(k):
            res.append(distances[i][0])

        return res