class Solution {
    public int countPyramids(int[][] grid) {
        int m = grid.length;
        int n = grid[0].length;

        int ans = count(grid);

        for (int i = 0; i < m / 2; i++) {
            int[] temp = grid[i];
            grid[i] = grid[m - 1 - i];
            grid[m - 1 - i] = temp;
        }

        ans += count(grid);

        return ans;
    }

    int count(int[][] grid) {
        int m = grid.length;
        int n = grid[0].length;

        int[][] dp = new int[m][n];
        int total = 0;

        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {

                if (grid[i][j] == 0)
                    continue;

                if (i == 0 || j == 0 || j == n - 1) {
                    dp[i][j] = 1;
                } else {
                    dp[i][j] = 1 + Math.min(
                        dp[i - 1][j - 1],
                        Math.min(dp[i - 1][j], dp[i - 1][j + 1])
                    );
                }

                total += dp[i][j] - 1;
            }
        }

        return total;
    }
}