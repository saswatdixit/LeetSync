class Solution:
    def maxProfit(self, n, edges, score):
        pre = [0] * n

        for u, v in edges:
            pre[v] |= (1 << u)

        size = 1 << n
        dp = [-1] * size
        dp[0] = 0

        for mask in range(size):
            if dp[mask] == -1:
                continue

            pos = bin(mask).count('1') + 1

            for v in range(n):
                if mask & (1 << v):
                    continue

                if (pre[v] & mask) == pre[v]:
                    new_mask = mask | (1 << v)

                    dp[new_mask] = max(
                        dp[new_mask],
                        dp[mask] + score[v] * pos
                    )

        return dp[size - 1]