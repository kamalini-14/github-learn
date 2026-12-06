
class Solution:
    def partition(self, s: str) -> list[list[str]]:

        def ispal(a):
            return a == a[::-1]

        result = []
        path = []

        def backtrack(start):

            # Reached the end of string
            if start == len(s):
                result.append(path.copy())
                return

            # Try every possible substring
            for end in range(start, len(s)):

                a = s[start:end+1]

                if ispal(a):

                    path.append(a)

                    backtrack(end + 1)

                    path.pop()

        backtrack(0)

        return result
