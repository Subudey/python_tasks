class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False

        alph_s = [0] * 26
        alph_t = [0] * 26

        for ch in s:
            alph_s[ord(ch) - ord('a')] += 1

        for ch in t:
            alph_t[ord(ch) - ord('a')] += 1

        return alph_s == alph_t