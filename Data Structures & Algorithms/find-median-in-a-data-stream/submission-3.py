import heapq
class MedianFinder:

    def __init__(self):
        self.heap1 = [] # this will be a max heap
        self.heap2 = [] # this will be a min heap
        

    def addNum(self, num: int) -> None:
        if not self.heap1 or num <= -self.heap1[0]:
            heapq.heappush(self.heap1 , - num) # if not heap or value is less than top of max_heap push into heap1 basically number will be in left side of the array
        else:
            heapq.heappush(self.heap2 , num) # value will be in hte right side of the array
        
        if len(self.heap1) > len(self.heap2) + 1:
            value = heapq.heappop(self.heap1)
            heapq.heappush(self.heap2 , -value)
        elif len(self.heap2) > len(self.heap1):
            value = heapq.heappop(self.heap2)
            heapq.heappush(self.heap1 , -value)

    def findMedian(self) -> float:
        if (len(self.heap1) + len(self.heap2)) % 2 == 0:
            return (self.heap2[0] - self.heap1[0]) / 2
        else:
            return -1 * self.heap1[0]
        
        