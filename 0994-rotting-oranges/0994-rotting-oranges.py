class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        m,n =len(grid),len(grid[0])
        dist =[[-1]*n for _ in range(m)]
        queue =deque()
        fress =0


        for i in range(m):
            for j in range(n):
                if grid[i][j]==2:
                    queue.append((i,j))
                elif grid[i][j]==1:
                    fress +=1
        minuts =0
        directions =[(-1,0),(1,0),(0,-1),(0,1)]
        while queue and fress>0:
            for i in range(len(queue)):
                r,c=queue.popleft()
                for dr,dc in directions:
                    nr =r +dr
                    nc =c +dc
                    if 0<=nr<m and 0<=nc<n and grid[nr][nc]==1:
                        grid[nr][nc]=2
                        fress -=1
                        queue.append((nr,nc))
            minuts +=1
        return minuts if fress==0 else -1


        