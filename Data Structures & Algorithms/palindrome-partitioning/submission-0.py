class Solution:
    def partition(self, s: str) -> List[List[str]]:

        res = []
        sub_array = []

        def dfs(index: int):

            # 1. Condição de parada
            if index == len(s):
                res.append(sub_array.copy())
                return

            # 2. Escolher o final da substring
            for end in range(index, len(s)):

                substring = s[index:end + 1]

                # 3. Verificar se é palíndromo
                if self.is_palindrome(substring):

                    # ESCOLHER
                    sub_array.append(substring)

                    # EXPLORAR
                    dfs(end + 1)

                    # DESFAZER
                    sub_array.pop()

        dfs(0)

        return res

    def is_palindrome(self, sub_str: str) -> bool:
        left, right = 0, len(sub_str) - 1

        while left < right:
            if sub_str[left] != sub_str[right]:
                return False
            left += 1
            right -= 1
        return True



# 1. Decision to include or not a char into substring
# 2. Condition if it is a palindrome substring or not
# 