class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagramMap = {}

        for word in strs:
            word_arr = [0] * 26
            for c in word:
                word_arr[ord(c) - ord('a')] += 1

            anagramMap[tuple(word_arr)] = anagramMap.get(tuple(word_arr), []) + [word]

        return list(anagramMap.values())