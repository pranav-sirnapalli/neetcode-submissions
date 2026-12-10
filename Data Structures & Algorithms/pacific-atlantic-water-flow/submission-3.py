class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pacific = set()
        atlantic = set()
        rows, cols = len(heights), len(heights[0])

        def dfs(r, c, visited):
            if r < 0 or c < 0 or r >= rows or c >= cols or (r, c) in visited:
                return
            
            visited.add((r, c))

            if r + 1 < rows and heights[r+1][c] >= heights[r][c]:
                dfs(r+1, c, visited)
            
            if r - 1 >= 0 and heights[r-1][c] >= heights[r][c]:
                dfs(r-1, c, visited)

            if c + 1 < cols and heights[r][c+1] >= heights[r][c]:
                dfs(r, c + 1, visited)
            
            if c - 1 >= 0 and heights[r][c-1] >= heights[r][c]:
                dfs(r, c - 1, visited)

        for r in range(rows):
            dfs(r, 0, pacific)
            dfs(r, cols-1, atlantic)
    
        for c in range(cols):
            dfs(0, c, pacific)
            dfs(rows-1, c, atlantic)
        
        res = []
        for (r, c) in pacific & atlantic:
            res.append([r, c])
        return res