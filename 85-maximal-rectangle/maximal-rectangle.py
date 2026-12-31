class Solution(object):
    def maximalRectangle(self, matrix):
        rows = len(matrix)
        cols = len(matrix[0])
        heights = [0] * cols
        ans = 0

        for i in range(rows):
            for j in range(cols):
                if matrix[i][j] == "1":
                    heights[j] += 1
                else:
                    heights[j] = 0

            stack = []
            for j in range(cols + 1):
                curr = heights[j] if j < cols else 0

                while stack and heights[stack[-1]] > curr:
                    h = heights[stack.pop()]

                    if stack:
                        width = j - stack[-1] - 1
                    else:
                        width = j

                    ans = max(ans, h * width)

                stack.append(j)

        return ans