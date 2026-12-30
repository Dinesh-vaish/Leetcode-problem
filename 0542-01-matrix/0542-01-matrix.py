class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        m,n =len(mat),len(mat[0])
        dist =[[-1]*n for _ in range(m)]
        queue =deque()
        for i in range(m):
            for j in range(n):
                if mat[i][j]==0:
                    dist[i][j]=0
                    queue.append((i,j))
        directions =[(-1,0),(0,-1),(0,1),(1,0)]
        while queue:
            r,c =queue.popleft()
            for dr,dc in directions:
                nr,nc =r+dr,c+dc
                if nr>=0 and nr<m and nc>=0 and nc<n and dist[nr][nc]==-1:
                    queue.append((nr,nc))
                    dist[nr][nc]=dist[r][c]+1
        return dist
        