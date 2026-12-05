class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:

        max_area = 0
        stack = []

        for idx , height in enumerate(heights):
            start = idx
            while stack and height < stack[-1][1]:
                i , h = stack.pop()
                width = idx - i
                area = width * h
                max_area = max(max_area , area)
                start = i
            stack.append((start , height))
        
        while stack:
            i , h = stack.pop()
            width = len(heights) - i 
            area = width * h
            max_area = max(max_area , area)
        return max_area

        