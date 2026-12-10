class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        def distanceSq(points):
            return points[0] ** 2 + points[1] ** 2
        
        def quickSort(l, r):
            pivot, p = distanceSq(points[r]), l
            for i in range(l, r):
                if distanceSq(points[i]) <= pivot:
                    points[p], points[i] = points[i], points[p]
                    p += 1
            points[r], points[p] = points[p], points[r]
            
            return p

        L, R = 0, len(points) - 1
        pivot = len(points)
        
        while pivot != k:
            pivot = quickSort(L, R)
            if pivot < k:
                L = pivot + 1
            else:
                R = pivot - 1
                
        return points[:k]

'''
[[0,2],[2,0],[2,2],[1,2],[3,2]]
 L             p   R
[2,1,2,4,5,5,6,8,7,6]
           k
'''