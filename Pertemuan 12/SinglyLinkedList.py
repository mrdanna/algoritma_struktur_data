class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # ---------- MENAMBAH ----------
    def tambah_depan(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def tambah_belakang(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def tambah_sebelum(self, target, data):
        new_node = Node(data)
        if self.head is None:
            print("List kosong")
            return
        if self.head.data == target:
            new_node.next = self.head
            self.head = new_node
            return
        current = self.head
        while current.next is not None:
            if current.next.data == target:
                new_node.next = current.next
                current.next = new_node
                return
            current = current.next
        print(f"Node {target} tidak ditemukan")

    def tambah_setelah(self, target, data):
        new_node = Node(data)
        current = self.head
        while current is not None:
            if current.data == target:
                new_node.next = current.next
                current.next = new_node
                return
            current = current.next
        print(f"Node {target} tidak ditemukan")

    # ---------- MENGHAPUS ----------
    def hapus_depan(self):
        if self.head is None:
            print("List kosong")
            return
        self.head = self.head.next

    def hapus_belakang(self):
        if self.head is None:
            print("List kosong")
            return
        if self.head.next is None:
            self.head = None
            return
        current = self.head
        while current.next.next is not None:
            current = current.next
        current.next = None

    def hapus_node(self, target):
        if self.head is None:
            print("List kosong")
            return
        if self.head.data == target:
            self.head = self.head.next
            return
        current = self.head
        while current.next is not None:
            if current.next.data == target:
                current.next = current.next.next
                return
            current = current.next
        print(f"Node {target} tidak ditemukan")

    # ---------- MENCETAK ----------
    def cetak(self):
        if self.head is None:
            print("List kosong")
            return
        current = self.head
        while current is not None:
            print(current.data, end=" -> ")
            current = current.next
        print("None")


# ============ PROGRAM UTAMA ============
if __name__ == "__main__":
    ll = LinkedList()

    print("== Menambah simpul belakang ==")
    ll.tambah_belakang(10)
    ll.tambah_belakang(20)
    ll.tambah_belakang(30)
    ll.cetak()   # 10 -> 20 -> 30 -> None

    print("\n== Menambah simpul depan ==")
    ll.tambah_depan(5)
    ll.cetak()   # 5 -> 10 -> 20 -> 30 -> None

    print("\n== Menambah setelah 20 ==")
    ll.tambah_setelah(20, 25)
    ll.cetak()   # 5 -> 10 -> 20 -> 25 -> 30 -> None

    print("\n== Menambah sebelum 20 ==")
    ll.tambah_sebelum(20, 15)
    ll.cetak()   # 5 -> 10 -> 15 -> 20 -> 25 -> 30 -> None

    print("\n== Hapus simpul depan ==")
    ll.hapus_depan()
    ll.cetak()   # 10 -> 15 -> 20 -> 25 -> 30 -> None

    print("\n== Hapus simpul belakang ==")
    ll.hapus_belakang()
    ll.cetak()   # 10 -> 15 -> 20 -> 25 -> None

    print("\n== Hapus simpul tengah (20) ==")
    ll.hapus_node(20)
    ll.cetak()   # 10 -> 15 -> 25 -> None