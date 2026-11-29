class Solution:
    def countServers(self, n: int, logs: List[List[int]], x: int, queries: List[int]) -> List[int]:
        queries = [(q, idx) for idx, q in enumerate(queries)]
        logs.sort(key=lambda x: x[1])
        window_distinct_servers = collections.defaultdict(int)
        ans = [0] * len(queries) 

        l, r = 0, 0
        for time, idx in sorted(queries):
            start_time, end_time = time - x, time
            
            while r < len(logs) and logs[r][1] <= end_time:
                window_distinct_servers[logs[r][0]] += 1
                r += 1
            
            while l < len(logs) and logs[l][1] < start_time: 
                if logs[l][0] in window_distinct_servers:
                    window_distinct_servers[logs[l][0]] -= 1
                    if window_distinct_servers[logs[l][0]] == 0:
                        del window_distinct_servers[logs[l][0]]
                l += 1
            
            ans[idx] = n - len(window_distinct_servers)
        
        return ans

            
            

        