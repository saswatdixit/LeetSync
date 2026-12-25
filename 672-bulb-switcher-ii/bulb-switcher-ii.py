class Solution(object):
    def flipLights(self, n, presses):
        seen = set()

        for mask in range(16):
            count = bin(mask).count('1')

            if count > presses or (presses - count) % 2 != 0:
                continue

            bulbs = []

            for i in range(1, min(n, 6) + 1):
                state = 1

                if mask & 1:       
                    state ^= 1

                if mask & 2 and i % 2 == 0:  
                    state ^= 1

                if mask & 4 and i % 2 == 1:  
                    state ^= 1

                if mask & 8 and (i - 1) % 3 == 0:  
                    state ^= 1

                bulbs.append(state)

            seen.add(tuple(bulbs))

        return len(seen)