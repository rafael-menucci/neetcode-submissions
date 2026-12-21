class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        if not nums:
            return []
        i_map = {n: i for i, n in enumerate(nums)}

        for i, n in enumerate(nums):
            complement = target - n
            if complement in i_map and i != i_map[complement]:
                return [i, i_map[complement]]
        return []
