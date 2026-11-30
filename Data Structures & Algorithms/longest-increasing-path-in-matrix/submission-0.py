class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        
        visited = collections.defaultdict(int)
        m, n = len(matrix), len(matrix[0])
        def dfs(r, c, preval):
            if min(r, c) < 0 or r >= m or c >= n or matrix[r][c] <= preval:
                return 0
            if (r, c) in visited: return visited[(r, c)]
            # res  = 0
            res = (1 +  max(dfs(r - 1, c, matrix[r][c]), dfs(r + 1, c, matrix[r][c]), 
            dfs(r, c + 1, matrix[r][c]), dfs(r, c - 1, matrix[r][c])))
            visited[(r, c)] = res
            return res
        
        for r in range(m):
            for c in range(n):
                dfs(r, c, -1)
        return max(visited.values())