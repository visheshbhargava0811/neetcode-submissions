class Solution:
    def maxArea(self, heights: List[int]) -> int:
        L = 0
        R = len(heights) - 1
        max_height = 0

        while L < R:
            height = min(heights[L] , heights[R]) * (R - L)
            max_height = max(max_height , height)
            if heights[L] <= heights[R]:
                L +=1
            else:
                R -=1
        
        return max_height

        