class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        anagrams = {}

        for word in strs:
            signature = "".join(sorted(word))

            if signature not in anagrams:
                anagrams[signature] = []

            anagrams[signature].append(word)

        return list(anagrams.values())