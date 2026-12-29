class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        map_ = {
            "1": [],
            "2": ["a", "b", "c"],
            "3": ["d", "e", "f"],
            "4": ["g", "h", "i"],
            "5": ["j", "k", "l"],
            "6": ["m", "n", "o"],
            "7": ["p", "q", "r", "s"],
            "8": ["t", "u", "v"],
            "9": ["w", "x", "y", "z"]
        }

        res = []
        sub_array = []

        def dfs(i: int, sub_array: List[str]) -> None:

            if len(sub_array) == len(digits) and digits:
                res.append("".join(sub_array))
                return
            if i >= len(digits):
                return
            
            for ch in map_[digits[i]]:
                sub_array.append(ch)
                dfs(i + 1, sub_array)
                sub_array.pop()
                dfs(i + 1, sub_array)

            return
        dfs(0, sub_array)
        return res


        # 1. For each digit, combine the avaiable letters in pairs of lenght n, being n the lenght of digits