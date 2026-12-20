class Solution(object):
    def subArrayRanges(self, nums):
        n = len(nums)

        def getSum(isMax):
            stack = []
            total = 0

            for i in range(n + 1):
                while stack and (
                    i == n or
                    (nums[stack[-1]] < nums[i] if isMax
                     else nums[stack[-1]] > nums[i])
                ):
                    mid = stack.pop()

                    left = mid - (stack[-1] if stack else -1)
                    right = i - mid

                    total += nums[mid] * left * right

                stack.append(i)

            return total

        return getSum(True) - getSum(False)