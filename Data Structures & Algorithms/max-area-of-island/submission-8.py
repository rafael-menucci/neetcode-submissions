class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        max_area = 0
        current_area = 0
        
        def dfs(r: int, c: int) -> None:
            nonlocal current_area

            if r < 0 or c < 0 or r >= rows or c >= cols:
                return
            if grid[r][c] == 0:
                return
            
            grid[r][c] = 0
            for dx, dy in directions:
                dfs(r + dx, c + dy)
            current_area += 1
            return

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    dfs(r, c)
                    max_area = max(max_area, current_area)
                    current_area = 0
        
        return max_area
