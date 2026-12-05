class DoublyNode:
    def __init__(self , key = -1 , val = -1 , prev = None , nextt = None):
        self.key = key
        self.val = val
        self.prev = prev
        self.next = nextt



class LRUCache:

    def __init__(self, capacity: int):
        self.fake_tail = DoublyNode()
        self.fake_head = DoublyNode()
        self.fake_tail.prev = self.fake_head
        self.fake_head.next = self.fake_tail


        self.capacity = capacity
        self.map = {}



        

    def get(self, key: int) -> int:
        if key not in self.map:
            return -1
        else:
            node = self.map[key]
            if self.fake_head.next == node:
                return node.val
            else:
                left = node.prev
                right = node.next

                old_head = self.fake_head.next
                old_head.prev = node
                node.prev = self.fake_head
                self.fake_head.next = node
                node.next = old_head

                left.next = right
                right.prev = left

                return node.val

        

    def put(self, key: int, value: int) -> None:
        if key not in self.map:
            new_node = DoublyNode(key , value)
            self.map[key] = new_node
            old_head = self.fake_head.next
            old_head.prev = new_node
            new_node.prev = self.fake_head
            self.fake_head.next = new_node
            new_node.next = old_head

            if len(self.map) == self.capacity + 1:
                old_tail = self.fake_tail.prev
                self.fake_tail.prev = old_tail.prev
                old_tail.prev.next = self.fake_tail

                del self.map[old_tail.key]
        
        else:
            node = self.map[key]
            node.val = value

            if self.fake_head.next != node:
                left = node.prev
                right = node.next

                old_head = self.fake_head.next
                old_head.prev = node
                node.prev = self.fake_head
                self.fake_head.next = node
                node.next = old_head

                left.next = right
                right.prev = left


        
