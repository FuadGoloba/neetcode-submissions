class Solution:
    def trap(self, height: List[int]) -> int:
        leftMax, rightMax = 0, 0
        totalTrapped = 0

        l, r = 0, len(height) - 1

        while l <= r:
            if height[l] < height[r]:
                if height[l] >= leftMax:
                    leftMax = height[l]
                else:
                    trapped = leftMax - height[l]
                    totalTrapped += trapped
                l += 1
            else:
                if height[r] >= rightMax:
                    rightMax = height[r]
                else:
                    trapped = rightMax - height[r]
                    totalTrapped += trapped
                r -= 1

        return totalTrapped