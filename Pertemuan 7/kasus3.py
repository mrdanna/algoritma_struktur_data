class Node:
    def __init__(self, data):
        self.data = data
        self.next = None      # "pointer" ke node berikutnya

class LinkedList:
    def __init__(self):
        self.head = None      # pointer ke node pertama

    def tambah(self, data):
        baru = Node(data)
        if self.head is None:
            self.head = baru
            return
        cur = self.head
        while cur.next:
            cur = cur.next
        cur.next = baru

    def tampil(self):
        cur = self.head
        while cur:
            print(cur.data, end=" -> ")
            cur = cur.next
        print("None")

ll = LinkedList()
for v in [10, 20, 30]:
    ll.tambah(v)
ll.tampil()      # 10 -> 20 -> 30 -> None