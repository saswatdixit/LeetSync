import java.util.*;

class Solution {
    public long minimumCost(int[] nums, int[] cost, int k) {
        int n = nums.length;

        long[] P = new long[n + 1];
        long[] C = new long[n + 1];

        for (int i = 0; i < n; i++) {
            P[i + 1] = P[i] + nums[i];
            C[i + 1] = C[i] + cost[i];
        }

        long INF = Long.MAX_VALUE / 4;

        long[] prev = new long[n + 1];
        Arrays.fill(prev, INF);
        prev[0] = 0;

        long ans = INF;

        for (int i = 1; i <= n; i++) {
            long[] curr = new long[n + 1];
            Arrays.fill(curr, INF);

            Deque<long[]> hull = new ArrayDeque<>();

            for (int j = i; j <= n; j++) {
                int p = j - 1;

                if (prev[p] != INF) {
                    long m = -C[p];
                    long b = prev[p];

                    while (hull.size() >= 2) {
                        long[] a = hull.peekLast();

                        Iterator<long[]> it = hull.descendingIterator();
                        it.next();
                        long[] first = it.next();

                        long m1 = first[0], b1 = first[1];
                        long m2 = a[0], b2 = a[1];

                        if ((b2 - b1) * (m2 - m) >=
                            (b - b2) * (m1 - m2)) {
                            hull.removeLast();
                        } else {
                            break;
                        }
                    }

                    hull.addLast(new long[]{m, b});
                }

                long x = P[j] + (long) k * i;

                while (hull.size() >= 2) {
                    long[] a = hull.peekFirst();
                    long[] b = hull.toArray(new long[0][])[1];

                    if (a[0] * x + a[1] >=
                        b[0] * x + b[1]) {
                        hull.removeFirst();
                    } else {
                        break;
                    }
                }

                long[] best = hull.peekFirst();

                curr[j] = x * C[j] +
                          best[0] * x + best[1];
            }

            ans = Math.min(ans, curr[n]);
            prev = curr;
        }

        return ans;
    }
}