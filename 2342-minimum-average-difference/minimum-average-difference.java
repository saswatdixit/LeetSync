class Solution {
    public int minimumAverageDifference(int[] nums) {
        long total = 0;

        for (int x : nums)
            total += x;

        long leftSum = 0;
        long minDiff = Long.MAX_VALUE;
        int ans = 0;
        int n = nums.length;

        for (int i = 0; i < n; i++) {
            leftSum += nums[i];

            long leftAvg = leftSum / (i + 1);
            long rightSum = total - leftSum;

            long rightAvg = 0;

            if (i != n - 1)
                rightAvg = rightSum / (n - i - 1);

            long diff = Math.abs(leftAvg - rightAvg);

            if (diff < minDiff) {
                minDiff = diff;
                ans = i;
            }
        }

        return ans;
    }
}