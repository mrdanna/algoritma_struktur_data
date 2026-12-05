# Immutable -> efek seperti call by value
n = 100
def ubah_angka(n):
    
    x = 5
ubah_angka(x)
print(x)            # 5

# Mutable -> efek seperti call by reference (lewat pointer)
def ubah_list(lst):
    lst.append(99)
data = [1, 2]
ubah_list(data)
print(data)         #