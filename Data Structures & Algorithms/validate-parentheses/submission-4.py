from collections import deque

class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) <= 1:
            return False
        key_map = {
            ')': '(',
            '}': '{',
            ']': '['
        }
        queue = deque()

        for ch in s:
            if ch in key_map.values():
                queue.append(ch)
                continue
            if ch in key_map.keys() and queue and key_map[ch] == queue[-1]:
                queue.pop()
                continue
            return False
            

        return len(queue) == 0