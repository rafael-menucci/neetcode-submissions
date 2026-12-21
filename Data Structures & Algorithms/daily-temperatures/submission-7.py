class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        res = [0] * len(temperatures)
        stack: List[tuple[int, int]] = []

        for i, t in enumerate(temperatures):
            while self.exists_item_in_stack_and_last_temperature_is_lower_than_t(stack, t):
                stack_t, stack_i = stack.pop()
                res[stack_i] = i - stack_i
            stack.append((t, i))

        return res

    @staticmethod
    def exists_item_in_stack_and_last_temperature_is_lower_than_t(stack: List[tuple[int, int]], t: int):
        return stack and t > stack[-1][0]