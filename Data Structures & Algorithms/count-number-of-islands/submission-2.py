class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0

        rows, cols = len(grid), len(grid[0])
        visited = set()
        islands = 0

        def bfs(x, y):
            q = collections.deque()
            q.append((x, y))
            visited.add((x, y))

            while q:
                row, col = q.popleft()
                directions = [[1, 0], [0, 1], [-1, 0], [0, -1]]
                for dr in directions:
                    r = row + dr[0]
                    c = col + dr[1]
                    if (r in range(rows) and
                        c in range(cols) and
                        grid[r][c] == "1" and
                        (r, c) not in visited):
                        q.append((r, c))
                        visited.add((r, c))
                     

        for x in range(len(grid)):
            for y in range(len(grid[0])):
                if grid[x][y] == "1" and (x, y) not in visited:
                    bfs(x, y)
                    islands += 1

        return islands