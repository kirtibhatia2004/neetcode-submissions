# class Solution:
#     def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
#         result = []
#         for i in range(len(nums)-k+1):
#             curr_max = max(nums[i:k+i])
#             result.append(curr_max)
#         return result

from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = deque()
        result = []

        for i in range(len(nums)):

            # Remove indices outside the window
            if q and q[0] <= i-k:
                q.popleft()

            # Remove smaller elements from the right
            while q and nums[q[-1]] < nums[i]:
                q.pop()

            q.append(i)

            # Window is ready
            if i >= k-1:
                result.append(nums[q[0]])

        return result   