class Solution(object):
    def appealSum(self, s):
        n = len(s)
        last = [-1] * 26
        ans = 0

        for i in range(n):
            ch = ord(s[i]) - ord('a')

            ans += (i - last[ch]) * (n - i)

            last[ch] = i

        return ans