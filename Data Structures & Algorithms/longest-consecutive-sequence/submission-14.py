class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        maxLen = 0

        for n in numSet:
            if (n - 1) not in numSet:
                longest = 0
                while n + longest in numSet:
                    longest += 1
                maxLen = max(maxLen, longest)
        return maxLen
