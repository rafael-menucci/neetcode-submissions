class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r = 0, 0
        max_sub = ""
        current_sub = ""

        while l <= r and r < len(s):
            if l == r:
                current_sub += s[l]
                if len(max_sub) < len(current_sub):
                    max_sub = current_sub
                r += 1
                continue
            
            if s[r] not in current_sub:
                current_sub += s[r]
                if len(max_sub) < len(current_sub):
                    max_sub = current_sub
                r += 1
                continue
            if len(max_sub) < len(current_sub):
                max_sub = current_sub
            current_sub = current_sub[1:]
            l += 1
        
        return len(max_sub)
                