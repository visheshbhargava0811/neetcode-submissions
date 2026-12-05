class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:

        # use a monotonic deque for this 

        res = []

        queue = deque()
        L = 0

        for R in range(len(nums)):
            while queue and nums[R] >= queue[-1][1]:
                queue.pop()
            queue.append((R , nums[R]))

            while queue and queue[0][0] < L:
                queue.popleft()
            
            if k == R - L + 1:
                res.append(queue[0][1])
                L +=1
        
        return res
            
        




        
        