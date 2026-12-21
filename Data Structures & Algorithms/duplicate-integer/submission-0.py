class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        counter = dict()
        for i in nums:
            if counter.get(i, None) is None:
                counter[i] = 1
                continue
            counter[i] = counter[i] +1
            if counter[i] > 1:
                return True

        return False