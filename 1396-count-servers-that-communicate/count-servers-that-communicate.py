
class Solution:
    def countServers(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        row = [[] for _ in range(m)]
        col = [[] for _ in range(n)]

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1: 
                    row[i].append((i, j))
                    col[j].append((i, j))
        
        res = 0

        for i in range(m): 
            for j in range(n):
                if grid[i][j] == 1 and (len(row[i]) > 1 or len(col[j]) > 1):
                    res += 1

        return res
