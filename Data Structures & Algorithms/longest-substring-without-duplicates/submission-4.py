class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = ""
        best = 0
        for ch in s:
            while ch in window:
                window = window[1:]
            window += ch
            best = max(best, len(window))
        return best
                