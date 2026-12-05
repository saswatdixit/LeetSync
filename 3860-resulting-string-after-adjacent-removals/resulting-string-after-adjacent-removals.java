class Solution {
    public String resultingString(String s) {
        StringBuilder stack = new StringBuilder();

        for (char ch : s.toCharArray()) {
            int len = stack.length();

            if (len > 0) {
                char last = stack.charAt(len - 1);

                if (Math.abs(last - ch) == 1 ||
                    Math.abs(last - ch) == 25) {
                    stack.deleteCharAt(len - 1);
                    continue;
                }
            }

            stack.append(ch);
        }

        return stack.toString();
    }
}