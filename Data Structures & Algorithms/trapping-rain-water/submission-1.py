class Solution:
    def trap(self, height: List[int]) -> int:

        #O(N) time and O(1) space
        water = 0
        max_r = max_l = 0
        L = 0
        R = len(height) - 1

        while L < R:
            if height[L] < height[R]:
                max_l = max(max_l , height[L])
                water += max_l - height[L]
                L +=1
            else:
                max_r = max(max_r , height[R])
                water += max_r - height[R]
                R -=1
        
        return water



        # O(N) space and time:
        '''
        r_wall = [0] * len(height)
        l_wall = [0] * len(height)
        max_l = max_r = 0

        for i in range(len(height)):
            l_wall[i] = max_l
            max_l = max(height[i] , max_l)
        
        for j in range(len(height) - 1 , -1 , -1):
            r_wall[j] = max_r
            max_r = max(height[j] , max_r)
    

        water = 0

        for k in range(len(height)):
            potential = min(r_wall[k] , l_wall[k])
            water += max(0 , potential - height[k])
        
        return water

        '''



        