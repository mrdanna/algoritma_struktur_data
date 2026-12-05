A = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]

print("A[0][0] =", A[0][0])   # 10
print("A[1][2] =", A[1][2])   # 60
print("A[2][1] =", A[2][1])   # 80

# Mengakses seluruh baris
print("Baris ke-1 :", A[1])   # [40, 50, 60]

kolom = []
for baris in A:
    kolom.append(baris[1])
    
    print("kolom ke-1", kolom)

# Ukuran array
jumlah_baris = len(A)          # 3
jumlah_kolom = len(A[0])       # 3
print("Ukuran:", jumlah_baris, "x", jumlah_kolom)