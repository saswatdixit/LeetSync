import java.util.*;

class Solution {
    public int flipLights(int n, int presses) {
        Set<String> seen = new HashSet<>();

        for (int mask = 0; mask < 16; mask++) {
            int count = Integer.bitCount(mask);

            if (count > presses || (presses - count) % 2 != 0)
                continue;

            StringBuilder bulbs = new StringBuilder();

            for (int i = 1; i <= Math.min(n, 6); i++) {
                int state = 1;

                if ((mask & 1) != 0)
                    state ^= 1;

                if ((mask & 2) != 0 && i % 2 == 0)
                    state ^= 1;

                if ((mask & 4) != 0 && i % 2 == 1)
                    state ^= 1;

                if ((mask & 8) != 0 && (i - 1) % 3 == 0)
                    state ^= 1;

                bulbs.append(state);
            }

            seen.add(bulbs.toString());
        }

        return seen.size();
    }
}