class Solution:
    def longestPalindrome(self, s: str) -> str:
        bestLen = 0
        bestStart, bestEnd = 0, 0
        for i in range(len(s)):
            # odd length
            l, r = i, i
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if (r - l + 1) > bestLen:
                    bestLen = (r - l + 1)
                    bestStart, bestEnd = l, r
                l -= 1
                r += 1
            # even length
            l, r = i, i + 1
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if (r - l + 1) > bestLen:
                    bestLen = (r - l + 1)
                    bestStart, bestEnd = l, r
                l -= 1
                r += 1
        return s[bestStart: bestEnd + 1]