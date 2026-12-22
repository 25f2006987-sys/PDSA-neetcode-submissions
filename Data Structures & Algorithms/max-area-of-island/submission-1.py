class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        parent = {}
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    parent[(i, j)] = (i, j)
        
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        
        def union(x, y):
            rx, ry = find(x), find(y)
            if rx != ry:
                parent[rx] = ry

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    if i > 0 and grid[i-1][j] == 1:
                        union((i, j), (i-1, j))
                    if j > 0 and grid[i][j-1] == 1:
                        union((i, j), (i, j-1))
                    
        if not parent:
            return 0
            
        maxd = {}
        for cell in parent:
            root = find(cell)
            maxd[root] = maxd.get(root, 0) + 1
            
        return max(maxd.values())