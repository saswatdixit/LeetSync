class Solution(object):
    def subsets(self, nums):
        ans = []

        def solve(i, curr):
            if i == len(nums):
                ans.append(curr[:])
                return

            # Exclude current element
            solve(i + 1, curr)

            # Include current element
            curr.append(nums[i])
            solve(i + 1, curr)
            curr.pop()

        solve(0, [])
        return ans