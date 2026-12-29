class Solution:
    def longestPalindrome(self, s: str) -> str:
        res, maxLen = "", 0
        n = len(s)
        palindrome = False
        for i in range(n):
            for j in range(n-1, i-1, -1):
                if (j-i-1) <= maxLen:
                    break
                l, r = i, j
                while l<=r:
                    if s[l] == s[r]:
                        l += 1
                        r -= 1
                        palindrome = True
                    else:
                        palindrome = False
                        break
                if palindrome and maxLen <= (j-i):
                    res = s[i:j+1]
                    maxLen = (j-i)
        return res