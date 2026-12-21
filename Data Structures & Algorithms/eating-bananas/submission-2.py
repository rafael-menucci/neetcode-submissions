class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # return -> bananas-per-hour k
        # h -> hours
        l, r = 1, max(piles)

        while l < r:
            mid = (l + r) // 2

            total_hours = 0
            for pile in piles:
                hour = (pile + mid - 1) // mid
                total_hours += hour

            if total_hours <= h:
                r = mid
            else:
                l = mid + 1

        return l