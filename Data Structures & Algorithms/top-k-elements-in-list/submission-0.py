from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c_ = Counter(nums)
        result = sorted(c_,key = c_.get, reverse=True)[:k]
        return result

