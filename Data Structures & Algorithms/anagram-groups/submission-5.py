
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        if not strs:
            return []
        
        mapping = defaultdict(list)

        for s in strs:
            counter = [0] * 26
            for c in s:
                counter[ord(c) - ord('a')] +=1
            key = tuple(counter)
            mapping[key].append(s)
        
        return list(mapping.values())