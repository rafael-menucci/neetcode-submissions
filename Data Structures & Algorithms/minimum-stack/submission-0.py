from typing import Optional, List

class MinStack:

    def __init__(self):
        self.values: List[int] = []
        self._min: Optional[int] = None

    def push(self, val: int) -> None:
        self.values.append(val)
        if self._min is None:
            self._min = val
            return
        self._min = min(self._min, val)
        return

    def pop(self) -> None:
        last_val = self.values.pop()
        if last_val == self._min and self._min is not None and last_val not in self.values:
            new_min: Optional[int] = None
            for v in self.values:
                if new_min is None:
                    new_min = v
                    continue
                new_min = min(new_min, v)
            self._min = new_min
        return

    def top(self) -> int:
        return self.values[-1]

    def getMin(self) -> int:
        return self._min if self._min is not None else 0

        
