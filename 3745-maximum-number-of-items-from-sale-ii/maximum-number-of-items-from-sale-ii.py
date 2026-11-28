class Solution(object):
    def maximumSaleItems(self, items, budget):
        n = len(items)

        min_price = min(price for factor, price in items)

        freq = [0] * (n + 1)

        for factor, price in items:
            freq[factor] += 1

        # Count how many item types each factor divides
        count = [0] * (n + 1)

        for f in range(1, n + 1):
            for multiple in range(f, n + 1, f):
                count[f] += freq[multiple]

        upgrades = []

        for factor, price in items:
            limit = count[factor] - 1

            if price < 2 * min_price and limit > 0:
                upgrades.append((price, limit))

        upgrades.sort()

        special_count = 0

        for price, limit in upgrades:
            take = min(limit, budget // price)

            budget -= take * price
            special_count += take

        return 2 * special_count + budget // min_price