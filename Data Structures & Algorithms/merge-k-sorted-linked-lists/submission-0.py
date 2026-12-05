# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

        heap = []
        d = ListNode()
        curr = d

        for idx , node in enumerate(lists):
            if node:
                heapq.heappush(heap , (node.val , idx , node))
        
        while heap:
            value , idx , node = heapq.heappop(heap)
            curr.next = node
            curr = node
            node = node.next
            if node:
                heapq.heappush(heap , (node.val , idx , node))
        
        return d.next
        
        