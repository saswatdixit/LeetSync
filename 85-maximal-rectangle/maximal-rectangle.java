class Solution {
    public int maximalRectangle(char[][] matrix) {
        int rows = matrix.length;
        int cols = matrix[0].length;

        int[] heights = new int[cols];
        int ans = 0;

        for (int i = 0; i < rows; i++) {
            for (int j = 0; j < cols; j++) {
                if (matrix[i][j] == '1') {
                    heights[j]++;
                } else {
                    heights[j] = 0;
                }
            }

            Stack<Integer> stack = new Stack<>();

            for (int j = 0; j <= cols; j++) {
                int curr = (j == cols) ? 0 : heights[j];

                while (!stack.isEmpty() && heights[stack.peek()] > curr) {
                    int h = heights[stack.pop()];

                    int width;
                    if (stack.isEmpty()) {
                        width = j;
                    } else {
                        width = j - stack.peek() - 1;
                    }

                    ans = Math.max(ans, h * width);
                }

                if (j < cols) {
                    stack.push(j);
                }
            }
        }

        return ans;
    }
}