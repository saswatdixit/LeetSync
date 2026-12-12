import java.util.*;

class Solution {
    public long maxProduct(int[] nums) {
        Arrays.sort(nums);

        int n = nums.length;
        long M = 100000;

        long original = Math.max(
            (long) nums[n-1] * nums[n-2] * nums[n-3],
            (long) nums[0] * nums[1] * nums[n-1]
        );

        long max1 = 0, max2 = 0;

        for (int x : nums) {
            long val = Math.abs((long) x);

            if (val >= max1) {
                max2 = max1;
                max1 = val;
            } else if (val > max2) {
                max2 = val;
            }
        }

        long replaced = M * max1 * max2;

        if (n == 3) {
            return replaced;
        }

        return Math.max(original, replaced);
    }
}