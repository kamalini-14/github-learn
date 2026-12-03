class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        n=len(matrix)
        dp=[[0]*n for i in range(n)]
        dp[0]=matrix[0][:]
        for i in range(1,n):
            for j in range(n):
                up=dp[i-1][j]
                if j>0:
                    l=dp[i-1][j-1]
                else:
                    l=float('inf')
                if j<(n-1):
                    r=dp[i-1][j+1]
                else:
                    r=float('inf')
                dp[i][j]=matrix[i][j]+min(up,l,r)
        return min(dp[n-1])