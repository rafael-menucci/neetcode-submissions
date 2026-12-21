class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1

        result = self.binary_search(l,  r, nums, target)
        return result

    def binary_search(self, l: int, r: int, nums: List[int], target: int, /) -> int:

        if l > r:
            return -1
        mid = l + (r - l) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            return self.binary_search(mid + 1, r, nums, target)
        if nums[mid] > target:
            return self.binary_search(l, mid - 1, nums, target)
        return -1