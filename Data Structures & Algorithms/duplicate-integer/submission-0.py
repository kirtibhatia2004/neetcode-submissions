from collections import Counter
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        c = Counter(nums)
        for key,value in c.items():
            if value != 1:
                return True
        return False
