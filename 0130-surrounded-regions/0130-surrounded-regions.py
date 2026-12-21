class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        from collections import deque
        q=deque()
        m=len(board)
        n=len(board[0])
        #mar=[[0]*m for i in range(n)]
        for _ in range(n):
            if board[0][_]=='O':
                q.append((0,_))
            if board[m-1][_]=='O':
                q.append((m-1,_))
        for _ in range(m):
            if board[_][0]=='O':
                q.append((_,0))
            if board[_][n-1]=='O':
                q.append((_,n-1))

         
        d=[(0,1),(1,0),(-1,0),(-0,-1)]
        v=[[0]*n for _ in range(m)]
        while q:
            a,k=q.popleft()
            board[a][k]='1'
            for i,j in d:
                x=i+a
                y=j+k
                if x<0 or y<0 or x>=m or y>=n or v[x][y]==1:
                    continue
                if board[x][y]=='X':
                    continue
                q.append((x,y))
                v[x][y]=1
        for i in range(m):
            for j in range(n):
                if board[i][j]=='1':
                    board[i][j]='O'
                    continue
                else:
                    board[i][j]='X'