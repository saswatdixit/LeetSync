class Solution(object):
    def minDeletion(self, s, k):
        freq = {}

        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        arr = sorted(freq.values())

        ans = 0

        while len(arr) > k:
            ans += arr.pop(0)

        return ans