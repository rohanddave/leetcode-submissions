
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
        visited = set()

        def get_count(i, j): 
            q = collections.deque([(i, j)])
            visited.add((i, j))
            count = 0

            while q: 
                r, c = q.popleft() 
                count += 1

                for nei_r, nei_c in row[r]:
                    if (nei_r, nei_c) not in visited:
                        q.append((nei_r, nei_c))
                        visited.add((nei_r, nei_c))
                
                for nei_r, nei_c in col[c]:
                    if (nei_r, nei_c) not in visited:
                        q.append((nei_r, nei_c))
                        visited.add((nei_r, nei_c))
            return count

        for i in range(m): 
            for j in range(n):
                if grid[i][j] == 1 and (i, j) not in visited: 
                    count = get_count(i, j)
                    if count > 1:
                        res += count
        

        return res
