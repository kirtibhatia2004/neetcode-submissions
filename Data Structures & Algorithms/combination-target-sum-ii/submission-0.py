class Solution:
    def combinationSum2(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        path = []
        nums.sort()
        def backtrack(start,total):
            if total == target:
                result.append(path[:])
            if total>target:
                return
            for i in range(start,len(nums)):
                if i >start and nums[i] == nums[i-1]:
                    continue
                if total+nums[i]> target:
                    break
                path.append(nums[i])
                backtrack(i+1, total+nums[i])
                path.pop()

        backtrack(0,0)
        return result