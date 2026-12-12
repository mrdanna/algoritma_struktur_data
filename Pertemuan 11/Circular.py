class CircularLinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            new_node.next = self.head
            return
        current = self.head
        while current.next != self.head:
            current = current.next
        current.next = new_node
        new_node.next = self.head

    def display(self, limit=20):
        if not self.head:
            print("Empty List")
            return
        result = []
        current = self.head
        count = 0
        while count < limit:
            result.append(str(current.data))
            current = current.next
            count += 1
            if current == self.head:
                break
        print(" -> ".join(result) + " -> (kembali ke head)")


cll = CircularLinkedList()
for x in (1, 2, 3, 4):
    cll.append(x)
cll.display()   # 1 -> 2 -> 3 -> 4 -> Head(kembali ke head)