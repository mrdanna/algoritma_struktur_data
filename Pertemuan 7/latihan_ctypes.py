import ctypes

# Array C berisi 5 int, diinisialisasi 0
Arr5 = ctypes.c_int * 5
arr = Arr5(1, 2, 3, 4, 5)

print(list(arr))                # [1, 2, 3, 4, 5]

# Pointer ke elemen pertama
p = ctypes.pointer(arr[0])      # pointer ke arr[0]
print(p[0])                     # 1
print(p[2])                     # 3  -> pointer arithmetic!

p[1] = 20                       # setara arr[1] = 20
print(list(arr))                # [1, 20, 3, 4, 5]