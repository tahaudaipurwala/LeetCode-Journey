class Solution:
    def appealSum(self, s: str) -> int:
        last_seen = {}
        total = 0
        current = 0

        for i, ch in enumerate(s):
            current += i - last_seen.get(ch, -1)
            total += current
            last_seen[ch] = i

        return total
