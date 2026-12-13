class Solution(object):
    def replaceDigits(self, s):
        ans = list(s)

        for i in range(1, len(s), 2):
            shift = int(s[i])
            ans[i] = chr(ord(s[i-1]) + shift)

        return ''.join(ans)