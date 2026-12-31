
from collections import deque

class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        n = len(grid)

        if grid[0][0] == 1 or grid[n-1][n-1] == 1:
            return -1

        dist = [[0] * n for i in range(n)]

        directions = [
            (-1, -1), (-1, 0), (-1, 1),
            (0, -1),           (0, 1),
            (1, -1),  (1, 0),  (1, 1)
        ]

        queue = deque()
        queue.append((0, 0))
        dist[0][0] = 1

        while queue:
            row, col = queue.popleft()

            if row == n-1 and col == n-1:
                return dist[row][col]

            for dr, dc in directions:
                nr = row + dr
                nc = col + dc

                if (0 <= nr < n and
                    0 <= nc < n and
                    grid[nr][nc] == 0 and
                    dist[nr][nc] == 0):

                    dist[nr][nc] = dist[row][col] + 1
                    queue.append((nr, nc))

        return -1
