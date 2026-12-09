class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        zeroRow = set()
        zeroCol = set()
        for row in range(len(matrix)):
            for col in range(len(matrix[0])):
                if matrix[row][col] == 0:
                    zeroRow.add(row)
                    zeroCol.add(col)
        for row in zeroRow:
            for i in range(len(matrix[0])):
                matrix[row][i] = 0
        for col in zeroCol:
            for i in range(len(matrix)):
                matrix[i][col] = 0
        