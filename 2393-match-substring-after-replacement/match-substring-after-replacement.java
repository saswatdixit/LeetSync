import java.util.*;

class Solution {
    public boolean matchReplacement(String s, String sub, char[][] mappings) {
        HashMap<Character, HashSet<Character>> map = new HashMap<>();

        for (char[] p : mappings) {
            map.putIfAbsent(p[0], new HashSet<>());
            map.get(p[0]).add(p[1]);
        }

        int n = s.length();
        int m = sub.length();

        for (int i = 0; i <= n - m; i++) {
            boolean match = true;

            for (int j = 0; j < m; j++) {
                char a = sub.charAt(j);
                char b = s.charAt(i + j);

                if (a != b) {
                    if (!map.containsKey(a) || !map.get(a).contains(b)) {
                        match = false;
                        break;
                    }
                }
            }

            if (match) return true;
        }

        return false;
    }
}