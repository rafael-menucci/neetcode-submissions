class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        cars = sorted(zip(position, speed), reverse=True)

        stack = []

        for p, s in cars:
            time = (target - p) / s

            if self.stack_is_not_empty_and_time_greater_than_previous_one(stack, time):
                stack.append(time)
        
        return len(stack)

    @staticmethod
    def stack_is_not_empty_and_time_greater_than_previous_one(stack: List[int], time: int) -> bool:
        return not stack or time > stack[-1]