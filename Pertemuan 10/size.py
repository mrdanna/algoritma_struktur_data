from StackArray import StackArray

s = StackArray(5)
s.push(10)
s.push(20)
s.push(30)

print("Ukuran stack:", s.size())

s.pop()
print("Ukuran stack setelah pop:", s.size())