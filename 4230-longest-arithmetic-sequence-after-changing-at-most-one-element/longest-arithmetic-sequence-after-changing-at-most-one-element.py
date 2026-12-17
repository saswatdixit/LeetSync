class Solution:
    def longestArithmetic(self, nums):
        n = len(nums)
        diff = [nums[i + 1] - nums[i] for i in range(n - 1)]
        m = len(diff)

        left = [1] * m
        right = [1] * m

        for i in range(1, m):
            if diff[i] == diff[i - 1]:
                left[i] = left[i - 1] + 1

        for i in range(m - 2, -1, -1):
            if diff[i] == diff[i + 1]:
                right[i] = right[i + 1] + 1

        ans = max(left) + 1

        for i in range(n):
            l = 0
            r = 0

            if i >= 2:
                l = left[i - 2]
                ans = max(ans, l + 2)

            if i + 1 < m:
                r = right[i + 1]
                ans = max(ans, r + 2)

            # Join both sides using one replacement
            if i > 0 and i < n - 1:
                total = nums[i + 1] - nums[i - 1]

                if total % 2 == 0:
                    d = total // 2

                    if i >= 2 and diff[i - 2] == d:
                        l = left[i - 2]
                    else:
                        l = 0

                    if i + 1 < m and diff[i + 1] == d:
                        r = right[i + 1]
                    else:
                        r = 0

                    ans = max(ans, l + r + 3)

        return ans