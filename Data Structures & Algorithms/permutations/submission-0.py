class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        res = []
        subarray = []
        used = [False] * len(nums)

        def dfs():
            if len(subarray) == len(nums):
                res.append(subarray.copy())
                return

            for j in range(len(nums)):
                if used[j]:
                    continue
                used[j] = True
                subarray.append(nums[j])
                dfs()
                subarray.pop()
                used[j] = False
        dfs()
        return res