class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        n, m = len(grid), len(grid[0])
        visited = set()
        
        def dfs(start):
            stack1 = [start]
            visited.add(start)
            while stack1:
                curr = stack1.pop()
                x, y = curr[0], curr[1]
                for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < n and 0 <= ny < m and (nx, ny) not in visited and grid[nx][ny] == '1':
                        visited.add((nx, ny))
                        stack1.append((nx, ny))

        comp = 0
        for i in range(n):
            for j in range(m):
                if grid[i][j] == '1' and (i, j) not in visited:
                    dfs((i, j))
                    comp += 1
        return comp