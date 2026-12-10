class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        m,n = len(grid), len(grid[0])
        for i in range(1,n):
            grid[0][i]=grid[0][i]+grid[0][i-1]
        for j in range(1,m):
            grid[j][0]=grid[j-1][0]+grid[j][0]
        for i in range(1,m):
            for j in range(1,n):
                grid[i][j]=min(grid[i][j]+grid[i-1][j],grid[i][j]+grid[i][j-1] )
        return(grid[m-1][n-1])
        