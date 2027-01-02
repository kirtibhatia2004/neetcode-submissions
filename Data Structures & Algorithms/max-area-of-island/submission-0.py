class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        row = len(grid)
        col = len(grid[0])

        def dfs(r,c):
            if r<0 or c<0 or r>= row or c>= col:
                return 0
            if grid[r][c] == 0:
                return 0
            grid[r][c] = 0
            area = 1
            area += dfs(r+1,c)
            area+= dfs(r-1,c)
            area += dfs(r,c+1)
            area += dfs(r,c-1)
            return area
        maximum = 0
        for r in range(row):
            for c in range(col):
                if grid[r][c] ==1:
                    area = dfs(r,c)
                    maximum = max(area,maximum)
        return maximum