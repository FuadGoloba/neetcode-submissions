class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = set()

        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            target = -nums[i]
            seen = set()

            for j in range(i + 1, len(nums)):
                remainder = target - nums[j]
                if remainder in seen:
                    result.add(tuple(sorted([nums[i], nums[j], remainder])))
                else:
                    seen.add(nums[j])

        return list(result)