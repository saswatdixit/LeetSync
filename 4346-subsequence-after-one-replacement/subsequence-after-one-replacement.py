class Solution(object):
    def canMakeSubsequence(self, s, t):
        n = len(s)
        m = len(t)

        # Find earliest matching positions for prefixes
        prefix = [-1] * (n + 1)
        j = 0

        for i in range(n):
            while j < m and s[i] != t[j]:
                j += 1

            if j == m:
                break

            prefix[i + 1] = j
            j += 1

        # Find latest matching positions for suffixes
        suffix = [m] * (n + 1)
        j = m - 1

        for i in range(n - 1, -1, -1):
            while j >= 0 and s[i] != t[j]:
                j -= 1

            if j < 0:
                break

            suffix[i] = j
            j -= 1

        # Try replacing each character
        for i in range(n):
            left = prefix[i]
            right = suffix[i + 1]

            if (i == 0 or left != -1) and \
               (i == n - 1 or right != m):

                if left + 1 < right:
                    return True

        return False