# class Solution:
#     def isPalindrome(self, s: str) -> bool:
#         stro = list(s)
#         n = len(stro)-1
#         i = 0
#         j = n
#         while i<j :
#             if stro[i] != stro[j]:
#                 return False
#             i+=1
#             j-=1
#         return True
class Solution:
    def isPalindrome(self, s: str) -> bool:
        stro = ""

        for ch in s:
            if ch.isalnum():
                stro += ch.lower()

        n = len(stro)-1
        i = 0
        j = n

        while i < j:
            if stro[i] != stro[j]:
                return False
            i += 1
            j -= 1

        return True            