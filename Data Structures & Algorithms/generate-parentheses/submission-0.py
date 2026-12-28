class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
           
        res = []
        subarray = []   # guarda os caracteres da string em construção

        def dfs(open_count: int, close_count: int):
            if len(subarray) == 2 * n:
                res.append("".join(subarray))   # lista de chars vira string
                return

            if open_count < n:
                subarray.append("(")
                dfs(open_count + 1, close_count)
                subarray.pop()

            if close_count < open_count:
                subarray.append(")")
                dfs(open_count, close_count + 1)
                subarray.pop()

        dfs(0, 0)
        return res