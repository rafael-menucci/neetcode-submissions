class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:

        res = []
        queens = []
        cols = set()
        diag1 = set()
        diag2 = set()

        def dfs(r: int) -> None:
        
            if r == n:
                res.append(["." * c + "Q" + "." * (n - c - 1) for c in queens])
                return
            
            for c in range(n):
                # Case when diag is already in use
                if c in cols or (r - c) in diag1 or (r + c) in diag2:
                    continue
                queens.append(c)
                cols.add(c)
                diag1.add(r - c)
                diag2.add(r + c)
                dfs(r + 1)
                queens.pop()
                cols.remove(c)
                diag1.remove(r - c)
                diag2.remove(r + c)
            return
        dfs(0)
        return res
