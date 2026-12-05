# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
            
        d = ListNode()
        slow, fast = d, d
        slow.next = fast.next = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        prev = None
        curr = slow.next
        slow.next = None

        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        
        node1 = head
        node2 = prev

        while node1 and node2 :
            temp = node1.next
            temp2 = node2.next
            node1.next = node2
            node2.next = temp
            node1 = temp
            node2 = temp2
        
       


        
        