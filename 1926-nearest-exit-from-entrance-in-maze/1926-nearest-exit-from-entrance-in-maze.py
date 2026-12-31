class Solution:
    def nearestExit(self, maze, entrance):
        m,n=len(maze),len(maze[0]); seen={tuple(entrance)}; level=[tuple(entrance)]; dist=0
        while level:
            dist+=1; nxt=[]
            for x,y in level:
                for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
                    a,b=x+dx,y+dy
                    if 0<=a<m and 0<=b<n and maze[a][b]=='.' and (a,b) not in seen:
                        if a in (0,m-1) or b in (0,n-1): return dist
                        seen.add((a,b)); nxt.append((a,b))
            level=nxt
        return -1