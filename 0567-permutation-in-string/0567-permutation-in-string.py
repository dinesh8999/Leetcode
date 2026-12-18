
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        m = len(s1)
        n = len(s2)

        target = sorted(s1)

        for i in range(n - m + 1):
            window = s2[i:i + m]

            if sorted(window) == target:
                return True

        return False
