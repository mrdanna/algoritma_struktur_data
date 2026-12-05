class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    # ---------- INSERT ----------
    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        self.size += 1

    def insert_at_end(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        self.size += 1

    def insert_at_position(self, data, pos):
        if pos < 0 or pos > self.size:
            raise IndexError("Posisi tidak valid")
        if pos == 0:
            self.insert_at_beginning(data)
            return
        new_node = Node(data)
        current = self.head
        for _ in range(pos - 1):
            current = current.next
        new_node.next = current.next
        current.next = new_node
        self.size += 1

    # ---------- DELETE ----------
    def delete_at_beginning(self):
        if not self.head:
            return None
        deleted = self.head.data
        self.head = self.head.next
        self.size -= 1
        return deleted

    def delete_by_value(self, key):
        current = self.head
        if current and current.data == key:
            self.head = current.next
            self.size -= 1
            return True
        prev = None
        while current and current.data != key:
            prev = current
            current = current.next
        if not current:
            return False
        prev.next = current.next
        self.size -= 1
        return True

    # ---------- SEARCH ----------
    def search(self, key):
        current = self.head
        pos = 0
        while current:
            if current.data == key:
                return pos
            current = current.next
            pos += 1
        return -1

    # ---------- TRAVERSAL ----------
    def display(self):
        elements = []
        current = self.head
        while current:
            elements.append(str(current.data))
            current = current.next
        print(" -> ".join(elements) + " -> None" if elements else "Empty List")

    def __len__(self):
        return self.size


# ============ CONTOH PENGGUNAAN ============
if __name__ == "__main__":
    sll = SinglyLinkedList()

    sll.insert_at_end(10)
    sll.insert_at_end(20)
    sll.insert_at_end(30)
    sll.insert_at_beginning(5)
    sll.display()              # 5 -> 10 -> 20 -> 30 -> None

    sll.insert_at_position(15, 2)
    sll.display()              # 5 -> 10 -> 15 -> 20 -> 30 -> None

    print("Cari 20 di posisi:", sll.search(20))    # 3
    print("Panjang:", len(sll))                     # 5

    sll.delete_by_value(15)
    sll.display()              # 5 -> 10 -> 20 -> 30 -> None

    sll.delete_at_beginning()
    sll.display()              # 10 -> 20 -> 30 -> None