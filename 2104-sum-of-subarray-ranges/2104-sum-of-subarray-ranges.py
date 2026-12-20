class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        total = 0
        n = len(nums)
        for i in range(n):
            minimum = nums[i]
            maximum= nums[i]
            for j in range(i, n):
                minimum = min(minimum, nums[j])
                maximum = max(maximum , nums[j])
                total += maximum - minimum
        return total 