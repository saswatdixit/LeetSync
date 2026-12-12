class Solution(object):
    def maxProduct(self, nums):
        nums.sort()
        n = len(nums)
        M = 100000

        original = max(
            nums[-1] * nums[-2] * nums[-3],
            nums[0] * nums[1] * nums[-1]
        )

        a = sorted(nums, key=abs)

        replaced = M * abs(a[-1] * a[-2])

        if n == 3:
            return replaced

        return max(original, replaced)