class Solution(object):
    def toggleLightBulbs(self, bulbs):
        freq = {}

        for bulb in bulbs:
            freq[bulb] = freq.get(bulb, 0) + 1

        ans = []

        for bulb in freq:
            if freq[bulb] % 2 == 1:
                ans.append(bulb)

        return sorted(ans)