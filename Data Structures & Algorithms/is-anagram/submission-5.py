from collections import defaultdict

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        counter = defaultdict(int)
        for ch_1 in s:
            counter[ch_1] += 1

        for ch_2 in t:
            if ch_2 in counter:
                counter[ch_2] -= 1
            else:
                return False
        
        return True if all(i == 0 for i in counter.values()) else False
