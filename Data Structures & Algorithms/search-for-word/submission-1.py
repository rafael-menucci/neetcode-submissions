class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, columns = len(board), len(board[0])
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        
        def dfs(row: int, col: int, index: int) -> bool:

            if index == len(word):
                return True

            if row >= rows or row < 0 or col >= columns or col < 0:
                return False
            
            if board[row][col] != word[index]:
                return False

            temp = board[row][col]
            board[row][col] = "#"

            for dr, dc in directions:
                if dfs(row + dr, col + dc, index + 1):
                    board[row][col] = temp
                    return True

            board[row][col] = temp
            return False

        for i in range(rows):
            for j in range(columns):
                if board[i][j] == word[0]:
                    if dfs(i, j, 0):
                        return True
        return False
