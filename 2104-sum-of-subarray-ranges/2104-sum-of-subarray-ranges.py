class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0
        for i in range(n):
            cur_min = cur_max = nums[i]
            for j in range(i, n):
                if nums[j] < cur_min:
                    cur_min = nums[j]
                elif nums[j] > cur_max:
                    cur_max = nums[j]
                ans += cur_max - cur_min
        return ans