class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        n = len(nums)-1
        right = n
        while left<= right:
            mid = (left+ right)//2
            if nums[mid] == target:
                return mid
            elif (nums[mid] > target):
                right = mid -1
            else:
                left = mid+1
            
        return -1