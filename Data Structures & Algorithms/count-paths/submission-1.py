class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        if m==1 and n==1:
            return 1
        row=n*[0]
        grid=[n*[0] for _ in range(m)]
        print (grid)
        for i in range(1,m):
            grid[i][0]=1
        for k in range(1,n):
            grid[0][k]=1
        print (grid)
        for i in range(1,m):
            for k in range(1,n):
                grid[i][k]= grid[i-1][k]+grid[i][k-1]
        return grid[m-1][n-1]

