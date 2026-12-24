class Solution(object):
    def findPoisonedDuration(self, timeSeries, duration):
        ans = 0

        for i in range(len(timeSeries)):
            if i == len(timeSeries) - 1:
                ans += duration
            else:
                gap = timeSeries[i + 1] - timeSeries[i]
                ans += min(gap, duration)

        return ans