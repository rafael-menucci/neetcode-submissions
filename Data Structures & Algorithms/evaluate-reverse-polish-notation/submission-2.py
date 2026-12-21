class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        stack = []
        operators = {
            "+": lambda x, y: x + y,
            "-": lambda x, y: x - y,
            "*": lambda x, y: x * y,
            "/": lambda x, y: x / y,
        }

        for t in tokens:
            if t not in operators.keys():
                stack.append(t)
                continue
            y = stack.pop()
            x = stack.pop()
            result = operators[t](int(x), int(y))
            stack.append(result)

        return int(stack[0])
