class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows, cols = len(heights), len(heights[0])
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        def bfs(start: list[tuple[int, int]]) -> list[list[int]]:
            seen = set(start)
            q = deque(start)

            while q:
                r, c = q.popleft()
                for dx, dy in directions:
                    nr, nc = r + dx, c + dy
                    if (
                        0 <= nr < rows
                        and 0 <= nc < cols
                        and heights[nr][nc] >= heights[r][c]
                        and (nr, nc) not in seen
                    ):
                        seen.add((nr, nc))
                        q.append((nr, nc))

            return seen

        pacific = [(0, c) for c in range(cols)] + [(r, 0) for r in range(rows)]
        atlantic = [(rows - 1, c) for c in range(cols)] + [(r, cols - 1) for r in range(rows)]

        pacific_reachable = bfs(pacific)
        atlantic_rechable = bfs(atlantic)

        return list(pacific_reachable & atlantic_rechable)
