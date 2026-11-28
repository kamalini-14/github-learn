class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        cnt = [0] * (n + 1)

        for f, p in items:
            cnt[f] += 1
        mult = [0] * (n + 1)

        for f in range(1, n + 1):
            for j in range(f, n + 1, f):
                mult[f] += cnt[j]
        min_price = min(p for f, p in items)

        special = []

        for f, p in items:
            free = mult[f] - 1

            if p <= 2 * min_price and free > 0:
                special.append((p, free))
        special.sort()
        ans = 0
        spent = 0

        for p, free in special:

            copies = min(free, (budget - spent) // p)

            ans += copies * 2
            spent += copies * p

        ans += (budget - spent) // min_price

        return ans
