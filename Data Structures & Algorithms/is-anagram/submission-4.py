class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
             return False
        counts_s = [0] * 26;
        counts_t = [0] * 26;
        for char in s:
            counts_s[ord(char) - ord('a')] += 1;
        for char in t:
            counts_t[ord(char) - ord('a')] += 1;
        return counts_s == counts_t

        