class Solution:
    def maxArea(self, heights: List[int]) -> int:

        area = 0
        i = 0
        j = len(heights) - 1
        width = 0
        height = 0

        while i < j:
            width = j - i
            height = min(heights[i], heights[j])
            area = max(height * width, area)
            if heights[i] < heights[j]:
                i += 1
            else:
                j -= 1
            
        return area
        