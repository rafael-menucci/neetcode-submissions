class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        res = []
        subarray = []
        def dfs(i: int, total: int):
            
            if total == target:
                res.append(subarray.copy())
                return
            if i >= len(nums) or total > target:
                return

            subarray.append(nums[i])
            dfs(i, total + nums[i])
            subarray.pop()
            dfs(i + 1, total)
            return
        dfs(0, 0)
        return res