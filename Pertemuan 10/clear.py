from StackArray import StackArray

s = StackArray(5)
s.push(10)
s.push(20)
s.push(30)

print("Sebelum clear:")
s.display()

s.clear()

print("Setelah clear:")
s.display()
print("Ukuran stack:", s.size())
print("Apakah kosong?", s.isEmpty())