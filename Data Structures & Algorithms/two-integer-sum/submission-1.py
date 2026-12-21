class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        for idx, _ in enumerate(nums):
            indexes = self.sum_spacearound(idx, nums, target)
            if indexes:
                i, j = indexes
                return [i, j]
            continue

        return []

    def sum_spacearound(self, idx: int, nums: List[int], target: int):
        
        bound_left_index = 0
        bound_right_index = len(nums) - 1
        left = idx - 1
        right = idx + 1

        while left >= bound_left_index or right <= bound_right_index:
            if left >= bound_left_index and nums[left] + nums[idx] == target:
                return [left, idx]
            if right <= bound_right_index and nums[right] + nums[idx] == target:
                return [idx, right]
            left -= 1
            right += 1

        return None
