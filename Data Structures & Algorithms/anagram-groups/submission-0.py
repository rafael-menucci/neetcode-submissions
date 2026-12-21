class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mapper = dict()

        for s in strs:
            sorted_s = ''.join(sorted(s))
            if mapper.get(sorted_s) is None:
                mapper[sorted_s] = [s]
            else:
                mapper[sorted_s].append(s)
        
        return mapper.values()