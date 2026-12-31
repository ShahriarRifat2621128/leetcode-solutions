class Solution:
    def orangesRotting(self, grid):
        m,n=len(grid),len(grid[0])
        level=[(i,j) for i in range(m) for j in range(n) if grid[i][j]==2]
        fresh=sum(row.count(1) for row in grid); mins=0
        while level and fresh:
            mins+=1; nxt=[]
            for x,y in level:
                for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
                    a,b=x+dx,y+dy
                    if 0<=a<m and 0<=b<n and grid[a][b]==1: grid[a][b]=2; fresh-=1; nxt.append((a,b))
            level=nxt
        return mins if not fresh else -1