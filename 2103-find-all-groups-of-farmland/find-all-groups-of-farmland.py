class Solution(object):
    def findFarmland(self, land):
        m, n = len(land), len(land[0])
        ans = []

        for i in range(m):
            for j in range(n):
                if land[i][j] == 1:
                    r, c = i, j

                    while c < n and land[i][c] == 1:
                        c += 1

                    while r < m and land[r][j] == 1:
                        r += 1

                    ans.append([i, j, r - 1, c - 1])
                    for x in range(i, r):
                        for y in range(j, c):
                            land[x][y] = 0

        return ans