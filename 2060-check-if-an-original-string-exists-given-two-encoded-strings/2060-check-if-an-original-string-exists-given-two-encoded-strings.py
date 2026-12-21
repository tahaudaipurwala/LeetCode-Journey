class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:

        @lru_cache(None)
        def dfs(i, j, diff):

            if i == len(s1) and j == len(s2):
                return diff == 0

            # Read numbers from s1
            if i < len(s1) and s1[i].isdigit():
                num = 0
                for end in range(i, min(i + 3, len(s1))):
                    if not s1[end].isdigit():
                        break

                    num = num * 10 + int(s1[end])

                    if dfs(end + 1, j, diff + num):
                        return True

            # Read numbers from s2
            if j < len(s2) and s2[j].isdigit():
                num = 0
                for end in range(j, min(j + 3, len(s2))):
                    if not s2[end].isdigit():
                        break

                    num = num * 10 + int(s2[end])

                    if dfs(i, end + 1, diff - num):
                        return True

            # Match an unknown character with a letter from s2
            if diff > 0 and j < len(s2) and s2[j].isalpha():
                if dfs(i, j + 1, diff - 1):
                    return True

            # Match an unknown character with a letter from s1
            if diff < 0 and i < len(s1) and s1[i].isalpha():
                if dfs(i + 1, j, diff + 1):
                    return True

            # Match two actual letters
            if diff == 0 and i < len(s1) and j < len(s2):
                if s1[i].isalpha() and s2[j].isalpha():
                    if s1[i] == s2[j]:
                        if dfs(i + 1, j + 1, 0):
                            return True

            return False

        return dfs(0, 0, 0)
