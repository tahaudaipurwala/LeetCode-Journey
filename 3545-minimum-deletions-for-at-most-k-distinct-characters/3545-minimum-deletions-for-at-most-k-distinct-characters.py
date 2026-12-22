class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = Counter(s)
        frequencies = sorted(freq.values())
        deletions = 0
        remove_count = len(frequencies) - k
        for i in range(remove_count):
            deletions += frequencies[i]
        return deletions