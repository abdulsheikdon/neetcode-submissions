class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        
        stack = []
        max_area = 0
        area = 0
        width = 0
        imaginary_column = len(heights)

        for i in range(len(heights)):
            start = i
            while stack and heights[i] < stack[-1][0]:
                temp_height, temp_i = stack.pop()
                width = i - temp_i
                area = temp_height * width
                max_area = max(max_area, area)
                start = temp_i
            stack.append((heights[i], start))

        while stack:
            temp_height, temp_i = stack.pop()
            width = imaginary_column - temp_i
            area = temp_height * width
            max_area = max(max_area, area)
        
        return max_area





