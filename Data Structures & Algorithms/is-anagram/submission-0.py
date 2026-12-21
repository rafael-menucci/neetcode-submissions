class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        counter_s = self.count_words(s)
        counter_t = self.count_words(t)

        return counter_s == counter_t

    def count_words(self, s: str) -> dict:
        counter = dict()
        for char in s:
            if counter.get(char, None) is None:
                counter[char] = 1
                continue
            counter[char] = counter[char] + 1
        
        return counter
                