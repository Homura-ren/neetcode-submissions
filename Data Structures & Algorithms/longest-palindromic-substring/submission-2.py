class Solution:
    def longestPalindrome(self, s: str) -> str:
        def isPalindrome(subString):
            for i in range(len(subString)//2):
                if subString[i] != subString[len(subString)-i-1]:
                    return False
            return True
            
        n = len(s)
        maxSize = 0
        res = ''
        for i in range(n):
            for j in range(i, n):
                if isPalindrome(s[i:j]):
                    if j-i >= maxSize:
                        res = s[i:j]
                    maxSize = max(maxSize, j-i)
        return res

