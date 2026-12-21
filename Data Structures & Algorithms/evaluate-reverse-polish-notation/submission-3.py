class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        stack = []
        operators = {
            "+": lambda x, y: x + y,
            "-": lambda x, y: x - y,
            "*": lambda x, y: x * y,
            "/": lambda x, y: abs(x) // abs(y) * (1 if x * y >= 0 else -1)
        }

        for t in tokens:
            if t not in operators.keys():
                stack.append(int(t))
                continue
            y = stack.pop()
            x = stack.pop()
            result = operators[t](x, y)
            stack.append(result)

        return stack[0]