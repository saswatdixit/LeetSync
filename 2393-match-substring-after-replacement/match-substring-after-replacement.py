class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        mp = {}

        for a, b in mappings:
            if a not in mp:
                mp[a] = set()
            mp[a].add(b)

        n = len(s)
        m = len(sub)

        for i in range(n - m + 1):
            match = True

            for j in range(m):
                if sub[j] != s[i + j]:
                    if sub[j] not in mp or s[i + j] not in mp[sub[j]]:
                        match = False
                        break

            if match:
                return True

        return False