from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        c_s = Counter(s)
        t_s = Counter(t)
        if c_s == t_s:
            return True
        return False