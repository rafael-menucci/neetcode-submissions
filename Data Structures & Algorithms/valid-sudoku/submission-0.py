from collections import defaultdict

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        rows = defaultdict(set)
        columns = defaultdict(set)
        boxes = defaultdict(set)
        box_validators = [
            lambda i, j: i < 3 and j < 3,
            lambda i, j: i < 3 and 3 <= j < 6,
            lambda i, j: i < 3 and 6 <= j < 9,
            lambda i, j: 3 <= i < 6 and j < 3,
            lambda i, j: 3 <= i < 6 and 3 <= j < 6,
            lambda i, j: 3 <= i < 6 and 6 <= j < 9,
            lambda i, j: 6 <= i < 9 and j < 3,
            lambda i, j: 6 <= i < 9 and 3 <= j < 6,
            lambda i, j: 6 <= i < 9 and 6 <= j < 9,
        ]

        i_box = 0

        for i, n in enumerate(board):
            for j, m in enumerate(n):
                if m in rows[i]:
                    return False
                if m in columns[j]:
                    return False
                for i_b, box_val in enumerate(box_validators):
                    if box_val(i, j):
                        i_box = i_b
                if m in boxes[i_box]:
                    return False
                if m == '.':
                    continue
                rows[i].add(m)
                columns[j].add(m)
                boxes[i_box].add(m)
        return True