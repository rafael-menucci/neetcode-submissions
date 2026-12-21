class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        i_map = defaultdict(int)
        for n in nums:
            i_map[n] += 1

        # print(i_map)
        top_k = sorted(
                i_map,
                key=lambda num: i_map[num],
                reverse=True)[:k]
        return top_k