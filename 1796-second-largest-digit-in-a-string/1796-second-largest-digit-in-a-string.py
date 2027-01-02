class Solution:
    def secondHighest(self, s: str) -> int:
        found_first = False
        for d in "9876543210":
            if d in s:
                if found_first:
                    return int(d)
                found_first = True
        return -1
