class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        if obstacleGrid[0][0]==1:
            return 0
        n,m = len(obstacleGrid[0]), len(obstacleGrid)
        dp= [[0]*n for i in range (m) ]
        dp[0][0]=1
        for i in range (1, n):
            if obstacleGrid[0][i]!=1:
                dp[0][i]=dp[0][i-1]
        for i in range(1, m):
            if obstacleGrid[i][0]!=1:
                dp[i][0]=dp[i-1][0]
           
        for i in range (1,m):
            for j in range (1,n):
                if obstacleGrid[i][j]!=1:
                    dp[i][j]=dp[i-1][j]+dp[i][j-1]
        return dp[m-1][n-1]