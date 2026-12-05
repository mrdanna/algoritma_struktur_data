class QueueArray:
    def __init__(self, max_size=5):
        """1. Inisialisasi"""
        self.MAX = max_size
        self.queue = [None] * self.MAX
        self.front = -1
        self.rear = -1

    def is_empty(self):
        """2. Queue Kosong"""
        return self.front == -1

    def is_full(self):
        """3. Queue Penuh"""
        return self.rear == self.MAX - 1

    def kosongkan(self):
        """4. Mengosongkan Queue"""
        self.front = -1
        self.rear = -1

    # Helper: untuk melihat isi array secara mentah (debug)
    def info(self):
        return {
            "MAX":    self.MAX,
            "array":  self.queue,
            "front":  self.front,
            "rear":   self.rear,
            "kosong": self.is_empty(),
            "penuh":  self.is_full(),
        }


# ==================== DEMO ====================
if __name__ == "__main__":
    print("=== DEMO OPERASI DASAR QUEUE ARRAY ===\n")

    # --- 1. Inisialisasi ---
    print("--- 1. Inisialisasi ---")
    q = QueueArray(5)
    print(q.info())

    # --- 2. Cek Kosong ---
    print("\n--- 2. Cek Queue Kosong ---")
    print("is_empty():", q.is_empty())   # True

    # --- 3. Cek Penuh ---
    print("\n--- 3. Cek Queue Penuh ---")
    print("is_full():", q.is_full())     # False

    # --- Simulasi agar queue berisi (khusus demo bagian A) ---
    print("\n--- Simulasi isi queue (front=0, rear=3) ---")
    q.front = 0
    q.rear = 3
    q.queue[0:4] = ['A', 'B', 'C', 'D']
    print(q.info())
    print("is_empty():", q.is_empty())   # False
    print("is_full() :", q.is_full())    # False

    # --- Simulasi queue penuh ---
    print("\n--- Simulasi queue penuh (front=0, rear=4) ---")
    q.rear = 4
    q.queue[4] = 'E'
    print(q.info())
    print("is_full():", q.is_full())     # True

    # --- 4. Mengosongkan Queue ---
    print("\n--- 4. Kosongkan Queue ---")
    q.kosongkan()
    print(q.info())
    print("is_empty():", q.is_empty())   # True
    print("is_full() :", q.is_full())    # False