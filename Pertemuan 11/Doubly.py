class DNode:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def append(self, data):
        new_node = DNode(data)
        if not self.head:
            self.head = self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1

    def prepend(self, data):
        new_node = DNode(data)
        if not self.head:
            self.head = self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        self.size += 1

    def delete(self, key):
        current = self.head
        while current and current.data != key:
            current = current.next
        if not current:
            return False
        if current.prev:
            current.prev.next = current.next
        else:
            self.head = current.next
        if current.next:
            current.next.prev = current.prev
        else:
            self.tail = current.prev
        self.size -= 1
        return True

    def display_forward(self):
        current = self.head
        result = []
        while current:
            result.append(str(current.data))
            current = current.next
        print(" <-> ".join(result) + " <-> None" if result else "Empty")

    def display_backward(self):
        current = self.tail
        result = []
        while current:
            result.append(str(current.data))
            current = current.prev
        print(" <-> ".join(result) + " <-> None" if result else "Empty")


# Contoh
dll = DoublyLinkedList()
for x in (10, 20, 30):
    dll.append(x)
dll.prepend(5)
dll.display_forward()    # 5 <-> 10 <-> 20 <-> 30 <-> None
dll.display_backward()   # 30 <-> 20 <-> 10 <-> 5 <-> None
dll.delete(20)
dll.display_forward()    # 5 <-> 10 <-> 30 <-> None