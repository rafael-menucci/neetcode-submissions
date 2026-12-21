class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        area, height = 0, 0
        while l < r:
            height = min(heights[l], heights[r])
            width = r - l
            area = max(area, height * width)
            left_bar, right_bar = heights[l], heights[r]
            if left_bar <= right_bar:
                l += 1
            else:
                r -= 1
        return area