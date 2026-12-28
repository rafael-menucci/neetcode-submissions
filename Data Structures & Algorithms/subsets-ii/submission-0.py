class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        subarray = []

        def dfs(i: int):
            if i >= len(nums):
                res.append(subarray.copy())
                return
        
            subarray.append(nums[i])
            dfs(i + 1)
            subarray.pop()

            while i + 1 < len(nums) and nums[i] == nums[i+1]:
                i += 1
            dfs(i + 1)
        dfs(0)
        return res