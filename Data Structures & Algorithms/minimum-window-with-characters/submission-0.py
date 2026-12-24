from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if not s or not t or len(t) > len(s):
            return ""

        t_count = Counter(t)
        window = {}

        have = 0
        need = len(t_count)

        left = 0
        min_len = float('inf')
        result = ""

        for right in range(len(s)):

            ch = s[right]
            window[ch] = window.get(ch, 0) + 1

            if ch in t_count and window[ch] == t_count[ch]:
                have += 1

            while have == need:

                if right - left + 1 < min_len:
                    min_len = right - left + 1
                    result = s[left:right+1]

                left_char = s[left]
                window[left_char] -= 1

                if left_char in t_count and window[left_char] < t_count[left_char]:
                    have -= 1

                left += 1

        return result