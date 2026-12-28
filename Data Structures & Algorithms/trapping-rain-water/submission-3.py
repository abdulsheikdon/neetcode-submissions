class Solution:
    def trap(self, height: List[int]) -> int:
        lmax = 0
        rmax = 0
        i = 0
        j = len(height) - 1
        water = 0

        while i < j:
            if height[i] < height[j]:
                lmax = max(lmax, height[i])
                water = water + (lmax - height[i])
                i += 1
            else:
                rmax = max(rmax, height[j])
                water = water + (rmax - height[j])
                j -= 1

        return water
