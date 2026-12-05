class StackArray:
    def __init__(self, capacity):
        self.capacity = capacity
        self.data = [None] * capacity
        self.top = -1

    def isEmpty(self):
        return self.top == -1

    def isFull(self):
        return self.top == self.capacity - 1

    def push(self, x):
        if self.isFull():
            raise OverflowError("Stack overflow: stack penuh")
        self.top += 1
        self.data[self.top] = x

    def pop(self):
        if self.isEmpty():
            raise IndexError("Stack underflow: stack kosong")
        x = self.data[self.top]
        self.data[self.top] = None
        self.top -= 1
        return x

    def peek(self):
        if self.isEmpty():
            raise IndexError("Stack kosong")
        return self.data[self.top]

    def top_value(self):      # alias untuk top()
        return self.peek()

    def size(self):
        return self.top + 1

    def clear(self):
        self.data = [None] * self.capacity
        self.top = -1

    def display(self):
        if self.isEmpty():
            print("Stack kosong")
            return
        print("Top ->", end=" ")
        for i in range(self.top, -1, -1):
            print(self.data[i], end=" ")
        print()