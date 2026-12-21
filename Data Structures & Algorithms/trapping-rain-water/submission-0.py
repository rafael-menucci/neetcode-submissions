class Solution:
    def trap(self, height: list[int]) -> int:
        l, r = 0, len(height) - 1
        lh_max, rh_max = height[l], height[r]
        area = 0

        while l < r:
            if lh_max < rh_max:
                l += 1
                lh_max = max(lh_max, height[l])
                area += lh_max - height[l]
            else:
                r -= 1
                rh_max = max(rh_max, height[r])
                area += rh_max - height[r]
        return area